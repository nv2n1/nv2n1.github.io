---
title: "App::Yath::Options::Finder(3)"
name: "app-yath-options-finder"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-finder/"
description: "App::Yath::Options::Finder – Finder options for Yath."
---

<p>App::Yath::Options::Finder – Finder options for Yath.</p> <h2>DESCRIPTION</h2>
<p>This is where the command line options for discovering test files are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>YATH OPTIONS (PRE-COMMAND)</h3>
<p><i>Finder Options</i></p>
<dl> 
<dt>--finder MyFinder</dt> 
 
<dt>--finder +Test2::Harness::Finder::MyFinder</dt> 
 
<dt>--no-finder</dt> 
<dd>Specify what Finder subclass to use when searching for files/processing the file list. Use the &quot;+&quot; prefix to specify a fully qualified namespace, otherwise Test2::Harness::Finder::XXX namespace is assumed.</dd>
</dl> <h3>COMMAND OPTIONS</h3>
<p><i>Finder Options</i></p>
<dl> 
<dt>--changed path/to/file</dt> 
 
<dt>--no-changed</dt> 
<dd>Specify one or more files as having been changed. <p>Can be specified multiple times</p> </dd> 
<dt>--changed-only</dt> 
 
<dt>--no-changed-only</dt> 
<dd>Only search for tests for changed files (Requires a coverage data source, also requires a list of changes either from the --changed option, or a plugin that implements <b>changed_files()</b> or <b>changed_diff()</b>)</dd> 
<dt>--changes-diff path/to/diff.diff</dt> 
 
<dt>--no-changes-diff</dt> 
<dd>Path to a diff file that should be used to find changed files for use with --changed-only. This must be in the same format as `git diff -W --minimal -U1000000`</dd> 
<dt>--changes-exclude-file path/to/file</dt> 
 
<dt>--no-changes-exclude-file</dt> 
<dd>Specify one or more files to ignore when looking at changes <p>Can be specified multiple times</p> </dd> 
<dt>--changes-exclude-loads</dt> 
 
<dt>--no-changes-exclude-loads</dt> 
<dd>Exclude coverage tests which only load changed files, but never call code from them. (default: off)</dd> 
<dt>--changes-exclude-nonsub</dt> 
 
<dt>--no-changes-exclude-nonsub</dt> 
<dd>Exclude changes outside of subroutines (perl files only) (default: off)</dd> 
<dt>--changes-exclude-opens</dt> 
 
<dt>--no-changes-exclude-opens</dt> 
<dd>Exclude coverage tests which only <b>open()</b> changed files, but never call code from them. (default: off)</dd> 
<dt>--changes-exclude-pattern '(apple|pear|orange)'</dt> 
 
<dt>--no-changes-exclude-pattern</dt> 
<dd>Ignore files matching this pattern when looking for changes. Your pattern will be inserted unmodified into a `$file =~ m/$pattern/` check. <p>Can be specified multiple times</p> </dd> 
<dt>--changes-filter-file path/to/file</dt> 
 
<dt>--no-changes-filter-file</dt> 
<dd>Specify one or more files to check for changes. Changes to other files will be ignored <p>Can be specified multiple times</p> </dd> 
<dt>--changes-filter-pattern '(apple|pear|orange)'</dt> 
 
<dt>--no-changes-filter-pattern</dt> 
<dd>Specify a pattern for change checking. When only running tests for changed files this will limit which files are checked for changes. Only files that match this pattern will be checked. Your pattern will be inserted unmodified into a `$file =~ m/$pattern/` check. <p>Can be specified multiple times</p> </dd> 
<dt>--changes-include-whitespace</dt> 
 
<dt>--no-changes-include-whitespace</dt> 
<dd>Include changed lines that are whitespace only (default: off)</dd> 
<dt>--changes-plugin Git</dt> 
 
<dt>--changes-plugin +App::Yath::Plugin::Git</dt> 
 
<dt>--no-changes-plugin</dt> 
<dd>What plugin should be used to detect changed files.</dd> 
<dt>--default-at-search ARG</dt> 
 
<dt>--default-at-search=ARG</dt> 
 
<dt>--no-default-at-search</dt> 
<dd>Specify the default file/dir search when 'AUTHOR_TESTING' is set. Defaults to './xt'. The default AT search is only used if no files were specified at the command line <p>Can be specified multiple times</p> </dd> 
<dt>--default-search ARG</dt> 
 
<dt>--default-search=ARG</dt> 
 
<dt>--no-default-search</dt> 
<dd>Specify the default file/dir search. defaults to './t', './t2', and 'test.pl'. The default search is only used if no files were specified at the command line <p>Can be specified multiple times</p> </dd> 
<dt>--durations file.json</dt> 
 
<dt>--durations http://example.com/durations.json</dt> 
 
<dt>--no-durations</dt> 
<dd>Point at a json file or url which has a hash of relative test filenames as keys, and 'SHORT', 'MEDIUM', or 'LONG' as values. This will override durations listed in the file headers. An exception will be thrown if the durations file or url does not work.</dd> 
<dt>--durations-threshold ARG</dt> 
 
<dt>--durations-threshold=ARG</dt> 
 
<dt>--Dt ARG</dt> 
 
<dt>--Dt=ARG</dt> 
 
<dt>--no-durations-threshold</dt> 
<dd>Only fetch duration data if running at least this number of tests. Default (-j value + 1)</dd> 
<dt>--exclude-file t/nope.t</dt> 
 
<dt>--no-exclude-file</dt> 
<dd>Exclude a file from testing <p>Can be specified multiple times</p> </dd> 
<dt>--exclude-list file.txt</dt> 
 
<dt>--exclude-list http://example.com/exclusions.txt</dt> 
 
<dt>--no-exclude-list</dt> 
<dd>Point at a file or url which has a new line separated list of test file names to exclude from testing. Starting a line with a '#' will comment it out (for compatibility with Test2::Aggregate list files). <p>Can be specified multiple times</p> </dd> 
<dt>--exclude-pattern t/nope.t</dt> 
 
<dt>--no-exclude-pattern</dt> 
<dd>Exclude a pattern from testing, matched using m/$PATTERN/ <p>Can be specified multiple times</p> </dd> 
<dt>--extension ARG</dt> 
 
<dt>--extension=ARG</dt> 
 
<dt>--ext ARG</dt> 
 
<dt>--ext=ARG</dt> 
 
<dt>--no-extension</dt> 
<dd>Specify valid test filename extensions, default: t and t2 <p>Can be specified multiple times</p> </dd> 
<dt>--maybe-durations file.json</dt> 
 
<dt>--maybe-durations http://example.com/durations.json</dt> 
 
<dt>--no-maybe-durations</dt> 
<dd>Point at a json file or url which has a hash of relative test filenames as keys, and 'SHORT', 'MEDIUM', or 'LONG' as values. This will override durations listed in the file headers. An exception will be thrown if the durations file or url does not work.</dd> 
<dt>--no-long</dt> 
 
<dt>--no-no-long</dt> 
<dd>Do not run tests that have their duration flag set to 'LONG'</dd> 
<dt>--only-long</dt> 
 
<dt>--no-only-long</dt> 
<dd>Only run tests that have their duration flag set to 'LONG'</dd> 
<dt>--rerun</dt> 
 
<dt>--rerun=path/to/log.jsonl</dt> 
 
<dt>--rerun=plugin_specific_string</dt> 
 
<dt>--no-rerun</dt> 
<dd>Re-Run tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-all</dt> 
 
<dt>--rerun-all=path/to/log.jsonl</dt> 
 
<dt>--rerun-all=plugin_specific_string</dt> 
 
<dt>--no-rerun-all</dt> 
<dd>Re-Run all tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-failed</dt> 
 
<dt>--rerun-failed=path/to/log.jsonl</dt> 
 
<dt>--rerun-failed=plugin_specific_string</dt> 
 
<dt>--no-rerun-failed</dt> 
<dd>Re-Run failed tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-missed</dt> 
 
<dt>--rerun-missed=path/to/log.jsonl</dt> 
 
<dt>--rerun-missed=plugin_specific_string</dt> 
 
<dt>--no-rerun-missed</dt> 
<dd>Run missed tests from a previously aborted/stopped run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-modes failed,missed,...</dt> 
 
<dt>--rerun-modes all</dt> 
 
<dt>--rerun-modes failed</dt> 
 
<dt>--rerun-modes missed</dt> 
 
<dt>--rerun-modes passed</dt> 
 
<dt>--rerun-modes retried</dt> 
 
<dt>--rerun-mode failed,missed,...</dt> 
 
<dt>--rerun-mode all</dt> 
 
<dt>--rerun-mode failed</dt> 
 
<dt>--rerun-mode missed</dt> 
 
<dt>--rerun-mode passed</dt> 
 
<dt>--rerun-mode retried</dt> 
 
<dt>--no-rerun-modes</dt> 
<dd>Pick which test categories to run <p>Can be specified multiple times</p> </dd> 
<dt>--rerun-passed</dt> 
 
<dt>--rerun-passed=path/to/log.jsonl</dt> 
 
<dt>--rerun-passed=plugin_specific_string</dt> 
 
<dt>--no-rerun-passed</dt> 
<dd>Re-Run passed tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-plugin Foo</dt> 
 
<dt>--rerun-plugin +App::Yath::Plugin::Foo</dt> 
 
<dt>--no-rerun-plugin</dt> 
<dd>What plugin(s) should be used for rerun (will fallback to other plugins if the listed ones decline the value, this is just used ot set an order of priority) <p>Can be specified multiple times</p> </dd> 
<dt>--rerun-retried</dt> 
 
<dt>--rerun-retried=path/to/log.jsonl</dt> 
 
<dt>--rerun-retried=plugin_specific_string</dt> 
 
<dt>--no-rerun-retried</dt> 
<dd>Re-Run retried tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--search ARG</dt> 
 
<dt>--search=ARG</dt> 
 
<dt>--no-search</dt> 
<dd>List of tests and test directories to use instead of the default search paths. Typically these can simply be listed as command line arguments without the --search prefix. <p>Can be specified multiple times</p> </dd> 
<dt>--show-changed-files</dt> 
 
<dt>--no-show-changed-files</dt> 
<dd>Print a list of changed files if any are found</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
