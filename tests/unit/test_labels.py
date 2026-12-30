import pandas as pd

from data_bridges_knots.labels import (
    get_choice_labels,
    get_variable_labels,
)


def test_sample_questionnaire_df(sample_xlsform_df):
    assert isinstance(sample_xlsform_df, pd.DataFrame)


# % TESTS FOR get_variable_labels
def test_get_variable_labels_basic_labels():
    data = {
        "name": ["q1", "q2", "q3"],
        "label": ["Question 1", "Question 2", "Question 3"],
    }
    df = pd.DataFrame(data)
    result = get_variable_labels(df)
    expected = {"q1": "Question 1", "q2": "Question 2", "q3": "Question 3"}
    assert result == expected


def test_get_variable_labels_empty_label():
    data = {"name": ["q1", "q2"], "label": ["", "Question 2"]}
    df = pd.DataFrame(data)
    result = get_variable_labels(df)
    expected = {"q1": "q1", "q2": "Question 2"}
    assert result == expected


def test_get_variable_labels_duplicate_names():
    data = {"name": ["q1", "q1", "q2"], "label": ["First", "Second", "Second Question"]}
    df = pd.DataFrame(data)
    result = get_variable_labels(df)
    # The last occurrence should overwrite previous ones
    expected = {"q1": "Second", "q2": "Second Question"}
    assert result == expected


def test_get_variable_labels_empty_dataframe():
    df = pd.DataFrame(columns=["name", "label"])
    result = get_variable_labels(df)
    assert result == {}


def test_get_variable_labels_empty_string():
    data = {"name": ["", "q2"], "label": ["Label for empty", "Label for q2"]}
    df = pd.DataFrame(data)
    result = get_variable_labels(df)
    expected = {"": "Label for empty", "q2": "Label for q2"}
    assert result == expected


def test_return_column_labels_as_df(sample_xlsform_df):
    result = get_variable_labels(sample_xlsform_df, format="df")
    assert isinstance(result, pd.DataFrame)


def test_return_column_labels_as_dict(sample_xlsform_df):
    result = get_variable_labels(sample_xlsform_df, format="dict")
    assert isinstance(result, dict)


def test_return_column_labels_as_json(sample_xlsform_df):
    result = get_variable_labels(sample_xlsform_df, format="json")
    assert isinstance(result, str)


def test_return_value_labels_as_df(sample_xlsform_df):
    result = get_choice_labels(sample_xlsform_df, "df")
    assert isinstance(result, pd.DataFrame)


def test_return_value_labels_as_dict(sample_xlsform_df):
    result = get_choice_labels(sample_xlsform_df)
    assert isinstance(result, dict)


def test_return_value_labels_as_json(sample_xlsform_df):
    result = get_choice_labels(sample_xlsform_df, "json")
    assert isinstance(result, str)


def test_choice_labels_and_map_value_labels_non_zero_index():
    from data_bridges_knots.labels import map_value_labels

    xlsform = pd.DataFrame(
        {
            "name": ["q_skip", "q1"],
            "choiceList": [
                None,
                {"choices": [{"name": "1", "label": "Yes"}, {"name": "0", "label": "No"}]},
            ],
        }
    )
    filtered = xlsform.iloc[1:].copy()
    assert get_choice_labels(filtered) == {"q1": {"1": "Yes", "0": "No"}}

    survey = pd.DataFrame({"q1": ["1", "0"]})
    mapped = map_value_labels(survey, filtered)
    assert mapped["q1"].tolist() == ["Yes", "No"]
