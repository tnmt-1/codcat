import subprocess
from collections.abc import Callable

import pytest


def test_main_codon_without_arguments_copies_standard_input(
    run_cat: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    result = run_cat([], stdin_text="hello\n")
    assert result.stdout == "hello\n"


def test_main_codon_with_file_copies_input_unchanged(
    run_cat_with_file: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    result = run_cat_with_file([], "hello\n")
    assert result.stdout == "hello\n"


def test_main_codon_number_nonblank_numbers_only_nonblank_lines(
    run_cat_with_file: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    result = run_cat_with_file(["-b"], "a\n\nb\n")
    assert result.stdout == "     1\ta\n\n     2\tb\n"


def test_main_codon_squeeze_blank_collapses_repeated_empty_lines(
    run_cat_with_file: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    result = run_cat_with_file(["-s"], "a\n\n\nb\n")
    assert result.stdout == "a\n\nb\n"


def test_main_codon_show_all_visualizes_tabs_and_nonprinting_characters(
    run_cat_with_file: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    result = run_cat_with_file(["-A"], "a\t\x7f\n")
    assert result.stdout == "a^I^?$\n"


def test_main_codon_invalid_option_reports_error_message(
    run_cat: Callable[..., subprocess.CompletedProcess[str]],
) -> None:
    with pytest.raises(subprocess.CalledProcessError) as error:
        run_cat(["-z"], check=True)

    assert error.value.stderr == "cat: invalid option -- 'z'\n"
