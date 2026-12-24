# Cleaning decisions

Fill in every row. "Rows affected" must be a number you computed, not a guess.

| Column | What was wrong | What I did | Rows affected | Why |
| --- | --- | --- | --- | --- |
| (whole table) | exact duplicate rows | Dropped exact duplicates before repeat-email resolution | 12 | They are copies of the same submission and should not receive separate weight |
| email | Spaces and mixed letter case | Stripped whitespace and converted to lowercase | 40 | Normalization identifies the same person across submissions |
| (whole table) | the same person answered twice | Kept the latest timestamp for each cleaned email | 24 rows removed | The latest response represents the respondent's current answer |
| timestamp | Two text formats and invalid text | Parsed ISO and day-first AM/PM formats; invalid values became missing | 0 invalid in this file | Consistent datetime values are required to choose the latest submission |
| age | Word ages, decimal text, blanks, and implausible values | Extracted a starting number, converted to nullable integer, and set 16-60 violations to missing | 8 | Missing is more honest than inventing a value or dropping useful responses |
| city | Nicknames and unknown names | Mapped supported aliases and set unknown names to missing | 0 in the final cleaned file | Aliases can be standardized without guessing unknown locations |
| monthly_spend | Text, commas, currency, and k suffix | Removed formatting, converted k to thousands, and coerced invalid values to missing | 0 in the final cleaned file | Produces a comparable rupee value |
| satisfaction | Star labels and invalid values | Accepted one-digit 1-5 with optional stars; set 3.5 and 7 to missing | 8 | A fraction or out-of-range rating cannot be represented as a whole-number scale |
| would_recommend | Mixed yes/no spellings | Mapped y/yes to Yes and n/no to No; invalid text to missing | 9 | Standard categories prevent inconsistent analysis |

## Questions

1. Why did you clean `email` and `timestamp` **before** removing repeat submissions?
   Cleaning them first ensures that formatting differences do not split one person or make a
   newer timestamp look older than it is.
2. You set some ages to missing instead of dropping those rows. What would dropping them have cost?
   Dropping those rows would lose otherwise useful email, city, spend, satisfaction, and
   recommendation observations and reduce the sample size.
3. One respondent wrote satisfaction "3.5". Is treating it as missing the only reasonable choice?
   It is not the only choice: it could be rounded to 4, but rounding invents precision and can
   misrepresent a free-text or intermediate response.
