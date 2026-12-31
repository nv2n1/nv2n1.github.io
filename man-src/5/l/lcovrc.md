---
title: "lcovrc(5)"
name: "lcovrc"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lcovrc/"
description: "lcovrc – lcov configuration file"
---

<p>lcovrc – lcovrc documentation</p> <dl> 
<dt><b>Manual section</b></dt> 
<dd>5</dd> 
<dt><b>Manual group</b></dt> 
<dd>LCOV Configuration</dd>
</dl><h2>NAME</h2> <dl> 
<dt><b>lcovrc</b></dt> 
<dd>Configuration file for LCOV tools containing default options and settings.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>lcovrc</i> file contains configuration information for the <b>lcov</b> code coverage tool (see <b><a href="/docs/linux/man/1-lcov/">lcov</a></b>(1)).</p>
<p>The system-wide configuration file is located at <i>$|TOOL_NAME|_HOME/etc/lcovrc</i>. This is typically either <i>/etc/lcovrc</i> or <i>/usr/local/etc/lcovrc</i> but may be wherever you have installed the lcov package. To change settings for a single user, place a customized copy of this file at location <i>~/.lcovrc</i>. Where available, command-line options override configuration file settings.</p>
<p>The <i>genhtml, lcov,</i> and <i>geninfo</i> commands also support the <i>--config-file</i> option, which can be used to specify one or more files which should be used instead of the system or user default rc files. Multiple options files may be useful if you have both project- and team-specific common options and want to ensure consistency across multiple users. If multiple --config-file options are applied in the order they appear. Note that the &quot;--config-file&quot; option name must be specified in full and cannot be abbreviated. An error will occur if the option is not recognized.</p>
<p>Lines in a configuration file can either be:</p> <ul> <li>empty lines or lines consisting only of white space characters. These lines are ignored.</li> <li>comment lines which start with a hash sign ('#'). These are treated like empty lines and will be ignored.</li> <li>statements in the form 'key = value'.</li> <li>Values may be taken from environment variables via the syntax 'key = ... $ENV{ENV_VAR_NAME} ...'. <p>The substring '$ENV{ENV_VAR_NAME}' is replaced by the value of the environment variable.</p> <p>One or more environment variables may be used to set the RC value. 'key' is ignored if any of the environment variables are not set in your user environment.</p> </li>
</ul><p>A list of valid statements and their description can be found in section 'OPTIONS' below.</p>
<p><b>NOTE</b> that there is no error checking of keys in the options file: spelling errors are simply seen as values which are not used by some particular tool. If you are unsure of whether your options file is read or its values applied, you can use the <i>--verbose --verbose</i> flag to enable printing of option value overrides. (The option appears twice to enable a higher level of verbosity.)</p>
<p>Both 'list' and 'scalar' (non list) options are supported in the lcovrc file.</p>
<p>For scalar (non list) options:</p> <ul> <li>if specified on the command line and in the lcovrc file, the value specified on the command line wins. The value from the RC file is ignored.</li> <li>Scalar options include: 'criteria_script = ...', 'genhtml_annotate_script = ...', 'version_script = ...', etc.</li>
</ul><p>For list options:</p> <dl> 
<dt>•</dt> 
<dd>the RC file entry can be used multiple times; each use appends to the list. For example, the entry below will result in two 'omit' patterns which will both be checked:</dd>
</dl> 
<pre># note explicit start/end line markers in the regexp
omit_lines = ^\\s+//\\s*MY_EXCLUDE_MARKER\\s*$
# Note that the regexp below matches anywhere on the line
omit_lines = NR_CM_DBG_PRINT
</pre>
<ul> <li>If entries are specified on the command line, then the RC file entries are ignored: command line wins. If entries are specified in more than one RC file (<i>i.e.</i>, multiple --config-file arguments are supplied), then RC files are applied in order of appearance, and list entries are appended in order. For most list-type options, order is not important.</li> <li>list options include:</li>
</ul> 
<pre>filter = ...
exclude = ...
ignore = ...
substitute = ...
omit_lines = ...
erase_functions = ...
genhtml_annotate_script = ...
</pre>
<p><i>etc.</i> For a complete set of list options, see the documentation of each configuration option, below.</p><p><b>Example configuration:</b></p>
<p>Note that this example does not include all possible configuration options. In general: (almost) all command line options can be specified in the configuration file instead, whereas some configuration file options have no command line equivalent.</p>
<p>See the OPTIONS section below for details.</p> 
<pre>#
# Example |ToolName| configuration file
#
# include some other config file
#   e.g, user-specific options.  Note the environment variable expansion
# config_file = $ENV{HOME}/.user_lcovrc
#   or project specific - hard-coded from environment variable
# config_file = /path/to/myproject/.lcovrc
#   or in the current run directory
# config_file = $ENV{PWD}/.lcovrc
# External style sheet file
#genhtml_css_file = gcov.css
# Use 'dark' mode display (light foreground/dark background)
# rather than default
#genhtml_dark_mode = 1
# Alternate header text to use at top of each page
#genhtml_header = Coverage report for my project
# Alternate footer text to use at the bottom of each page
#genhtml_footer = My footer text
# Coverage rate limits
genhtml_hi_limit = 90
genhtml_med_limit = 75
# Ignore some errors (comma-separated list)
#ignore_errors = empty,mismatch
# Stop emitting message after this number have been printed
# 0 == no limit
max_message_count = 100
# If nonzero, do not stop when an 'ignorable error' occurs - try
#  to generate a result, however flawed.  This is equivalent to
#  the '--keep-going' command line switch.
# Default is 1:  stop when error occurs
#stop_on_error = 1
# If nonzero, treat warnings as error
# note that ignored messages will still appear as warnings
# Default is 0
#treat_warning_as_error = 1
# If set to non-zero, only issue particular warning once per file
# Default is 1
#warn_once_per_file = 1
# extension associated with lcov trace files - glob match pattern
# used as argument to 'find' - to find coverage files contained in
# a directory argument
#info_file_pattern = *.info
# list of file extensions which should be treated as C/C++ code
# (comma-separated list)
#c_file_extensions = h,c,cpp,hpp
# list of file extensions which should be treated as RTL code
# (*e.g.*, Verilog) (comma-separated list)
#rtl_file_extensions = v,vh,sv
# list of file extensions which should be treated as Java code
#java_file_extensions = java
# list of file extensions which should be treated as perl code
#perl_file_extensions = pl,pm
# list of file extensions which should be treated as python code
#python_file_extensions = py
# maximum number of lines to look at, when filtering bogus branch expressions
#filter_lookahead = 5
# if nonzero, bitwise operators '|', '&amp;', '~' indicate conditional expressions
#filter_bitwise_conditional = 1
# if nonzero, '--filter blank' is applied to blank lines, regardless
# of their hit count
#filter_blank_aggressive = 1
# Width of line coverage field in source code view
genhtml_line_field_width = 12
# Width of branch coverage field in source code view
genhtml_branch_field_width = 16
# Width of MC/DC coverage field in source code view
genhtml_mcdc_field_width = 14
# width of 'owner' field in source code view - default is 20
genhtml_owner_field_width = 20
# width of 'age' field in source code view - default is 5
genhtml_age_field_width = 5
# Width of overview image
genhtml_overview_width = 80
# Resolution of overview navigation
genhtml_nav_resolution = 4
# Offset for source code navigation
genhtml_nav_offset = 10
# Do not remove unused test descriptions if non-zero
genhtml_keep_descriptions = 0
# Do not remove prefix from directory names if non-zero
genhtml_no_prefix = 0
# Do not create source code view if non-zero
genhtml_no_source = 0
# Specify size of tabs
genhtml_num_spaces = 8
# Include color legend in HTML output if non-zero
genhtml_legend = 0
# Include HTML file at start of HTML output
#genhtml_html_prolog = prolog.html
# Include HTML file at end of HTML output
#genhtml_html_epilog = epilog.html
# Use custom HTML file extension
#genhtml_html_extension = html
# Compress all generated html files with gzip.
#genhtml_html_gzip = 1
# Include sorted overview pages
genhtml_sort = 1
# Display coverage data in hierarchical directory structure
# (rather than flat/3 level)
#genhtml_hierarchical = 1
# Display coverage data using 'flat' view
#genhtml_flat_view = 1
# Specify the character set of all generated HTML pages
genhtml_charset=UTF-8
# Allow HTML markup in test case description text if non-zero
genhtml_desc_html=0
# Specify the precision for coverage rates
#genhtml_precision=1
# Show missed counts instead of hit counts
#genhtml_missed=1
# group function aliases in report - see '--merge' section in man(1) genhtml
#merge_function_aliases = 1
# If set, suppress list of aliases in function detail table
#suppress_function_aliases = 1
# If set, derive function end line from line coverpoint data - default ON
#derive_function_end_line = 1
# If set, derive function end lines for all file types.
# By default, we derive end lines for C/C++ files only
#
#derive_end_line_all_files = 0
# Maximum size of function (number lines) which will be checked by '--filter trivial'
#trivial_function_threshold = 5
# Set threshold for hit count which tool should deem likely to indicate
# a toolchain bug (corrupt coverage data)
# excessive_count_threshold = number
# Demangle C++ symbols
# Call multiple times to specify command and command line arguments
#  ('-Xlinker'-like behaviour)
#demangle_cpp = c++filt
# Location of the gcov tool
#geninfo_gcov_tool = gcov
# Adjust test names if non-zero
#geninfo_adjust_testname = 0
# Ignore testcase names in .info file
forget_testcase_names = 0
# Calculate and/or compute checksum for each line if non-zero
checksum = 0
# Enable libtool compatibility mode if non-zero
geninfo_compat_libtool = 0
# Specify whether to capture coverage data for external source
# files
#geninfo_external = 1
# Specify whether to capture coverage data from compile-time data files
# which have no corresponding runtime data.
#geninfo_capture_all = 1
# Use gcov's --all-blocks option if non-zero
#geninfo_gcov_all_blocks = 1
# Adjust 'executed' non-zero hit count of lines which contain no branches
# and have attribute '&quot;unexecuted_blocks&quot;: true'
#geninfo_unexecuted_blocks = 0
# Specify compatibility modes (same as \-\-compat option
# of geninfo)
#geninfo_compat = libtool=on, hammer=auto, split_crc=auto
# Specify if geninfo should try to automatically determine
# the base-directory when collecting coverage data.
geninfo_auto_base = 1
# Use gcov intermediate format? Valid values are 0, 1, auto
geninfo_intermediate = auto
# Specify if exception branches should be excluded from branch coverage.
no_exception_branch = 0
# Directory containing gcov kernel files
lcov_gcov_dir = /proc/gcov
# Location for temporary directories
lcov_tmp_dir = /tmp
# Show full paths during list operation if non-zero
lcov_list_full_path = 0
# Specify the maximum width for list output. This value is
# ignored when lcov_list_full_path is non-zero.
lcov_list_width = 80
# Specify the maximum percentage of file names which may be
# truncated when choosing a directory prefix in list output.
# This value is ignored when lcov_list_full_path is non-zero.
lcov_list_truncate_max = 20
# Specify if function coverage data should be collected, processed, and
# displayed.
function_coverage = 1
# Specify if branch coverage data should be collected, processed, and
# displayed.
branch_coverage = 0
# Specify if Modified Condition / Decision Coverage data should be collected,
#  processed, and displayed.
mcdc_coverage = 0
# Ask lcov/genhtml/geninfo to return non-zero exit code if branch coverage is
# below specified threshold percentage.
fail_under_branches = 75.0
# Ask lcov/genhtml/geninfo to return non-zero exit code if line coverage is
# below specified threshold percentage.
#fail_under_lines = 97.5
# Specify JSON module to use, or choose best available if
# set to auto
lcov_json_module = auto
# Specify maximum number of parallel slaves
# default: 1 (no parallelism)
#parallel = 1
# Specify maximum memory to use during parallel processing, in Mb.
# Do not fork if estimated memory consumption exceeds this number.
# default: 0 (no limit)
#memory = 1024
# Specify the number of consecutive fork() failures to allow before
# giving up
# max_fork_fails = 5
# Seconds to wait after failing to fork() before retrying
# fork_fail_timeout = 10
# Throttling control:  specify a percentage of system memory to use as
maximum during parallel processing.
# Do not fork if estimated memory consumption exceeds the maximum.
# this value is used only if the maximum memory is not set.
# default: not set
#memory_percentage = 75
# Character used to split list-type parameters
#  - for example, the list of &quot;--ignore_errors source,mismatch&quot;
# default: , (comma)
#split_char = ,
# use case insensitive compare to find matching files, for include/exclude
#  directives, etc
#case_insensitive = 0
# override line default line exclusion regexp
#lcov_excl_line = LCOV_EXCL_LINE
# override branch exclusion regexp
#lcov_excl_br_line = LCOV_EXCL_BR_LINE
# override exception branch exclusion regexp
#lcov_excl_exception_br_line = LCOV_EXCL_EXCEPTION_BR_LINE
# override start of exclude region regexp
#lcov_excl_start = LCOV_EXCL_START
# override end of exclude region regexp
#lcov_excl_stop = LCOV_EXCL_STOP
# override unreachable line default line exclusion regexp
#lcov_unreachable_line = LCOV_UNREACHABLE_LINE
# override start of unreachable region regexp
#lcov_unreachable_start = LCOV_UNREACHABLE_START
# override end of unreachable region regexp
#lcov_unreachable_stop = LCOV_UNREACHABLE_STOP
# override start of branch exclude region regexp
#lcov_excl_br_start = LCOV_EXCL_BR_START
# override start of exclude region regexp
#lcov_excl_br_stop = LCOV_EXCL_BR_STOP
# override start of exclude region regexp
#lcov_excl_exception_br_start = LCOV_EXCL_EXCEPTION_BR_START
# override start of exclude region regexp
#lcov_excl_exception_br_stop = LCOV_EXCL_EXCEPTION_BR_STOP
</pre>
 <h2>CONFIG_FILE = FILENAME</h2>
<p>Include another config file.</p>
<p>Inclusion is equivalent to inserting the text from <i>filename</i> at this point in the current file. As a result, settings from the included file are processed after earlier settings in the current file, but before later settings from the current file. As a result:</p>
<p><b>Scalar options</b> set earlier in the current file are overridden by settings from the included file, and scalar options from the included file are overridden by later setting in the current file.</p>
<p><b>Array options</b> from earlier in the current file appear before setting from the included file, and array options from later in the current file appear after.</p>
<p>Config file inclusion is recursive: an included config file may include another file - and so on. Inclusion loops are not supported and will result in a <i>usage</i> error.</p>
<p>The most common usecase for config file inclusion is so that a site-wide or project-wide options file can include a user-specific or module-specific options file - for example, as</p> 
<pre>...
config_file = $ENV{HOME}/.lcovrc_user
...
</pre>
<h2>GENHTML_CSS_FILE = FILENAME</h2>
<p>Specify an external style sheet file. Use this option to modify the appearance of the HTML output as generated by <b>genhtml</b>. During output generation, a copy of this file will be placed in the output directory.</p>
<p>This option corresponds to the --css-file command line option of <b>genhtml</b>.</p>
<p>By default, a standard CSS file is generated.</p> <h2>GENHTML_HEADER = STRING</h2>
<p>Specify header text to use at top of each HTML page.</p>
<p>This option corresponds to the --header-title command line option of <b>genhtml</b>.</p>
<p>Default is &quot;LCOV - (differential )? coverage report&quot;</p> <h2>GENHTML_FOOTER = STRING</h2>
<p>Specify footer text to use at bottom of each HTML page.</p>
<p>This option corresponds to the --footer command line option of <b>genhtml</b>.</p>
<p>Default is LCOV tool version string.</p> <h2>GENHTML_DARK_MODE = 0 | 1</h2>
<p>If non-zero, display using light text on dark background rather than dark text on light background.</p>
<p>This option corresponds to the --dark-mode command line option of <b>genhtml</b>.</p>
<p>By default, a 'light' palette is used.</p>
<p><b>genhtml_hi_limit</b> = <i>hi_limit</i> <b>genhtml_med_limit</b> = <i>med_limit</i> -----------------------------------</p>
<p>Specify coverage rate limits for classifying file entries. Use this option to modify the coverage rates (in percent) for line, function and branch coverage at which a result is classified as high, medium or low coverage. This classification affects the color of the corresponding entries on the overview pages of the HTML output:</p> 
<pre>High:   hi_limit  &lt;= rate &lt;= 100        default color: green
Medium: med_limit &lt;= rate &lt; hi_limit    default color: yellow
Low:    0         &lt;= rate &lt; med_limit   default color: red
</pre>
<p>Defaults are 90 and 75 percent.</p>
<p>There are also options to configure different thresholds for line, branch, and function coverages. See below.</p>
<p><b>genhtml_line_hi_limit</b> = <i>line_hi_limit</i> <b>genhtml_line_med_limit</b> = <i>line_med_limit</i> ----------------------------------------------</p>
<p>Specify specific threshold for line coverage limits used to decide whether a particular line coverage percentage is classified as high, medium, or low coverage. If the line-specific values are not specified, then the default <i>genhtml_med_limit</i> or <i>genhtml_hi_limit</i> values are used.</p>
<p><b>genhtml_branch_hi_limit</b> = <i>branch_hi_limit</i> <b>genhtml_branch_med_limit</b> = <i>branch_med_limit</i> --------------------------------------------------</p>
<p>Specify specific threshold for branch coverage limits used to decide whether a particular branch coverage percentage is classified as high, medium, or low coverage. If the branch-specific values are not specified, then the default <i>genhtml_med_limit</i> or <i>genhtml_hi_limit</i> values are used.</p>
<p><b>genhtml_function_hi_limit</b> = <i>function_hi_limit</i> <b>genhtml_function_med_limit</b> = <i>function_med_limit</i> ------------------------------------------------------</p>
<p>Specify specific threshold for function coverage limits used to decide whether a particular function coverage percentage is classified as high, medium, or low coverage. If the function-specific values are not specified, then the default <i>genhtml_med_limit</i> or <i>genhtml_hi_limit</i> value is used.</p> <h2>RTL_FILE_EXTENSIONS = STR[,STR]+</h2>
<p>Specify a comma-separated list of file extensions which should be assumed to be RTL code (<i>e.g.</i>, Verilog).</p>
<p>If not specified, the default set is 'v,vh,sv,vhdl?'. There is no command line option equivalent.</p>
<p>This option is used by genhtml and lcov.</p> <h2>INFO_FILE_PATTERN = STR</h2>
<p>Specify a glob-match pattern associated with lcov trace files (suitable as an argument to 'find'. If not specified, the default is '*.info'.</p> <h2>C_FILE_EXTENSIONS = STR[,STR]+</h2>
<p>Specify a comma-separated list of file extensions which should be assumed to be C/C++ code.</p>
<p>If not specified, the default set is 'c,h,i,C,H,I,icc,cpp,cc,cxx,hh,hpp,hxx'. If you want all files to be treated as C/C++ code, you can use: <i>c_file_extensions = .*</i></p>
<p>This parameter must be set from the lcovrc file or via the <i>--rc name=value</i> command line option; note that you may need to protect the value from shell expansion in the latter case.</p> <h2>JAVA_FILE_EXTENSIONS = STR[,STR]+</h2>
<p>Specify a comma-separated list of file extensions which should be assumed to be Java code.</p>
<p>If not specified, the default set is 'java'. If you want all files to be treated as Java code, you can use: <i>java_file_extensions = .*</i></p>
<p>This parameter must be set from the lcovrc file or via the <i>--rc name=value</i> command line option; note that you may need to protect the value from shell expansion in the latter case.</p> <h2>PERL_FILE_EXTENSIONS = STR[,STR]+</h2>
<p>Specify a comma-separated list of file extensions which should be assumed to be Perl code.</p>
<p>If not specified, the default set is 'pl,pm'. If you want all files to be treated as Perl code, you can use: <i>perl_file_extensions = .*</i></p>
<p>This parameter must be set from the lcovrc file or via the <i>--rc name=value</i> command line option; note that you may need to protect the value from shell expansion in the latter case.</p> <h2>PYTHON_FILE_EXTENSIONS = STR[,STR]+</h2>
<p>Specify a comma-separated list of file extensions which should be assumed to be Python code.</p>
<p>If not specified, the default set is 'py'. If you want all files to be treated as Python code, you can use: <i>python_file_extensions = .*</i></p>
<p>This parameter must be set from the lcovrc file or via the <i>--rc name=value</i> command line option; note that you may need to protect the value from shell expansion in the latter case.</p> <h2>FILTER_LOOKAHEAD = INTEGER</h2>
<p>Specify the maximum number of lines to look at when filtering bogus branch expressions. A larger number may catch more cases, but will increase execution time.</p>
<p>If not specified, the default set is 10. There is no command line option equivalent.</p>
<p>This option is used by genhtml and lcov.</p> <h2>FILTER_BITWISE_CONDITIONAL = 0|1</h2>
<p>If set to non-zero value, bogus branch filtering will assume that expressions containing bitwise operators '&amp;', '|', '~' are conditional expressions - and will not filter them out.</p>
<p>If not specified, the default set is 0 (do not treat them as conditional). There is no command line option equivalent.</p>
<p>This option is used by genhtml and lcov.</p> <h2>FILTER_BLANK_AGGRESSIVE = 0|1</h2>
<p>If set to non-zero value, then blank source lines will be ignored whether or not their 'hit' count is zero. See the <i>--filter blank</i> section in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>.</p>
<p>If not specified, the default set is 0 (filter blank lines only if they are not hit). There is no command line option equivalent.</p> <h2>IGNORE_ERRORS = MESSAGE_TYPE(,MESSAGE_TYPE)*</h2>
<p>Specify a message type which should be ignored.</p>
<p>This option can be used multiple times in the lcovrc file to ignore multiple message types.</p>
<p>This option is equivalent to the --ignore-errors option to geninfo, genhtml, or lcov. Note that the lcovrc file message list is not applied (those messages NOT ignored) if the '--ignore-errors' command line option is specified.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>IGNORE_UNREACHABLE_FLAG = 0 | 1</h2>
<p>When parsing a trace file, ignore 'unreachable' flags on branch expressions and MC/DC conditions - effectively, treating them as reachable.</p>
<p>Note that the <i>ignore_unreachable_flag</i> is used only when reading a trace file. It has no effect on unreachable flags set by your <i>unreachable_script</i> callback. See the <i>unreachable_script</i> section, below.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>EXPECT_MESSAGE_COUNT = MESSAGE_TYPE:EXPR(,MESSAGE_TYPE:EXPR)*</h2>
<p>Specify a constraint on the number of messages of one or more types which are expected to be produced during tool execution. If the constraint is not true, an error of type <i>count</i> will be generated.</p>
<p>Multiple constraints can be specified using a comma-separated list or by using the option multiple times.</p>
<p>Substitutions are performed on the expression before it is evaluated:</p>
<p>For example:</p> <ul> <li><b>expect_message_count = inconsistent : %C == 5</b> <p>says that you expect exactly 5 messages of this type</p> </li> <li><b>expect_message_count inconsistent : %C &gt; 6 &amp;&amp; %C &lt;= 10</b> <p>says that you expect the number of messages to be in the range (6:10].</p> </li>
</ul><p>This option is useful if errors are caused by conditions that you cannot fix - for example, due to inconsistent coverage data generated by your toolchain. In those scenarios, you may decide:</p> <ul> <li>to exclude the offending code, or</li> <li>to exclude the entire offending file(s), or</li> <li>to ignore the messages, either by converting them to warnings or suppressing them entirely.</li>
</ul><p>In the latter case, this option provides some additional safety by warning you when the count differs due to some change which occurred, giving you the opportunity to diagnose the change and/or to review message changes.</p>
<p>This option is equivalent to the <i>--expect-message-count</i> command line flag.</p> <h2>MAX_MESSAGE_COUNT = INTEGER</h2>
<p>Set the maximum number of warnings of any particular type which should be emitted. This can be used to reduce the size of log files.</p>
<p>No more warnings will be printed after this number is reached. 0 (zero) is interpreted as 'no limit'.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>MESSAGE_LOG = FILENAME</h2>
<p>Specify location to store error and warning messages (in addition to writing to STDERR). If not specified, then the default location is used.</p>
<p>This attribute is equivalent to the <i>--msg-log</i> command line option. The command line option takes precedence if both are specified.</p> <h2>STOP_ON_ERROR = 0|1</h2>
<p>If set to 0, tell the tools to ignore errors and keep going to try to generate a result - however flawed or incomplete that result might be. Note that some errors cannot be ignored and that ignoring some errors may lead to other errors.</p>
<p>The tool will return a non-zero exit code if one or more errors are detected during execution when <i>stop_on_error</i> is disabled. That is, the tool will continue execution in the presence of errors but will return an exit status.</p>
<p>This is equivalent to the <i>'--keep-going'</i> command line option.</p>
<p>Default is 1: stop when error occurs.</p>
<p>If the <i>'ignore_error msgType'</i> option is also used, then those messages will be treated as warnings rather than errors (or will be entirely suppressed if the message type appears multiple times in the ignore_messages option). Warnings do not cause a non-zero exit status.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>TREAT_WARNING_AS_ERROR = 0|1</h2>
<p>If set to 1, tell the tools that messages which are normally treated as warnings (<i>e.g.,</i> certain usage messages) should be treated as errors.</p>
<p>Note that ignored messages will still appear as warnings: see the <i>ignore_errors</i> entry, above.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>WARN_ONCE_PER_FILE = 0|1</h2>
<p>If set to 1, tell the tools to emit certain errors only once per file (rather than multiple times, if the issue occurs multiple times in the same file).</p>
<p>Default is 1: do not report additional errors.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>CHECK_DATA_CONSISTENCY = 0|1</h2>
<p>If set to 1, tell the tools to execute certain data consistency checks - <i>e.g.,</i> that function with a non-zero hit count contains at least one line with a non-zero hit count - and vice versa.</p>
<p>It may be useful to use this option to disable checking if you have inconsistent legacy data and have no way to correct or exclude it.</p>
<p>Default is 1: execute consistency checks.</p> <h2>GENHTML_LINE_FIELD_WIDTH = NUMBER_OF_CHARACTERS</h2>
<p>Specify the width (in characters) of the source code view column containing line coverage information.</p>
<p>Default is 12.</p> <h2>GENHTML_BRANCH_FIELD_WIDTH = NUMBER_OF_CHARACTERS</h2>
<p>Specify the width (in characters) of the source code view column containing branch coverage information.</p>
<p>Default is 16.</p> <h2>GENHTML_MCDC_FIELD_WIDTH = NUMBER_OF_CHARACTERS</h2>
<p>Specify the width (in characters) of the source code view column containing MC/DC coverage information.</p>
<p>Default is 14.</p> <h2>GENHTML_OWNER_FIELD_WIDTH = NUMBER_OF_CHARACTERS</h2>
<p>Specify the width (in characters) of the source code view column containing owner information (as reported by your annotation script. This option has an effect only if you are using a source annotation script: see the --annotation-script option in the genhtml man page.</p>
<p>Default is 20.</p> <h2>GENHTML_AGE_FIELD_WIDTH = NUMBER_OF_CHARACTERS</h2>
<p>Specify the width (in characters) of the source code view column containing age of the corresponding block (as reported by your annotation script). This option has an effect only if you are using a source annotation script: see the --annotation-script option in the genhtml man page.</p>
<p>Default is 5.</p> <h2>GENHTML_FRAMES = 0 | 1</h2>
<p>Specify whether source detail view should contain a navigation image. See the <i>--frame</i> entry in the <b>genhtml</b> man page.</p> <h2>GENHTML_OVERVIEW_WIDTH = PIXEL_SIZE</h2>
<p>Specify the width (in pixel) of the overview image created when generating HTML output using the --frames option of <b>genhtml</b>.</p>
<p>Default is 80.</p> <h2>GENHTML_NAV_RESOLUTION = LINES</h2>
<p>Specify the resolution of overview navigation when generating HTML output using the --frames option of <b>genhtml</b>. This number specifies the maximum difference in lines between the position a user selected from the overview and the position the source code window is scrolled to.</p>
<p>Default is 4.</p> <h2>GENHTML_NAV_OFFSET = LINES</h2>
<p>Specify the overview navigation line offset as applied when generating HTML output using the --frames option of <b>genhtml</b>.</p>
<p>Clicking a line in the overview image should show the source code view at a position a bit further up, so that the requested line is not the first line in the window. This number specifies that offset.</p>
<p>Default is 10.</p> <h2>GENHTML_KEEP_DESCRIPTIONS = 0 | 1</h2>
<p>If non-zero, keep unused test descriptions when generating HTML output using <b>genhtml</b>.</p>
<p>This option corresponds to the --keep-descriptions option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_NO_PREFIX = 0 | 1</h2>
<p>If non-zero, do not try to find and remove a common prefix from directory names.</p>
<p>This option corresponds to the --no-prefix option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_NO_SOURCE = 0 | 1</h2>
<p>If non-zero, do not create a source code view when generating HTML output using <b>genhtml</b>.</p>
<p>This option corresponds to the --no-source option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_NUM_SPACES = NUM</h2>
<p>Specify the number of spaces to use as replacement for tab characters in the HTML source code view as generated by <b>genhtml</b>.</p>
<p>This option corresponds to the --num-spaces option of <b>genhtml</b>.</p>
<p>Default is 8.</p> <h2>GENHTML_LEGEND = 0 | 1</h2>
<p>If non-zero, include a legend explaining the meaning of color coding in the HTML output as generated by <b>genhtml</b>.</p>
<p>This option corresponds to the --legend option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_HTML_PROLOG = FILENAME</h2>
<p>If set, include the contents of the specified file at the beginning of HTML output.</p>
<p>This option corresponds to the --html-prolog option of <b>genhtml</b>.</p>
<p>Default is to use no extra prolog.</p> <h2>GENHTML_HTML_EPILOG = FILENAME</h2>
<p>If set, include the contents of the specified file at the end of HTML output.</p>
<p>This option corresponds to the --html-epilog option of <b>genhtml</b>.</p>
<p>Default is to use no extra epilog.</p> <h2>GENHTML_HTML_EXTENSION = EXTENSION</h2>
<p>If set, use the specified string as filename extension for generated HTML files.</p>
<p>This option corresponds to the --html-extension option of <b>genhtml</b>.</p>
<p>Default extension is &quot;html&quot;.</p> <h2>GENHTML_HTML_GZIP = 0 | 1</h2>
<p>If set, compress all html files using gzip.</p>
<p>This option corresponds to the --html-gzip option of <b>genhtml</b>.</p>
<p>Default extension is 0.</p> <h2>GENHTML_SORT = 0 | 1</h2>
<p>If non-zero, create overview pages sorted by coverage rates when generating HTML output using <b>genhtml</b>.</p>
<p>This option can be set to 0 by using the --no-sort option of <b>genhtml</b>.</p>
<p>Default is 1.</p> <h2>GENHTML_HIERARCHICAL = 0 | 1</h2>
<p>If non-zero, the HTML report will follow the hierarchical directory structure of the source code.</p>
<p>This option is equivalent to using the --hierarchical command line option of <b>genhtml</b>. 'Hierarchical' and 'flat' views are mutually exclusive.</p>
<p>Default is 0.</p> <h2>GENHTML_FLAT_VIEW = 0 | 1</h2>
<p>If non-zero, the top-level HTML table will contain all of the files in the project and there will be no intermediate directory pages.</p>
<p>This option is equivalent to using the --flat command line option of <b>genhtml</b>. 'Hierarchical' and 'flat' views are mutually exclusive.</p>
<p>Default is 0.</p> <h2>GENHTML_SHOW_NAVIGATION = 0 | 1</h2>
<p>If non-zero, the 'source code' view summary table will contain hyperlinks from the number to the first source line in the corresponding category ('Hit' or 'Not hit') in the non-differential coverage report. Source code hyperlinks are always enabled in differential coverage reports.</p>
<p>This option is equivalent to using the --show-navigation command line option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_SHOW_OWNER_TABLE = 0 | 1 | ALL</h2>
<p>If non-zero, equivalent to the genhtml <i>--show-owners</i> flag: see <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>Default is 0.</p> <h2>COMPACT_SUMMARY_TABLES = 0 | 1</h2>
<p>If non-zero, suppress the 'Total' row in the 'date' and 'owner' summary table if there is only one element in the corresponding bin.</p>
<p>When there are a large number of files with a single author, this can cut the summary table size by almost half.</p>
<p>Default is 1 (enabled).</p> <h2>OWNER_TABLE_ENTRIES = INTEGER</h2>
<p>This option is used to tell genhtml the number of 'owner' table entries to retain in the summary table (at the top of the page) if owner table truncation is requested. Authors are sorted by quantity of un-exercised code - so elided entries will be smaller offenders: maximal offenders are retained. If the option is not set, then owner tables are not truncated.</p>
<p>This option has no effect unless <i>genhtml --show-owners</i> is enabled. See the <i>--show-owners</i> option in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>Default is not set (<i>i.e.,</i> do not truncate owner tables).</p> <h2>TRUNCATE_OWNER_TABLE = COMMA_SEPARATED_LIST</h2>
<p>This option is used to tell genhtml whether to truncate the 'owner' table at the top, directory, or file level. This option acts together with the <i>owner_table_entries</i> parameter to determine how many author entries are retained.</p>
<p>This option has no effect unless <i>genhtml --show-owners</i> is enabled and and the <i>owner_table_entries</i> configuration is set.</p>
<p>If this option is set multiple times in the lcovrc file, the values are combined to form the list of levels where truncation will occur. Similarly, if this option is not set and <i>owner_table_entries</i> is set, then the table will be truncated everywhere.</p>
<p>See the <i>--show-owners</i> option in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>Default is to not truncate the list.</p> <h2>GENHTML_SHOW_NONCODE_OWNERS = 0 | 1</h2>
<p>If non-zero, equivalent to the genhtml <i>--show-noncode</i> flag: see <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>Default is 0.</p> <h2>GENHTML_SHOW_FUNCTION_PROPORTION = 0 | 1</h2>
<p>If nonzero, add column to &quot;function coverage detail&quot; table to show the proportion of lines and branches within the function which are exercised.</p>
<p>This option is equivalent to using the --show-proportion command line option of <b>genhtml</b>.</p>
<p>Default is 0.</p> <h2>GENHTML_SYNTHESIZE_MISSING = 0 | 1</h2>
<p>If non-zero, equivalent to the genhtml <i>--synthesize-missing</i> flag: see <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>Default is 0.</p> <h2>GENHTML_CHARSET = CHARSET</h2>
<p>Specify the character set of all generated HTML pages.</p>
<p>Use this option if the source code contains characters which are not part of the default character set. Note that this option is ignored when a custom HTML prolog is specified (see also <b>genhtml_html_prolog</b>).</p>
<p>Default is UTF-8.</p> <h2>DEMANGLE_CPP = C++FILT</h2>
<p>If set, this option tells genhtml/lcov/geninfo to demangle C++ function names in function overviews, and gives the name of the tool used for demangling. Set this option to one if you want to convert C++ internal function names to human readable format for display on the HTML function overview page.</p>
<p>If the <i>demangle_cpp</i> option is used multiple times, then the arguments are concatenated when the callback is executed - similar to how the gcc <i>-Xlinker</i> parameter works. This provides a possibly easier way to pass arguments to your tool, without requiring a wrapper script. In that case, your callback will be executed as: <i>| tool-0 'tool-1; ...</i> Arguments are quoted when passed to the shell, in order to handle parameters which contain spaces.</p>
<p>Note that the demangling tool is called via a pipe, and is expected to read from stdin and write to stdout.</p>
<p>This option corresponds to the --demangle-cpp command line option of <b>genhtml</b>.</p>
<p>Default is not set (C++ demangling is disabled).</p> <h2>GENHTML_DESC_HTML = 0 | 1</h2>
<p>If non-zero, test case descriptions may contain HTML markup.</p>
<p>Set this option to one if you want to embed HTML markup (for example to include links) in test case descriptions. When set to zero, HTML markup characters will be escaped to show up as plain text on the test case description page.</p>
<p>Default is 0.</p> <h2>GENHTML_PRECISION = 1 | 2 | 3 | 4</h2>
<p>Specify how many digits after the decimal-point should be used for displaying coverage rates.</p>
<p>Default is 1.</p> <h2>MERGE_FUNCTION_ALIASES = 0 | 1</h2>
<p>If non-zero, group function aliases in the function detail table. See <a href="/docs/linux/man/1-man/">man</a>(1) genhtml.</p>
<p>Default is 0.</p> <h2>GENHTML_MISSED = 0 | 1</h2>
<p>If non-zero, the count of missed lines, functions, or branches is shown as negative numbers in overview pages.</p>
<p>Default is 0.</p> <h2>SUPPRESS_FUNCTION_ALIASES = 0 | 1</h2>
<p>If non-zero, do not show aliases in the function detail table.</p>
<p>If nonzero, implies that <b>merge_function_aliases</b> is enabled. See the genhtml man page for more details.</p>
<p>Default is 0.</p> <h2>DERIVE_FUNCTION_END_LINE = 0 | 1</h2>
<p>If non-zero, use 'line' coverage data to deduce the end line of each function definition. This is useful when excluding certain functions from your coverage report. See the <i>--erase-functions,</i> <i>--filter trivial</i> and <i>--show-proportion</i> options.</p>
<p>Default is 1.</p>
<p>This option is not required if you are using gcc/9 or newer; these versions report function begin/end lines directly.</p>
<p>Note that end lines are derived only for C/C++ files unless the <i>derive_function_end_lines_all_files</i> option is enabled; see the <i>c_file_extensions</i> setting, above, for the list of extensions used to identify C/C++ these files.</p>
<p>Lambda functions are ignored during end line computation. Note that lambdas are identified via function name matching - so you must enable demangling if your toolchain is too old to report demangled names in the GCOV output. See the <i>demangle_cpp</i> setting, above.</p>
<p>For languages other than C/C++: end-line derivation may compute the wrong value - <i>e.g.,</i> in cases where there are lines of code in global scope following some function definition. In this case, lcov will incorrectly associate the following code with the preceding function.</p>
<p>If this creates problems - for example, causes lcov to warn about inconsistent coverage data - then there are several possible workarounds:</p> <ul> <li>disable end-line derivation - <i>e.g.,</i> via <i>--rc derive_function_end_line=0</i>.</li> <li>exclude the offending code and/or then entire associated file.</li> <li>ignore the error message, <i>e.g.,</i> via the <i>--ignore-errors</i> command line option</li> <li>disable coverage DB consistency checks - <i>e.g.,</i> via <i>--rc check_data_consistency=0</i>.</li>
</ul><h2>DERIVE_FUNCTION_END_LINE_ALL_FILES = 0 | 1</h2>
<p>If non-zero, derive end lines for all functions, regardless of source language. By default, end lines are computed only in C/C++ files.</p>
<p>This option has no effect if <i>derive_function_end_lines</i> is disabled.</p>
<p>Default is 0 (disabled).</p> <h2>TRIVIAL_FUNCTION_THRESHOLD = INTEGER</h2>
<p>Set the maximum size of function (in number of lines) which will be checked by <i>--filter trivial filter.</i></p>
<p>Default is 5.</p> <h2>EXCESSIVE_COUNT_THRESHOLD = NUMBER</h2>
<p>Set the threshold for hit count that lcov deems excessive/unlikely/indicating a bug somewhere in your toolchain.</p>
<p>For example, it is unlikely that your job can run long enough to rack up tens of billions of hits.</p>
<p>Message type <b>excessive</b> is used to report potential issue - see the <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1), <a href="/docs/linux/man/1-lcov/">lcov</a>(1), <a href="/docs/linux/man/1-geninfo/">geninfo</a>(1)</b> man pages.</p>
<p>Default is not set. (Do not check for excessive counts.)</p> <h2>GENINFO_GCOV_TOOL = PATH_TO_GCOV</h2>
<p>Specify the location of the gcov tool (see <b><a href="/docs/linux/man/1-gcov/">gcov</a></b>(1)) which is used to generate coverage information from data files.</p>
<p>This option can be used multiple times - <i>e.g.</i>, to add arguments to the gcov callback. See the geninfo man page for details.</p> <h2>GENINFO_ADJUST_TESTNAME = 0 | 1</h2>
<p>If non-zero, adjust test names to include operating system information when capturing coverage data.</p>
<p>Default is 0.</p> <h2>FORGET_TESTCASE_NAMES = 0 | 1</h2>
<p>If non-zero, ignore testcase names in .info file. This may improve performance and reduce memory consumption if user does not need per-testcase coverage summary in coverage reports.</p>
<p>This is equivalent to the &quot;--forget-test-names&quot; lcov/genhtml option.</p>
<p>Default is 0.</p> <h2>CHECKSUM = 0 | 1</h2>
<p>If non-zero, generate source code checksums when capturing coverage data. Checksums are useful to prevent merging coverage data from incompatible source code versions but checksum generation increases the size of coverage files and the time used to generate those files.</p>
<p>This option can be overridden by the --checksum and --no-checksum command line options.</p>
<p>Default is 0.</p>
<p>Note that this options is somewhat subsumed by the <i>version_script</i> option - which does something similar, but at the 'whole file' level.</p> <h2>GENINFO_COMPAT_LIBTOOL = 0 | 1</h2>
<p>If non-zero, enable libtool compatibility mode. When libtool compatibility mode is enabled, lcov will assume that the source code relating to a .da file located in a directory named &quot;.libs&quot; can be found in its parent directory.</p>
<p>This option corresponds to the --compat-libtool and --no-compat-libtool command line option of <b>geninfo</b>.</p>
<p>Default is 1.</p> <h2>GENINFO_EXTERNAL = 0 | 1</h2>
<p>If non-zero, capture coverage data for external source files.</p>
<p>External source files are files which are not located in one of the directories (including sub-directories) specified by the --directory or --base-directory options of <b>lcov / geninfo</b>. Also see the <i>--follow</i> option and the <i>geninfo_follow_symlinks</i> and <i>geninfo_follow_file_links</i> for additional path controls.</p>
<p>Default is 1.</p> <h2>GENINFO_CAPTURE_ALL = 0 | 1</h2>
<p>If non-zero, capture coverage data from both runtime data files as well as compile time data files which have no corresponding runtime data. See the <i>--all</i> flag description in <b><a href="/docs/linux/man/1-man/">man</a>(1) geninfo</b> for more information.</p>
<p>Default is 0: do not process bare compile-time data files.</p> <h2>GENINFO_EXTERNAL = 0 | 1</h2>
<p>If non-zero, capture coverage data for external source files.</p>
<p>External source files are files which are not located in one of the directories (including sub-directories) specified by the --directory or --base-directory options of <b>lcov / geninfo</b>. Also see the <i>--follow</i> option and the <i>geninfo_follow_file_links</i> for additional path controls.</p>
<p>Default is 1.</p> <h2>GENINFO_FOLLOW_SYMLINKS = 0 | 1</h2>
<p>Equivalent to the lcov/geninfo <i>--follow</i> command line option. See <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for details.</p>
<p>Default is 0: do not modify follow symbolic links.</p> <h2>GENINFO_FOLLOW_FILE_LINKS = 0 | 1</h2>
<p>If non-zero and the lcov/geninfo <i>--follow</i> command line option is specified, then source file pathnames which contain symlinks are resolved to their actual target. Note that the parent directory of the link target may be considered 'external' and thus be removed by the <i>--no-external</i> flag.</p>
<p>Default is 0: do not modify pathnames.</p> <h2>GENINFO_GCOV_ALL_BLOCKS = 0 | 1</h2>
<p>If non-zero, call the gcov tool with option --all-blocks.</p>
<p>Using --all-blocks will produce more detailed branch coverage information for each line. Set this option to zero if you do not need detailed branch coverage information to speed up the process of capturing code coverage or to work around a bug in some versions of gcov which will cause it to endlessly loop when analyzing some files.</p>
<p>Default is 1.</p> <h2>GENINFO_UNEXECUTED_BLOCKS = 0 | 1</h2>
<p>If non-zero, adjust the 'hit' count of lines which have attribute <i>&quot;unexecuted_block&quot;: true</i> but which contain no branches and have a non-zero count. Assume that these lines are not executed.</p>
<p>Note that this option is effective only for gcov versions 9 and newer.</p>
<p>Default is 0.</p> <h2>GENINFO_COMPAT = MODE=VALUE[, MODE=VALUE,...]</h2>
<p>Specify that geninfo should enable one or more compatibility modes when capturing coverage data.</p>
<p>This option corresponds to the --compat command line option of <b>geninfo</b>.</p>
<p>Default is 'libtool=on, hammer=auto, split_crc=auto'.</p>
<p><b>geninfo_adjust_src_path</b> = <i>pattern</i> <b>=&gt;</b> <i>replacement</i> <b>geninfo_adjust_src_path</b> = <i>pattern</i> ----------------------------------------</p>
<p>Adjust source paths when capturing coverage data.</p>
<p>Use this option in situations where geninfo cannot find the correct path to source code files of a project. By providing a <i>pattern</i> in Perl regular expression format (see <b><a href="/docs/linux/man/1-perlre/">perlre</a></b>(1)) and an optional replacement string, you can instruct geninfo to remove or change parts of the incorrect source path.</p>
<p><b>Example:</b></p> <dl> 
<dt>1.</dt> 
<dd>When geninfo reports that it cannot find source file</dd>
</dl> 
<pre>/path/to/src/.libs/file.c
</pre>
<p>while the file is actually located in</p> 
<pre>/path/to/src/file.c
</pre>
<p>use the following parameter:</p> 
<pre>geninfo_adjust_src_path = /.libs
</pre>
<p>This will remove all &quot;/.libs&quot; strings from the path.</p>
<dl> 
<dt>2.</dt> 
<dd>When geninfo reports that it cannot find source file</dd>
</dl> 
<pre>/tmp/build/file.c
</pre>
<p>while the file is actually located in</p> 
<pre>/usr/src/file.c
</pre>
<p>use the following parameter:</p> 
<pre>geninfo_adjust_src_path = /tmp/build =&gt; /usr/src
</pre>
<p>This will change all &quot;/tmp/build&quot; strings in the path to &quot;/usr/src&quot;.</p><p>The <i>adjust_src_path</i> option is similar to the <i>substitution = ...</i> option - which is somewhat more general and allows you to specify multiple substitution patterns. Also see the <i>resolve_script</i> option.</p> <h2>SOURCE_DIRECTORY = DIRNAME</h2>
<p>Add 'dirname' to the list of places to look for source files. Also see the <i>--source-directory</i> entry in the <b>lcov, geninfo,</b> and <b>genhtml</b> man pages.</p>
<p>For relative source file paths <i>e.g.,</i> found in some <i>tracefile</i> or in gcov output, first look for the path from 'cwd' (where genhtml was invoked) and then from each alternate directory name in the order specified. The first location matching location is used.</p>
<p>This option can be specified multiple times, to add more directories to the source search path.</p>
<p>Note that the command line option overrides the RC file entries (if any).</p> <h2>BUILD_DIRECTORY = DIRNAME</h2>
<p>Add 'dirname' to the list of places to look for matching GCNO files (geninfo) or source file soft links (genhtml). See the <i>--build-directory</i> description in the <b>geninfo</b> and in the <b>genhtml</b> man page.</p>
<p>This option can be specified multiple times, to add more directories to the source search path.</p>
<p>Note that the command line option overrides the RC file entries (if any).</p> <h2>GENINFO_AUTO_BASE = 0 | 1</h2>
<p>If non-zero, apply a heuristic to determine the base directory when collecting coverage data.</p>
<p>Use this option when using geninfo on projects built with libtool or similar build environments that work with multiple base directories, <i>i.e.</i> environments, where the current working directory when invoking the compiler is not the same directory in which the source code file is located, and in addition, is different between files of the same project.</p>
<p>Default is 1.</p> <h2>GENINFO_INTERMEDIATE = 0 | 1 | AUTO</h2>
<p>Specify whether to use gcov intermediate format</p>
<p>Use this option to control whether geninfo should use the gcov intermediate format while collecting coverage data. The use of the gcov intermediate format should increase processing speed. It also provides branch coverage data when using the --initial command line option.</p>
<p>Valid values are 0 for off, 1 for on, and &quot;auto&quot; to let geninfo automatically use immediate format when supported by gcov.</p>
<p>Default is &quot;auto&quot;.</p> <h2>NO_EXCEPTION_BRANCH = 0 | 1</h2>
<p>Specify whether to exclude exception branches from branch coverage. Whether C++ exception branches are identified and removed is dependent on your compiler/toolchain correctly marking them in the generated coverage data.</p>
<p>This option is used by lcov, geninfo, genhtml.</p>
<p>The value <i>no_exception_branch = 1</i> is equivalent to the <i>--filter exception</i> command line option.</p>
<p>Default is 0.</p> <h2>GENINFO_CHUNK_SIZE = INTEGER [%]</h2>
<p>Specify the number of GCDA files which should be processed per-call in each child process. This parameter affects the balance of CPU time spent in the child and thus the number of completed child processes which are queued to be merged into the parent - which then affects the queuing delay. Higher queuing delay lowers the effective parallelism.</p>
<p>The default is 80% of <i>total_number_of_gcda_files / maximum_number_of_parallel_children,</i> the average number of files expected to be processed by each child. See the <i>--parallel</i> entry in the <b>geninfo</b> man page.</p>
<p>The argument may be either an integer value to be used as the chunk size or a percentage of the average number files processed per child.</p>
<p>This option has no effect unless the <i>--parallel</i> option has been specified.</p> <h2>GENINFO_INTERVAL_UPDATE = INTEGER</h2>
<p>Set the percentage of GCDA files which should be processed between console/progress updates. This setting may be useful for parameter tuning and debugging apparent performance issues.</p>
<p>The default is 5%.</p>
<p>This option has no effect unless the <i>--parallel</i> option has been specified.</p> <h2>LCOV_FILTER_CHUNK_SIZE = INTEGER [%]</h2>
<p>Specify the number of source files which should be processed per-call in each child process when applying coverpoint filters - see the <b>filter = ...</b> parameter, below. This parameter affects the balance of CPU time spent in the child and thus the number of completed child processes which are queued to be merged into the parent - which then affects the queuing delay. Higher queuing delay lowers the effective parallelism.</p>
<p>The default is 80% of <i>total_number_of_source_files / maximum_number_of_parallel_children.</i></p>
<p>The argument may be either an integer value to be used as the chunk size or a percentage of the average number files processed per child.</p>
<p>This option has no effect unless the <i>--parallel</i> option has been specified and <b>lcov_filter_parallel</b> is not zero.</p> <h2>LCOV_FILTER_PARALLEL = 0 | 1</h2>
<p>This option specifies whether coverpoint filtering should be done serially or in parallel. If the number of files to process is very large, then parallelization may improve performance.</p>
<p>This option has no effect unless the <i>--parallel</i> option has been specified.</p>
<p>The default is 1 (enabled).</p> <h2>LCOV_GCOV_DIR = PATH_TO_KERNEL_COVERAGE_DATA</h2>
<p>Specify the path to the directory where kernel coverage data can be found or leave undefined for auto-detection.</p>
<p>Default is auto-detection.</p> <h2>LCOV_TMP_DIR = TEMP</h2>
<p>Specify the location of a directory used for temporary files.</p>
<p>Default is '/tmp'.</p> <h2>LCOV_LIST_FULL_PATH = 0 | 1</h2>
<p>If non-zero, print the full path to source code files during a list operation.</p>
<p>This option corresponds to the --list-full-path option of <b>lcov</b>.</p>
<p>Default is 0.</p> <h2>LCOV_LIST_MAX_WIDTH = WIDTH</h2>
<p>Specify the maximum width for list output. This value is ignored when lcov_list_full_path is non-zero.</p>
<p>Default is 80.</p> <h2>LCOV_LIST_TRUNCATE_MAX = PERCENTAGE</h2>
<p>Specify the maximum percentage of file names which may be truncated when choosing a directory prefix in list output. This value is ignored when lcov_list_full_path is non-zero.</p>
<p>Default is 20.</p> <h2>FUNCTION_COVERAGE = 0 | 1</h2>
<p>Specify whether lcov/geninfo/genhtml should generate, process, and display function coverage data.</p>
<p>Turning off function coverage by setting this option to 0 can slightly reduce memory and CPU time consumption when lcov is collecting and processing coverage data, as well as reduce the size of the resulting data files.</p>
<p>This option can be overridden by the <i>--function-coverage</i> and <i>--no-function-coverage</i> command line options.</p>
<p>Default is 1.</p> <h2>BRANCH_COVERAGE = 0 | 1</h2>
<p>Specify whether lcov/geninfo should generate, process, and display branch coverage data.</p>
<p>Turning off branch coverage by setting this option to 0 can reduce memory and CPU time consumption when lcov is collecting and processing coverage data, as well as reduce the size of the resulting data files.</p>
<p>This option can be overridden by the <i>--branch-coverage</i> and <i>--no-branch-coverage</i> command line options.</p>
<p>Default is 0.</p> <h2>MCDC_COVERAGE = 0 | 1</h2>
<p>Specify whether lcov/geninfo should generate, process, and display Modified Condition / Decision Coverage (MC/DC) coverage data.</p>
<p>Turning off MC/DC coverage by setting this option to 0 can reduce memory and CPU time consumption when lcov is collecting and processing coverage data, as well as reduce the size of the resulting data files.</p>
<p>This option can be overridden by the <i>--mcdc-coverage</i> command line option.</p>
<p>Default is 0 (not enabled).</p>
<p>See the MC/DC section of <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for more details</p> <h2>LCOV_EXCL_LINE = EXPRESSION</h2>
<p>Specify the regular expression of lines to exclude. Line, branch, and function coverpoints are associated with lines where this regexp is found are dropped.</p>
<p>There are at least 2 (moderately) common use cases for custom exclusion markers:</p> <ul> <li>You are using multiple tools for coverage analysis, each of which has its own directives, and you don't want to complicate your source code with directives for each of them.</li> <li>You want to exclude different regions/different types of code in different contexts - for example, to ignore or not ignore debug/trace code depending on your team.</li>
</ul><p>Default is 'LCOV_EXCL_LINE'.</p> <h2>LCOV_EXCL_BR_LINE = EXPRESSION</h2>
<p>Specify the regular expression of lines to exclude from branch coverage. Branch coverpoints are associated with lines where this regexp is found are dropped. (Line and function coverpoints are not affected.)</p>
<p>Default is 'LCOV_EXCL_BR_LINE'.</p> <h2>LCOV_EXCL_EXCEPTION_BR_LINE = EXPRESSION</h2>
<p>Specify the regular expression of lines to exclude from exception branch coverage. Exception-related Branch coverpoints associated with lines where this regexp is found are dropped. (Line, function coverpoints are not affected. Branch coverpoints which are not associated with exceptions are also not affected.)</p>
<p>Also see 'geninfo_no_exception_branch'; if nonzero, then all identified exception branches will be removed.</p>
<p>Note that this feature requires support from your compiler - and thus may not ignore all exception-related coverpoints.</p>
<p>Default is 'LCOV_EXCL_EXCEPTION_BR_LINE'.</p> <h2>LCOV_EXCL_START = EXPRESSION</h2>
<p>Specify the regexp mark the start of an exception region All coverpoints within exception regions are dropped.</p>
<p>Default is 'LCOV_EXCL_START'.</p> <h2>LCOV_EXCL_STOP = EXPRESSION</h2>
<p>Specify the regexp mark the end of an exception region</p>
<p>Default is 'LCOV_EXCL_STOP'.</p> <h2>LCOV_EXCL_BR_START = EXPRESSION</h2>
<p>Specify the regexp used to mark the start of a region where branch coverpoints are excluded. Line and function coverpoints within the region are not excluded.</p>
<p>Default is 'LCOV_EXCL_BR_START'.</p> <h2>LCOV_EXCL_BR_STOP = EXPRESSION</h2>
<p>Specify the regexp used to mark the end of a region where branch coverpoints are excluded.</p>
<p>Default is 'LCOV_EXCL_BR_STOP'.</p> <h2>LCOV_EXCL_EXCEPTION_BR_START = EXPRESSION</h2>
<p>Specify the regexp used to mark the start of a region where branch coverpoints associated with exceptions are excluded. Line, function, and non-exception branch coverpoints within the region are not excluded.</p>
<p>Also see 'geninfo_no_exception_branch'; if nonzero, then all identified exception branches will be removed.</p>
<p>Note that exception branch coverpoint identification requires support from your compiler - and thus may not ignore all exception-related coverpoints.</p>
<p>Default is 'LCOV_EXCL_EXCEPTION_BR_START'.</p> <h2>LCOV_EXCL_EXCEPTION_BR_STOP = EXPRESSION</h2>
<p>Specify the regexp used to mark the end of a region where exception-related branch coverpoints are excluded.</p>
<p>Default is 'LCOV_EXCL_EXCEPTION_BR_STOP'.</p> <h2>LCOV_UNREACHABLE_LINE = EXPRESSION</h2>
<p>Specify the regular expression of unreachable line which should be excluded from reporting, but should generate an &quot;inconsistent&quot; error if hit. That is: we believe that the marked code is unreachable, so there is a bug in the code, the placement of the directive, or both if the &quot;unreachable&quot; code is executed. Line, branch, and function coverpoints are associated with lines where this regexp is found are dropped.</p>
<p>Default is 'LCOV_UNREACHABLE_LINE'.</p> <h2>LCOV_UNREACHABLE_START = EXPRESSION</h2>
<p>Specify the regexp mark the start of an unreachable code block. All coverpoints within exception regions are dropped, but the tool will generate an &quot;inconsistent&quot; error if any code in the block is executed.</p>
<p>Default is 'LCOV_UNREACHABLE_START'.</p> <h2>LCOV_UNREACHABLE_STOP = EXPRESSION</h2>
<p>Specify the regexp mark the end of the unreachable code block.</p>
<p>Default is 'LCOV_UNREACHABLE_STOP'.</p> <h2>FAIL_UNDER_BRANCHES = PERCENTAGE</h2>
<p>Specify branch coverage threshold: if the branch coverage is below this threshold, lcov/genhtml/geninfo will generate all the normal result files and messages, but will return a non-zero exit code.</p>
<p>This option is equivalent to the --fail-under-branches lcov/genhtml/geninfo command line argument. See <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b> for more details.</p>
<p>The default is 0 (no threshold).</p> <h2>RETAIN_UNREACHABLE_COVERPOINTS_IF_EXECUTED = [0 | 1]</h2>
<p>Specify whether coverpoints in &quot;unreachable&quot; regions which are 'hit' are dropped (0) - because the region is excluded - or retained (1) - because the directive appears to be incorrect. See the &quot;Exclusion markers&quot; section in <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for more details.</p>
<p>The default is 1 (retain the coverpoints).</p> <h2>FAIL_UNDER_LINES = PERCENTAGE</h2>
<p>Specify line coverage threshold to lcov. If the line coverage is below this threshold, lcov/genhtml/geninfo will generate all the normal result files and messages, but will return a non-zero exit code.</p>
<p>This option is equivalent to the --fail-under-lines lcov/genhtml/geninfo command line argument.</p>
<p>The default is 0 (no threshold).</p> <h2>PROFILE = FILENAME</h2>
<p>If set, tells genhtml, lcov, or geninfo to generate some execution time/profile data which can be used to motivate future optimizations. It is equivalent to the <i>--profile</i> command line option.</p>
<p>If <i>filename</i> is empty, then the profile is written to the default location chosen by the application.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p>
<p>The default is unset: no data generated.</p> <h2>PARALLEL = INTEGER</h2>
<p>Tells genhtml, lcov, or geninfo the maximum number of simultaneous processes to use. Zero means to use as many cores as are available on the machine. The default is 1 (one) - which means to process sequentially (no parallelism).</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>MEMORY = INTEGER_MB</h2>
<p>Tells genhtml, lcov, or geninfo the maximum memory to use during parallel processing operations. Effectively, the process will not fork() if this limit would be exceeded. Zero means that there is no limit. The default is 0 (zero) - which that there is no explicit limit.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>MEMORY_PERCENTAGE = NUMBER</h2>
<p>Tells genhtml, lcov, or geninfo the maximum memory to use during parallel processing operations. Maximum is computed as a percentage of the total memory available on the system; for example, '75' would use limit to 75% of total memory, whereas 150.5 would limit to 150.5% (<i>i.e.,</i> larger than the total available. Effectively, the process will not fork() if this limit would be exceeded. Note that this value is used only if the maximum memory value is not set explicitly - either by a the <i>--memory</i> command line option or the <i>memory = integer</i> configuration file setting.</p>
<p>The default is not set.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>MAX_FORK_FAILS = INTEGER</h2>
<p>Tells genhtml, lcov, or geninfo the number of consecutive fork() failures to ignore during <i>--parallel</i> execution before giving up. Note that genhtml/lcov/geninfo fail and stop immediately unless the <i>fork</i> error message ignored - either via the <i>ignore_errors</i> directive (above), the <i>--ignore-errors</i> command line option, or if <i>stop_on_error</i> is disabled or the <i>--keep-going</i> command line option is used.</p>
<p>The default fork failure maximum is 5.</p> <h2>FORK_FAIL_TIMEOUT = INTEGER_SECONDS</h2>
<p>Tells genhtml, lcov, or geninfo how long to wait after a fork() failure before retrying.</p>
<p>The default is 10 (seconds).</p> <h2>MAX_TASKS_PER_CORE = INTEGER</h2>
<p>This is the maximum number of files that genhtml will handle in a single child process during parallel execution.</p>
<p>The default is 20.</p> <h2>GENHTML_DATE_BINS = INTEGER[,INTEGER..]</h2>
<p>This option is equivalent to the &quot;genhtml --date-bins&quot; option. See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>This option can be used multiple times in the lcovrc file to set multiple cutpoints.</p> <h2>GENHTML_DATELABELS = STRING[,STRING..]</h2>
<p>This option is equivalent to the &quot;genhtml --date-labels&quot; option. See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p>
<p>This option can be used multiple times in the lcovrc file to set multiple labels. The number of labels should equal one greater than number of cutpoints.</p> <h2>GENHTML_ANNOTATE_SCRIPT = PATH_TO_EXECUTABLE | PARAMETER</h2>
<p>This option is equivalent to the &quot;genhtml --annotate-script&quot; option.</p>
<p>This option can be used multiple times in the lcovrc file to specify both an annotation script and additional options which are passed to the script.</p>
<p>See the genhtml man page for details.</p> <h2>GENHTML_ANNOTATE_TOOLTIP = TOOLTIP_STRING</h2>
<p>This option sets the 'tooltip' popup which appears if user hovers mouse over the associated source code. Note that the tooltip is generated only if the annotation-script callback is successful and returns a commit ID other than &quot;NONE&quot;. Set <i>tooltip_string</i> to &quot;&quot; (empty string) to force genhtml to not produce the tooltip.</p>
<p>Substitutions are performed on <i>tooltip_string:</i></p> <ul> <li><b>%C:</b> commit ID (from annotate callback - see <i>--annotate-script</i> entry in the <b>genhtml</b> man page)</li> <li><b>%U:</b> commit author abbreviated name (returned by annotate callback)</li> <li><b>%F:</b> commit author full name (returned by annotate callback)</li> <li><b>%D:</b> commit date (as returned by annotate callback)</li> <li><b>%d:</b> commit date with time of day removed (<i>i.e.</i>, date part only)</li> <li><b>%A:</b> commit age.</li> <li><b>%l</b> source line number.</li>
</ul><h2>CONTEXT_SCRIPT = PATH_TO_EXECUTABLE_OR_MODULE | PARAMETER</h2>
<p>This option is equivalent to the <i>--context-script</i> option of genhtml/lcov/geninfo</p>
<p>This option can be used multiple times in the lcovrc file to specify both a criteria script and additional options which are passed to the script.</p>
<p>See the genhtml man page for details.</p> <h2>CRITERIA_SCRIPT = PATH_TO_EXECUTABLE_OR_MODULE | PARAMETER</h2>
<p>This option is equivalent to the <i>--criteria-script</i> option of genhtml/lcov/geninfo</p>
<p>This option can be used multiple times in the lcovrc file to specify both a criteria script and additional options which are passed to the script.</p>
<p>See the genhtml man page for details.</p> <h2>CRITERIA_CALLBACK_DATA = COMMA_SEPARATED_LIST</h2>
<p>This option is used to tell genhtml whether you want date and/or owner summary data passed back to your criteria callback. Note that summary data is always passed.</p>
<p>Note that lcov and geninfo do not record date or owner data - and so do not pass it to the callback.</p>
<p>This option can be used multiple times in the lcovrc file to specify both date and owner data should be returned, or you can specify both in a comma-separated list. Date and/or owner data will be returned if and only if your genhtml command has enabled annotation.</p>
<p>If this option is appears multiple times in the lcovrc file; the values are combined to form the list of binning types which are passed to your callback.</p>
<p>See the genhtml man page for details.</p> <h2>CRITERIA_CALLBACK_LEVELS = COMMA_SEPARATED_LIST</h2>
<p>This option is used to tell genhtml whether criteria callbacks should occur at the top, directory, or file level.</p>
<p>If this option is appears multiple times in the lcovrc file, the values are combined to form the list of report levels when your callback will be executed.</p>
<p>See the genhtml man page for details.</p> <h2>CHECK_EXISTENCE_BEFORE_CALLBACK = 0 | 1</h2>
<p>This option configures the tool to check that the file exists before calling the <i>annotate-script</i> or <i>version-script</i> callback. If set and file does not exist, a <b>source</b> error is triggered. (Note that the error may be ignored - see the <i>--ignore-error</i> option.)</p>
<p>You may want to NOT check for file existence if your callback looks up information in a non-local repository.</p>
<p>The default is 1 (check for file existence).</p> <h2>COMPUTE_FILE_VERSION = 0 | 1</h2>
<p>This option is used to tell the tool to generate missing file version information when reading a .info (coverage data) file. Version information may be missing because the data was generated by a tool which did not support versioning, or because the data was generated without the required <i>--version-script</i> argument - or for some other reason.</p>
<p>Note that this option has no effect without a version-script callback - defined by either the <i>--version-script</i> command line option or the <i>version_script</i> config file option.</p>
<p>The default is 0: do not generate missing information.</p> <h2>VERSION_SCRIPT = PATH_TO_EXECUTABLE | PARAMETER</h2>
<p>This option is equivalent to the geninfo/lcov/genhtml &quot;--version-script&quot; option.</p>
<p>This option can be used multiple times in the lcovrc file to specify both a version script and additional options which are passed to the script.</p>
<p>See the genhtml man page for details.</p> <h2>RESOLVE_SCRIPT = PATH_TO_EXECUTABLE | PARAMETER</h2>
<p>This option is equivalent to the geninfo/lcov/genhtml &quot;--resolve-script&quot; option.</p>
<p>This option can be used multiple times in the lcovrc file to specify both a resolve script and additional options which are passed to the script.</p>
<p>The resolve script provides a mechanism to find a source or data file that cannot be found by simply modify paths via substitution patterns (see <i>&quot;substitute = replace_regexp&quot;</i> above) and searching along the corresponding directory list:</p> <dl> 
<dt><b><b>geninfo</b>:</b></dt> 
<dd>the <i>&quot;'build_directory = dirname'&quot;</i> config file entry or <i>--build=directory</i> command line option, used to search for GCNO files,</dd> 
<dt><b><b>geninfo/genhtml/lcov</b>:</b></dt> 
<dd>the <i>&quot;'source_directory = dirname'&quot;</i> config file entry or <i>--source=directory</i> command line option, used to search for source files.</dd>
</dl><p>The resolve script is called as:</p>
<p><b>resolve_script</b> [callback_args] <i>file_name</i></p>
<p>or</p>
<p><i>$resolve_callback</i> = <b>resolve_module</b> -&gt;new([callback_args])</p>
<p>to initialize the callback, then</p>
<p><i>$resolve_callback</i>-&gt;``resolve`` <i>(file_name)</i></p>
<p>to find the actual file location.</p>
<p>If necessary, the callback can check the suffix of the filename to determine whether it should look for either a source or data file.</p>
<p>The script should return either empty string (file not found/no such file) or the actual path name. The returned path may be either absolute or relative to CWD.</p> <h2>SELECT_SCRIPT = PATH_TO_EXECUTABLE | PARAMETER</h2>
<p>This option is equivalent to the genhtml &quot;--select-script&quot; option.</p>
<p>This option can be used multiple times in the lcovrc file to specify both a select script and additional options which are passed to the script.</p>
<p>The select script provides a mechanism to decide whether a particular source line is interesting - whether it should be included in the generated coverage report - or not.</p>
<p>Lines which are not selected but fall within <i>num_context_lines</i> of a selected line are also included in the report. See below.</p>
<p>Note that selection is fundamentally intended to show regions of code with some surrounding context. It might not do what you expect if there is no code - <i>e.g.</i>, if the region of interest has been compiled out via compiler or exclusion directives. For example: when selecting based on SHA or changelist ID, an inserted comment will not be selected unless it is within <i>num_context_lines</i> of an inserted or changed line of code.</p>
<p>The select script is called as:</p>
<p><b>select_script</b> [callback_args] <i>lineDataJson annotateDataJson fileName lineNumber</i></p>
<p>or as:</p>
<p><i>$selectCallback</i> = <b>select_module</b> -&gt;new([callback_args])</p>
<p>to initialize the callback object, then as</p>
<p><i>$selectCallback</i> <b>select</b> <i>(lineDataRef annotateDataRef fileName lineNumber)</i></p>
<p>to determine selection, where</p> <ul> <li><i>fileName</i> is the name of the source file and</li> <li><i>lineNumber</i> is the source file line number, indexed from zero,</li> <li><i>lineDataJson</i> is a json-encoded LineData structure (see the lcovutil.pm source code), and</li> <li><i>annotateDataJson</i> is the json-encoded data returned by your <i>annotate-script</i> (see the <i>--annotate-script</i> parameter in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>.), or the empty string if there are no annotations for this file.</li>
</ul><p>The module callback is similar except that is passed objects rather than JSON encodings of the objects.</p>
<p>The script should return &quot;1&quot; or &quot;0&quot;.</p>
<p>See example implementation <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/select.pm</b>.</p> <h2>UNREACHABLE_SCRIPT = PATH_TO_MODULE | PARAMETER</h2>
<p>This option is equivalent to the geninfo/lcov/genhtml &quot;--unreachable-script&quot; option.</p>
<p>This option can be used multiple times in the lcovrc file to specify both a module script and additional options which are passed to the callback.</p>
<p>See the genhtml man page for details.</p> <h2>NUM_CONTEXT_LINES = INTEGER</h2>
<p>Set the number of lines around each selected line which is included in the report - see <i>select_script = ...</i> above and the <i>--select-script</i> command line option in <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>.</p> <h2>FILTER = STR[,STR...]</h2>
<p>This option is equivalent to the --filter option to geninfo, lcov, and genhtml. See the genhtml man page for details.</p>
<p>This option can be used multiple times in the lcovrc file to enable multiple filters. The filters specified in the lcovrc file are appended to the list specified on the command line.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>EXCLUDE = GLOB_PATTERN</h2>
<p>This option is equivalent to the --exclude option to geninfo, lcov, and genhtml. See the lcov man page for details.;</p>
<p>This option can be used multiple times in the lcovrc file to specify multiple patterns to exclude. The patterns specified in the lcovrc file are appended to the list specified on the command line.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>INCLUDE = GLOB_PATTERN</h2>
<p>This option is equivalent to the --include option to geninfo, lcov, and genhtml. See the lcov man page for details.;</p>
<p>This option can be used multiple times in the lcovrc file to specify multiple patterns to include. The patterns specified in the lcovrc file are appended to the list specified on the command line.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>SIMPLIFY_SCRIPT = PATH_TO_EXECUTABLE | PARAMETER</h2>
<p>This option is equivalent to the genhtml <i>--simplify-script</i> option. This option can be used multiple times in the lcovrc file to specify both a simplify script and additional options which are passed to the script.</p>
<p>See <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b> for details.</p> <h2>SUBSTITUTE = REGEXP</h2>
<p>This option is equivalent to the --substitute option to geninfo, lcov, and genhtml. See the lcov man page for details.;</p>
<p>This option can be used multiple times in the lcovrc file to specify multiple substitution patterns. If patterns are specified on both the command line and in the lcovrc file, then the command line patterns are used and the lcovrc patterns are dropped.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>OMIT_LINES = REGEXP</h2>
<p>This option is equivalent to the --omit-lines option to geninfo, lcov, and genhtml. See the genhtml man page for details.</p>
<p>This option can be used multiple times in the lcovrc file to specify multiple patterns to exclude. The patterns specified in the lcovrc file are appended to the list specified on the command line.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>ERASE_FUNCTIONS = REGEXP</h2>
<p>This option is equivalent to the --erase-functions option to geninfo, lcov, and genhtml. See the genhtml man page for details.</p>
<p>This option can be used multiple times in the lcovrc file to specify multiple patterns to exclude. The patterns specified in the lcovrc file are appended to the list specified on the command line.</p>
<p>This option is used by genhtml, lcov, and geninfo.</p> <h2>LCOV_JSON_MODULE = MODULE | AUTO</h2>
<p>Specify the JSON module to use, or choose best available from a set of alternatives if set to 'auto'. Note that some JSON modules are slower than others (notably JSON::PP can be very slow compared to JSON::XS).</p>
<p>Default is 'auto'.</p> <h2>SPLIT_CHAR = CHAR</h2>
<p>Specify the character (or regexp) used to split list-like parameters which have been passed as a single string. This parameter is useful in the case that you need want to use a multi-option string but one or more of the options contains a comma character which would otherwise be seen as a delimiter.</p>
<p>Default is ',' (comma - no quotes).</p> <h2>SCOPE_REGEXP = REGEXP</h2>
<p>Print debug messages for data in filenames which match <i>regexp.</i> Only certain categories of message are logged; the set changes from time to time - depending on debug need.</p> <h2>CASE_INSENSITIVE = [0|1]</h2>
<p>Specify whether string comparison is case insensitive when finding matching filenames, checking include/exclude directives, etc.</p>
<p>Note that mixed-case or lower-case pathnames may be passed to your --version-script and --annotate-script callbacks when case-insensitive matching is used. Your callbacks must handle potential differences in case.</p>
<p>Default is '0': case sensitive matching.</p> <h2>SORT_INPUT = [0|1]</h2>
<p>Specify whether to sort file names before capture and/or aggregation. Sorting reduces certain types of processing order-dependent output differences - <i>e.g.,</i> due to ambiguities in branch data generated by gcc.</p>
<p>Default is '0': no sorting - process files in the order they were specified on the command line and/or were found during traversal of the filesystem.</p> <h2>FILES</h2> <dl> 
<dt><b><i>$|TOOL_NAME|_HOME/etc/lcovrc</i></b></dt> 
<dd>The system-wide <b>lcov</b> configuration file.</dd> 
<dt><b><i>~/.lcovrc</i></b></dt> 
<dd>The individual per-user configuration file.</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b></p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
