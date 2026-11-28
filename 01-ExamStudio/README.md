# Ledger Practice

A buildless practice website for Data Analytics in Accounting. Serve dist with a static web server. The three exams use the original journal, Chinook and restaurant datasets. The application runs in the browser and requires no API key.

To regenerate the answer keys and journal extract, install openpyxl and run python prepare.py "/path/to/materials" with Python 3.10 or newer.

## Added functionality

The preparer lookup lab lets a student test a control that a financial reconciliation alone cannot verify. In the supplied hotel ledger, matching on PreparerID alone retains all 789 lines and the full debit total of $1,130,428.13. Yet the first matching name is wrong on 166 lines and unsupported on another 148. Switching to a two-field lookup corrects the 166 misattributions and exposes the 148 missing pairs for investigation. The student can trace each displayed exception back to a workbook row and explain exactly why the name is or is not supported.

## Difficulty of the starting materials

The ExamStudio brief asks us to turn classroom exercises into questions that students can answer and check independently. In the restaurant case, sales are recorded by menu item, while temperature is recorded once per day. To answer a question about total daily sales, I first summed the menu-item sales for each date and then matched each daily total to its temperature. A direct join would give more weight to days with more menu-item records. The difficulty was deciding what each observation should represent and making that decision explicit enough for a student to reproduce the answer.
