---

title: "genhtml(1)"
name: "genhtml"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genhtml/"
description: "genhtml – genhtml documentation"
---

<p>genhtml – genhtml documentation</p> <h2>NAME</h2> <dl> 
<dt><b>genhtml</b></dt> 
<dd>Generate HTML view from LCOV coverage data files - including differential coverage analysis, age and author binning, and various visualization options.</dd>
</dl><h2>SYNOPSIS</h2>
<pre><code>genhtml [ -h | --help ] [ --version ]
    [ -q | --quiet ]
    [ -v | --verbose ]
    [ --debug ] [ --validate ]
    [ -s | --show-details ]
    [ -f | --frames ]
    [ -b | --baseline-file baseline-file-pattern ]
    [ -o | --output-directory output-directory ]
    [ --header-title banner ]
    [ --footer string ]
    [ -t | --title title ]
    [ -d | --description-file description-file ]
    [ -k | --keep-descriptions ] [ -c | --css-file css-file ]
    [ -p | --prefix prefix ] [ --no-prefix ]
    [ --build-directory directory ]
    [ --source-directory dirname ]
    [ --no-source ] [ --no-html ]
    [ --num-spaces num ] [ --highlight ]
    [ --legend ] [ --html-prolog prolog-file ]
    [ --html-epilog epilog-file ] [ --html-extension extension ]
    [ --html-gzip ] [ --sort-tables ] [ --no-sort ]
    [ --function-coverage ] [ --no-function-coverage ]
    [ --branch-coverage ] [ --no-branch-coverage ]
    [ --mcdc-coverage ]
    [ --demangle-cpp [ param ] ]
    [ --msg-log [ log_file_name ] ]
    [ --ignore-errors errors ]
    [ --expect-message-count message_type=expr[,message_type=expr..] ]
    [ --keep-going ] [ --config-file config-file ]
    [ --profile [ profile-file ] ]
    [ --history-script callback ]
    [ --rc keyword = value ]
    [ --precision num ] [ --missed ]
    [ --merge-aliases ]
    [ --suppress-aliases ]
    [ --forget-test-names ]
    [ --dark-mode ]
    [ --baseline-title title ]
    [ --baseline-date date ]
    [ --current-date date ]
    [ --diff-file diff-file ]
    [ --annotate-script script ]
    [ --context-script script ]
    [ --criteria-script script ]
    [ --version-script script ]
    [ --resolve-script script ]
    [ --select-script script ]
    [ --simplify-script script ]
    [ --unreachable-script module ]
    [ --checksum ]
    [ --fail-under-branches percentage ]
    [ --fail-under-lines percentage ]
    [ --new-file-as-baseline ]
    [ --elide-path-mismatch ]
    [ --synthesize-missing ]
    [ --date-bins day[,day,...] ]
    [ --date-labels string[,string,...] ]
    [ --show-owners [ all ] ]
    [ --show-noncode ]
    [ --show-zero-columns ]
    [ --show-navigation ]
    [ --show-proportions ]
    [ --simplified-colors ]
    [ --hierarchical ] [ --flat ]
    [ --filter filters ]
    [ --include glob_pattern ]
    [ --exclude glob_pattern ]
    [ --erase-functions regexp_pattern ]
    [ --substitute regexp_pattern ]
    [ --omit-lines regexp_pattern ]
    [ --parallel | -j [ integer ] ]
    [ --memory integer_num_Mb ]
    [ --tempdir dirname ]
    [ --preserve ]
    [ --save ]
    [ --sort-input ]
    [ --serialize serialize_output_file ]
    tracefile_pattern(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>genhtml</b> creates an HTML view of coverage data found in tracefiles <b>geninfo</b> and <b>lcov</b> tools which are found from glob-match pattern(s) <i>tracefile_pattern</i>. See <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for a description of the tracefile format.</p>
<p>Features include:</p> <ul> <li>Differential coverage comparison against baseline coverage data</li> <li>Annotation of reports with date and owner information (&quot;binning&quot;)</li>
</ul><p>The basic concepts of differential coverage and date/owner binning are described in the paper found at <i>https://arxiv.org/abs/2008.07947</i></p> <h3>Differential coverage</h3>
<p>Differential coverage compares two versions of source code - the baseline and the current versions - and the coverage results for each to segment the code into categories.</p>
<p>To create a differential coverage report, <b>genhtml</b> requires</p> <dl> 
<dt>1.</dt> 
<dd>one or more <i>baseline-files</i> specified via <b>--baseline-file</b>, and</dd> 
<dt>2.</dt> 
<dd>a patch file in unified format specified using <b>--diff-file</b>.</dd>
</dl><p>Both <i>tracefile_pattern</i> and <i>baseline-file</i> are treated as glob patterns which match one or more files.</p>
<p>The difference in coverage between the set of <i>tracefiles</i> and <i>baseline-files</i> is classified line-by-line into categories based on changes in 2 aspects:</p> <dl> 
<dt>1.</dt> 
<dd><b>Test coverage results</b>: a line of code can be tested (1), untested (0), or unused (#). An unused line is a source code line that has no associated coverage data, for example due to a disabled #ifdef statement.</dd> 
<dt>2.</dt> 
<dd><b>Source code changes</b>: a line can be unchanged, added (+ =&gt;), or removed (=&gt; -). Note that the diff-file format used by <b>genhtml</b> reports changes in lines as removal of old line and addition of new line.</dd>
</dl><p>Below are the resulting 12 categories, sorted by priority (assuming that untested code is more interesting than tested code, and new code is more interesting than old code):</p> <dl> 
<dt><b>UNC</b></dt> 
<dd>Uncovered New Code (+ =&gt; 0): newly added code is not tested.</dd> 
<dt><b>LBC</b></dt> 
<dd>Lost Baseline Coverage (1 =&gt; 0): unchanged code is no longer tested.</dd> 
<dt><b>UIC</b></dt> 
<dd>Uncovered Included Code (# =&gt; 0): previously unused code is untested.</dd> 
<dt><b>UBC</b></dt> 
<dd>Uncovered Baseline Code (0 =&gt; 0): unchanged code was untested before, is untested now.</dd> 
<dt><b>GBC</b></dt> 
<dd>Gained Baseline Coverage (0 =&gt; 1): unchanged code is tested now.</dd> 
<dt><b>GIC</b></dt> 
<dd>Gained Included Coverage (# =&gt; 1): previously unused code is tested now.</dd> 
<dt><b>GNC</b></dt> 
<dd>Gained New Coverage (+ =&gt; 1): newly added code is tested.</dd> 
<dt><b>CBC</b></dt> 
<dd>Covered Baseline Code (1 =&gt; 1): unchanged code was tested before and is still tested.</dd> 
<dt><b>EUB</b></dt> 
<dd>Excluded Uncovered Baseline (0 =&gt; #): previously untested code is unused now.</dd> 
<dt><b>ECB</b></dt> 
<dd>Excluded Covered Baseline (1 =&gt; #): previously tested code is unused now.</dd> 
<dt><b>DUB</b></dt> 
<dd>Deleted Uncovered Baseline (0 =&gt; -): previously untested code has been deleted. <p>Note: Because these lines are not represented in the current source version, they are only represented in the classification summary table.</p> </dd> 
<dt><b>DCB</b></dt> 
<dd>Deleted Covered Baseline (1 =&gt; -): previously tested code has been deleted. <p>Note: Because these lines are not represented in the current source version, they are only represented in the classification summary table.</p> </dd>
</dl><p>The differential coverage report colorizes categorized regions in the source code view using unique colors for each. You can use the <b>--simplified-colors</b> option to instead use one color for 'covered' code and another for 'uncovered'.</p> <h3>Date and owner binning</h3>
<p><b>Date binning</b> annotates coverage reports with age-of-last-change information to distinguish recently added or modified code which has not been tested from older, presumed stable code which is also not tested. <b>Owner binning</b> adds annotation identifying the author of changes.</p>
<p>Both age and ownership reporting can be used to enhance team efforts to maintain good coverage discipline by spotlighting coverage shortfalls in recently modified code, even in the absence of baseline coverage data.</p>
<p>To enable date and owner binning, the <b>--annotate-script</b> option must be used to specify a script that provides source code line age and ownership information.</p>
<p>For each source line, age is the interval since the most recent modification date and the owner is the user identity responsible for the most recent change to that line.</p>
<p>Line coverage overall totals and counts for each of the 12 classification categories are collected for each of the specified age ranges (see the <b>--date-bins</b> option, below).</p> <h3>Script conventions</h3>
<p>Some <b>genhtml</b> options expect the name of an external script or tool as argument. These scripts are then run as part of the associated function. This includes the following options:</p> 
<pre>--annotate-script
--context-script
--criteria-script
--history-script
--resolve-script
--select-script
--simplify-script
--unreachable-script
--version-script
</pre>
<p>While each script performs a separate function there are some common aspects in the way these options are handled:</p> <dl> 
<dt>1.</dt> 
<dd>If the callback script name ends in <b>.pm</b> then the script is assumed to be a Perl module. <p>A perl module may offer performance advantages over an external script, as it is compiled once and loaded into the interpreter and because it can load and maintain internal state.</p> <p>The module is expected to export a method 'new', which is called with the script name and the script parameters (if any) as arguments. It is expected to return an object which implements several standard methods:</p> <p><b>$callback_obj =</b> <i>packagename</i> <b>-&gt;new(perl_module_file, args);</b></p> </dd>
</dl> <dl> 
<dt><b>version-script</b></dt> 
<dd><b>$version = $callback_obj-&gt;extract_version($source_file_ename);</b> <p><b>$match = $version-&gt;check_version($old_version, $new_version, $source_file_name);</b></p> <p><i>$match</i> is expected to be 1 (true) if the version keys refer to the came file and 0 (false) otherwise.</p> </dd> 
<dt><b><i>$version</i></b></dt> 
<dd>is a string representing a unique identifier of the particular version of the file</dd>
</dl>
<p>See example implementations <b>*$|TOOL_NAME|_HOME/share/lcov/support-scripts/gitversion.pm</b> and <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/getp4version.pm</b>.</p> <dl> 
<dt><b>annotate-script</b></dt> 
<dd><b>($status, $array) = $callback_obj-&gt;annotate($source_file_name);</b> <p>where</p> </dd>
</dl> <dl> 
<dt><b><i>$status</i></b></dt> 
<dd>is 0 if the command succeeded and nonzero otherwise. <i>$status</i> is interpreted in same way as the return code from 'system(..)'</dd> 
<dt><b><i>$array</i></b></dt> 
<dd>is a list of line data of the form: <p><b>[$text, $abbrev, $full_name, $when, $changelist]</b>.</p> </dd>
</dl>
<p>and</p> <dl> 
<dt><b><i>$text</i></b></dt> 
<dd>is the source text from the corresponding line (without newline termination)</dd> 
<dt><b><i>$abbrev</i></b></dt> 
<dd>is the &quot;abbreviated author name&quot; responsible for this line of code. This is the name that will be used in the various HTML tables. For example, for brevity/readability, you may want to strip the domain from developers who are inside your organization. If there is no associated author, then the value should be <i>&quot;NONE&quot;</i>.</dd> 
<dt><b><i>$full_name</i></b></dt> 
<dd>is the &quot;full author name&quot; which is used in annotation tooltips. See the <i>genhtml_annotate_tooltip</i> entry in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>. <i>$fullname</i> may be <i>undef</i> if the full name and abbreviated names are the same.</dd> 
<dt><b><i>$when</i></b></dt> 
<dd>is the timestamp associated with the most recent edit of the corresponding line and may be <i>&quot;NONE&quot;</i> if there is no associated time.</dd> 
<dt><b><i>$changelist</i></b></dt> 
<dd>is the commit identifier associated with the most recent change to this line, or <i>&quot;NONE&quot;</i> if there isn't one.</dd>
</dl>
<p>See example implementations <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/gitblame.pm</b> and <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/p4annotate.pm</b>.</p> <dl> 
<dt><b>context-script</b></dt> 
<dd><b>$hash = $callback_obj-&gt;context();</b> <p>where <i>$hash</i> is a reference to a hash of key/value pairs which are meaningful to you. This data is stored in the <i>profile</i> database. See the 'profile' section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more information.</p> <p>If your callback is not a perl module - for example, is a shellscript - then it should return a string such that the first word on each line is the key and the remainder is the associated data. If a key is repeated, then the corresponding data strings are concatenated, separated by newline.</p> <p>If you want to record only system information, then a shell callback is likely sufficient. If you want to record any tool-specific/internal information, then you will need to implement a perl module so that your callback will be able to access the information.</p> <p>Note that the constructor of your <i>context-script</i> callback (or of any callback) can perform any additional actions which are required - for example, to write additional files, to query or set tool-specific information, <i>etc.</i> For example, the example implementation, below, has an option to append comments to the generated .info file.</p> <p>See the example implementation <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/context.pm</b>.</p> </dd> 
<dt><b>criteria-script</b></dt> 
<dd><b>($status, $array) = $callback_obj-&gt;check_criteria($obj_name, $type, $json);</b> <p>where</p> </dd>
</dl> <dl> 
<dt><b><i>$obj_name</i></b></dt> 
<dd>is the source file or directory name, or &quot;top&quot; of the object whose coverage criteria is being checked.</dd> 
<dt><b><i>$type</i></b></dt> 
<dd>is the object type - either <i>&quot;file&quot;</i>, <i>&quot;directory&quot;</i>, or <i>&quot;top&quot;</i>.</dd> 
<dt><b><i>$json</i></b></dt> 
<dd>is the coverage data associated with this object, in JSON format - see below.</dd> 
<dt><b><i>$status</i></b></dt> 
<dd>is the return status of the operation, interpreted the same way as the <i>annotate</i> callback status, described above.</dd> 
<dt><b><i>$array</i></b></dt> 
<dd>is a reference to a possibly empty list of strings which will be reported by genhtml. The strings are expected to explain why the coverage criteria failed.</dd>
</dl>
<p>See example implementations <b>$|TOOL_NAME|_HOME/share/lcov/support-scripts/criteria.pm</b>.</p>
<dl> 
<dt><b>history-script</b></dt> 
<dd><b>$cpu_seconds = $callback_obj-&gt;history($element_name)</b> <p>where <i>$cpu_seconds</i> is the predicted time taken to process <i>$element_name</i> or <i>undef</i> if there is no prediction/the element is unknown.</p> <p>See the sample implementation <b>scripts/history.pm</b>, which uses the <i>--profile</i> data generated by a previous <b>genhtml</b> execution to predict the time required this time.</p> <p>The prediction may improve load balancing - and thus improve overall runtime performance (<i>i.e.</i>, because we won't be waiting for some &quot;long pole&quot; task to complete while all other threads are idle.</p> </dd> 
<dt><b>resolve-script</b></dt> 
<dd><b>$newpath = $callback_obj-&gt;resolve($source_file_name)</b> <p>where <i>$newpath</i> is the correct path to the indicated source file or <i>undef</i> if the source file is not found by the callback.</p> </dd> 
<dt><b>simplify-script</b></dt> 
<dd><b>$new_func_name = $callback_obj-&gt;simplify($orig_func_name)</b> <p>where <i>$new_func_name</i> is the function name which will appear in the function detail table and <i>$orig_func_name</i> is the (possibly demangled) function name found in the coverage DB.</p> <p>Note that the modified name is only used in the &quot;function detail&quot; table and does not modify information in the coverage DB.</p> </dd> 
<dt><b>unreachable-script</b></dt> 
<dd><b>$data_changed = $callback_obj-&gt;exclude($type, $source, $summary, $testdata);</b> <p>where <i>$data_changed</i> is non-zero if coverage data was changed in the callback, <i>$type</i> is either &quot;branch&quot; or &quot;mcdc&quot;, <i>$source</i> is a &quot;ReadCurrentSource&quot; object, <i>$summary</i> is the coverage summary across all testcases, and <i>$testdata</i> is the per-testcase coverage data.</p> <p>See the sample implementation <b>.../scripts/unreach.pm</b> for a simple example callback which uses source code annotations to indicate branch expressions and/or MC/DC conditions which are excluded. See the comment at the top of the file for script usage directions.</p> <p>More sophisticated unreachability analysis is easy to visualize. For example, one could use reachability data from the compiler or another tool, rather than relying on user annotation.</p> <p>Note that the <i>--unreachable-script</i> callback must be a Perl module. Unlike the other callbacks, generic scripts are not supported.</p> </dd>
</dl>
<dl> 
<dt>2.</dt> 
<dd>The option may be specified as a single <i>split_char</i> separated string which is divided into words (see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>), or as a list of arguments. The resulting command line is passed to a shell interpreter to be executed. The command line includes the script path followed by optional additional parameters separated by spaces. Care must be taken to provide proper quoting if script path or any parameter contains spaces or shell special characters. <p>Note that module callbacks must be called via the 'list' method: they cannot be called as an executable with a space-separated set of arguments.</p> <p>For convenience: your callback module may need to implement its own 'split_char' so that you can pass multiple parameters to your callback without interacting with genhtml's split mechanism.</p> </dd> 
<dt>3.</dt> 
<dd>If an option is specified multiple times, then the parameters are <i>not</i> split, but are simply concatenated to form the command line - see the examples, below. <p>For simplicity and ease of understanding: your command line should pass all arguments individually, or all as a comma-separated list - not a mix of the two.</p> </dd> 
<dt>4.</dt> 
<dd><b>genhtml</b> passes any additional parameters specified via option arguments between the script path and the parameters required by the script's function.</dd>
</dl><p>Example:</p> 
<pre>genhtml --annotate-script /bin/script.sh
        --annotate-script arg0 ...
</pre>
<p>results in the same callback as</p> 
<pre>genhtml --annotate-script &quot;/bin/script.sh arg0&quot; ...
</pre>
<p>or</p> 
<pre>genhtml --annotate-script /bin/script.sh,arg0 ...
</pre>
<p>Note that the first form is preferred.</p>
<p>The resulting <b>genhtml</b> callback executes the command line:</p> 
<pre>/bin/script.sh arg0 *source_file_name*
</pre>
<p>Similarly</p> 
<pre>genhtml --annotate-script */bin/myMoodule.pm*
        --annotate-script arg0 --annotate-script arg1 ...
</pre>
<p>or</p> 
<pre>genhtml --annotate-script */bin/myMoodule.pm,arg0,arg1*
</pre>
<p>result in <b>genhtml</b> executing</p> 
<pre>$annotateCallback = myModule-&gt;new(arg0, arg1);
</pre>
<p>to initialize the class object - <i>arg0</i> and <i>arg1</i> passed as strings - and then to execute</p> 
<pre>($status, $arrayRef) = $annotateCallback(*source_file_name*);
</pre>
<p>to retrieve the annotation information.</p>
<p>In contrast, the command</p> 
<pre>genhtml --annotate-script */bin/myMoodule.pm*
        --annotate-script arg0,arg1 ...
</pre>
<p>would result in <b>genhtml</b> initializing the callback object via</p> 
<pre>$annotateCallback = myModule-&gt;new(&quot;arg0,arg1&quot;);
</pre>
<p>where &quot;arg0,arg1&quot; is passed as single comma-separated string.</p>
<p>Similarly, the command</p> 
<pre>genhtml --annotate-script */bin/myMoodule.pm,arg0*
        --annotate-script arg1 ...
</pre>
<p>would very likely result in an error when genhtml tries to find a script called <b>/bin/mymodule.pm,arg0</b>.</p>
<p>Note that multiple instances of each script may execute simultaneously if the <b>--parallel</b> option was specified. Therefore each script must either be reentrant or should arrange for its own synchronization, if necessary.</p>
<p>In particular, if your callback is implemented via a perl module:</p> <ul> <li>the class object associated with the module will initialized once (in the parent process)</li> <li>The callback will occur in the child process (possibly simultaneously with other child processes).</li>
</ul>
<p>As a result: if your callback needs to pass data back to the parent, you will need to arrange a communication mechanism to do so.</p>
<h2>CALLBACKS AND PARALLEL EXECUTION</h2>
<p>Because callbacks may need to record data - <i>e.g.</i>, for error reporting or action summaries in the presence of parallel execution - <b>genhtml</b> (and <b>lcov</b> and <b>geninfo</b>) can call certain optional callback methods:</p> <dl> 
<dt>•</dt> 
<dd><b>$callback-&gt;start()</b></dd>
</dl>
<p>is called when the child process begins execution. This method can be used to capture initial state - <i>e.g.</i>, to set the count of events in this child to zero. This method is optional.</p> <dl> 
<dt>•</dt> 
<dd><b>my $data = $callback-&gt;save()</b></dd>
</dl>
<p>is called when processing is complete, just before the child process exits. The scalar <i>$data</i> returned by your <i>$callback</i><b>-&gt;save()</b> method <i>$callback</i><b>-&gt;restore()</b> method when the child process is reaped.</p> <dl> 
<dt>•</dt> 
<dd><b>$callback-&gt;restore($data)</b></dd>
</dl>
<p>is called in the parent process when the child is reaped. <i>$data</i> is the data that was returned when your <i>$callback</i><b>-&gt;save()</b> method was called in the child. (Serialization/deserialization has happened under the covers.)</p> <dl> 
<dt>•</dt> 
<dd><b>$callback-&gt;finalize()</b></dd>
</dl>
<p>is called in the parent process when all calculations are complete and the parent setting up to report final results. This method is optional.</p>
<p>Note that, unlike the other callback methods described in this section, <i>finalize()</i> is called in both parallel and serial execution contexts.</p>
<p>Note that your callback must implement <b>$callback-&gt;restore()</b> if it implements <b>$callback-&gt;save()</b>. <b>$callback-&gt;start()</b> and <b>$callback-&gt;finalize()</b> are optional: if they are implemented, then they will be called.</p>
<p>These methods are available only for callbacks implemented a perl modules. If you callback is implemented as an executable script (say) - then you are free to implement parent/child data passing however you prefer.</p> <h3>Additional considerations</h3>
<p>If the <b>--criteria-script</b> option is used, genhtml will use the referenced script to determine whether your coverage criteria have been met - and will return a non-zero status and print a message if the criteria are not met.</p>
<p>The <b>--version-script</b> option is used to verify that the same/compatible source code versions are displayed as were used to capture coverage data, as well as to verify that the same source code was used to capture coverage information which is going to be merged and to verify that the source version used for filtering operations is compatible with the version used to generate the data.</p>
<p>HTML output files are created in the current working directory unless the <b>--output-directory</b> option is used. If <i>tracefile</i> or <i>baseline-file</i> ends with &quot;.gz&quot;, it is assumed to be GZIP-compressed and the gunzip tool will be used to decompress it transparently.</p>
<p>Note that all source code files have to be present and readable at the exact file system location they were compiled, and all path references in the input data &quot;.info&quot; and &quot;diff&quot; files must match exactly (<i>i.e.</i>, exact string match).</p>
<p>Further, the <b>--version-script</b>, <b>--annotate-script</b>, and <b>--criteria-script</b> scripts use the same path strings. However, see the <b>--substitute</b> and <b>--resolve-script</b> options for a mechanism to adjust extracted paths so they match your source and/or revision control layout.</p>
<p>You can use the <i>check_existence_before_callback</i> configuration option to tell the tool to check that the file exists before calling the <b>--version-script</b> or <b>--annotate-script</b> callback. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <h3>Additional options</h3>
<p>Use option <b>--diff-file</b> to supply a unified diff file that represents the changes to the source code files between the version used to compile and capture the baseline trace files, and the version used to compile and capture the current trace files.</p>
<p>Use option <b>--css-file</b> to modify layout and colors of the generated HTML output. Files are marked in different colors depending on the associated coverage rate.</p>
<p>By default, the coverage limits for low, medium and high coverage are set to 0-75%, 75-90% and 90-100% percent respectively. To change these values, use configuration file options.</p> <p><i>genhtml_hi_limit</i> and <i>genhtml_med_limit</i></p><p>or type-specific limits:</p> <p><i>genhtml_line_hi_limit</i> and <i>genhtml_line_med_limit</i> <i>genhtml_branch_hi_limit</i> and <i>genhtml_branch_med_limit</i> <i>genhtml_function_hi_limit</i> and <i>genhtml_function_med_limit</i></p><p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p>
<p>Also note that when displaying percentages, 0% and 100% are only printed when the values are exactly 0% and 100% respectively. Other values which would conventionally be rounded to 0% or 100% are instead printed as nearest non-boundary value. This behavior is in accordance with that of the <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b> tool.</p>
<p>By default, <b>genhtml</b> reports will include both line and function coverage data. Neither branch or MC/DC data is displayed by default; you can use the <b>--branch-coverage</b> and <b>--mcdc-coverage</b> options to enable branch or MC/DC coverage, respectively - or you can permanently enable branch coverage by adding the appropriate settings to your personal, group, or site lcov configuration file. See the <i>branch_coverage</i> and <i>mcdc_coverage</i> sections of <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <h2>OPTIONS</h2>
<p>In general, (almost) all <b>genhtml</b> options can also be specified in your personal, group, project, or site configuration file - see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Print a short help text, then exit.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print version number, then exit.</dd> 
<dt><b><b>-v</b>, <b>--verbose</b></b></dt> 
<dd>Increment informational message verbosity. This is mainly used for script and/or flow debugging - <i>e.g.</i>, to figure out which data files are found, where. Also see the --quiet flag.</dd> 
<dt><b><b>-q</b>, <b>--quiet</b></b></dt> 
<dd>Decrement informational message verbosity. <p>Decreased verbosity will suppress 'progress' messages for example - while error and warning messages will continue to be printed.</p> </dd> 
<dt><b><b>--debug</b></b></dt> 
<dd>Increment 'debug messages' verbosity. This is useful primarily to developers who want to enhance the lcov tool suite.</dd> 
<dt><b><b>--validate</b></b></dt> 
<dd>Check the generated HTML to verify that there are no dead hyperlinks and no unused files in the output directory. The checks can also be enabled by setting environment variable <b>LCOV_VALIDATE = 1</b>. This option is primarily intended for use by developers who modify the HTML report.</dd> 
<dt><b><b>--flat</b>, <b>--hierarchical</b></b></dt> 
<dd>Use the specified HTML report hierarchy layout. <p>The default HTML report is 3 levels:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd><b>top-level</b>: table of all directories,</dd> 
<dt>2.</dt> 
<dd><b>directory</b>: table of source files in a directory, and</dd> 
<dt>3.</dt> 
<dd><b>source file detail</b>: annotated source code.</dd>
</dl>
<p>Option <b>--hierarchical</b> produces a multilevel report which follows the directory structure of the source code (similar to the file tool in Microsoft Windows).</p>
<p>Option <b>--flat</b> produces a two-level HTML report:</p> <dl> 
<dt>1.</dt> 
<dd><b>top-level</b>: table of all project source files, and</dd> 
<dt>2.</dt> 
<dd><b>source file detail</b>: annotated source code.</dd>
</dl>
<p>The 'flat' view can reduce the number of clicks required to navigate around the coverage report - but is unwieldy except for rather small projects consisting of only a few source files. It can be useful in 'code review' mode, even for very large projects (see the <i>--select-script</i> option).</p>
<p>Most large projects follow a rational directory structure - which favors the 'hierarchical' report format. Teams responsible for a particular module can focus on a specific subdirectory or set of subdirectories.</p>
<p>Only one of options <b>--flat</b> or <b>--hierarchical</b> can be specified at the same time.</p>
<p>These options can also be persistently set via the lcovrc configuration file using either:</p>
<p><i>genhtml_hierarchical</i> = 1</p>
<p>or</p>
<p><i>genhtml_flat_view</i> = 1</p>
<p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p>
<dl> 
<dt><b><b>-f</b>, <b>--frames</b></b></dt> 
<dd>Use HTML frames for source code view. <p>If enabled, a frameset is created for each source code file, providing an overview of the source code as a &quot;clickable&quot; image. Note that this option will slow down output creation noticeably because each source code character has to be inspected once. Note also that the GD.pm Perl module has to be installed for this option to work (it may be obtained from &lt;http://www.cpan.org&gt;).</p> <p>This option can also be controlled from the <i>genhtml_frames</i> entry of the <b>lcovrc</b> file.</p> <p>Please note that there is a bug in firefox and in chrome, such that enabling frames will disable hyperlinks from the 'directory' level summary table entry to the first line in the corresponding file in the particular category - <i>e.g.</i>, to the first 'MIS' line (vanilla coverage report - see the .i --show-navigation option, below), to the first 'UNC' branch (differential coverage report), etc. Hyperlinks from the summary table at the top of the 'source detail' page are not affected.</p> </dd> 
<dt><b><b>-s</b>, <b>--show-details</b></b></dt> 
<dd>Generate detailed directory view. <p>When this option is enabled, <b>genhtml</b> generates two versions of each source file file entry in the corresponding summary table:</p> </dd>
</dl> <ul> <li>one containing the standard information plus a link to a &quot;detailed&quot; version, and</li> <li>a second which contains the number of coverpoints in the hit by each testcase.</li>
</ul>
<p>Note that missed coverpoints are not shown in the per-testcase table entry data.</p>
<p>The corresponding summary table is found on the 'directory' page of the default 3-level genthm report, or on the top-level page of the 'flat' report (see <i>genhtml --flat ...</i> ), or on the parent directory page of the 'hierarchical' report (see <i>genhtml --hierarchical ...</i> ).</p>
<p>Note that this option may significantly increase memory consumption.</p>
<dl> 
<dt><b><b>-b</b> <i>baseline-file-pattern</i>, <b>--baseline-file</b> <i>baseline-file-pattern</i></b></dt> 
<dd>Use data in the files found from glob pattern <i>baseline-file-pattern</i> as coverage baseline. <p><b>--baseline-file</b> may be specified multiple times - for example, if you have multiple trace data files for each of several test suites and you do not want to go through the additional step of merging all of them into a single aggregated data file.</p> <p>The coverage data files specified by <i>baseline-file-pattern</i> is read and used as the baseline for classifying the change in coverage represented by the coverage counts in <i>tracefile-patterns</i>. If <i>baseline-file-pattern</i> is a directory, then genhtml will search the directory for all files ending in '.info'. See the <i>info_file_extension</i> section in <b><a href="/docs/linux/man/5-man/">man</a>(5) lcovrc</b> for how to change this pattern.</p> <p>In general, you should specify a diff file in unified diff format via <b>--diff-file</b> when you specify a <i>--baseline-file-pattern</i>. Without a diff file, genhtml will assume that there are no source differences between 'baseline' and 'current'. For example: this might be used to find incremental changes caused by the addition of more testcases, or to compare coverage results between gcc versions, or between gcc and llvm.</p> </dd> 
<dt><b><b>--baseline-title</b> <i>title</i></b></dt> 
<dd>Use <i>title</i> as the descriptive label text for the source of coverage baseline data.</dd> 
<dt><b><b>--baseline-date</b> <i>date</i></b></dt> 
<dd>Use <i>date</i> as the collection date in text format for the coverage baseline data. If this argument is not specified, the default is to use the creation time of the first file matched by <i>baseline-file-pattern</i> as the baseline date. If there are multiple baseline files, then the creation date of the first file is used.</dd> 
<dt><b><b>--current-date</b> <i>date</i></b></dt> 
<dd>Use <i>date</i> as the collection date in text format for the coverage baseline data. If this argument is not specified, the default is to use the creation time of the current <i>tracefile</i>.</dd> 
<dt><b><b>--diff-file</b> <i>diff-file</i></b></dt> 
<dd>Use the <i>diff-file</i> as the definition for source file changes between the sample points for <i>baseline-file-pattern</i> and <i>tracefile(s)</i>. <p>Note:</p> </dd>
</dl> <ul> <li>if filters are applied during the creation of a differential coverage report, (see the ,I --filter section, below), then those filters will be applied to the <i>baseline coverage data</i> (see the <i>--baseline-file</i> section, above) as well as to the <i>current coverage data</i>. It is important that the <i>diff-file</i> accurately reflect all source code changes so that the baseline coverage data can be correctly filtered.</li> <li>Best practice is to use a <i>--version-script</i> callback to verify that source versions match before source-based filtering is applied.</li>
</ul>
<p>It is almost always a better idea to filter at capture or aggregate time - not at report generation.</p>
<p>A suitable <i>&quot;universal diff&quot;</i> input file for the <i>--diff-file</i> option can be generated using either the &quot;p4udiff&quot; or &quot;gitdiff&quot; sample scripts that are provided as part of this package, or by using revision control commands directly.</p>
<p>The &quot;p4udiff&quot; or &quot;gitdiff&quot; sample scripts are found in:</p> <p><b>scripts/p4udiff</b></p><p>and</p> <p><b>scripts/gitdiff</b></p><p>These scripts simply post-process the 'p4' or 'git' output to (optionally) remove files that are not of interest and to explicitly note files which have not changed.</p>
<p><b>p4udiff</b> accepts either a changelist ID or the literal string &quot;sandbox&quot;; &quot;sandbox&quot; indicates that there are modified files which have not been checked in. See &quot;<i>gitdiff -- help</i>&quot; and &quot;<i>p4udiff -- help</i>&quot; for more information.</p>
<p>It is useful to note unchanged files denoted by lines of the form:</p> 
<pre>diff [optional header strings]
=== file_path
</pre>
<p>in the p4diff/gitdiff output as this knowledge will help to suppress spurious 'path mismatch' warnings. See the <b>--elide-path-mismatch</b> and <b>--build-directory</b> entries, below.</p>
<p>In general, you will specify <b>--baseline-file</b> when you specify <b>--diff-file</b>. The <i>baseline_files</i> are used to compute coverage differences (<i>e.g.</i> gains and losses) between the baseline and current, where the <i>diff_file</i> is used to compute code changes: source text is identical between 'baseline' and 'current'. If you specify <i>baseline_files</i> but no <i>diff_file</i>, the tool will assume that there are no code changes between baseline and current. If you specify a <i>diff_file</i> but no <i>baseline_files</i>, the tool will assume that there is no baseline coverage data (no baseline code was covered); as result unchanged code (<i>i.e.</i>, which does not appear in the <i>diff_file</i> will be categorized as eiher GIC (covered) or UIC (not covered) while new or changed code will be categorized as either GNC or UNC.</p>
<dl> 
<dt><b><b>--annotate-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to get source code annotation data. <p>Use this option to specify an external tool or command line that <b>genhtml</b> can use to obtain source code annotation data such as age and author of the last change for each source code line.</p> <p>This option also instructs <b>genhtml</b> to add a summary table to the HTML report header that shows counts in the various coverage categories, associated with each date bin. In addition, each source code line will show age and owner information. Annotation data is also used to populate a 'tooltip' which appears when the mouse hovers over the associated source code. See the <i>genhtml_annotate_tooltip</i> entry in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <p>The specified <i>script</i> is expected to obtain age and ownership information for each source code line from the revision management system and to output this information in the format described below.</p> <p>If the annotate script fails and annotation errors are ignored via <b>--ignore-errors</b>, then <b>genhtml</b> will try to load the source file normally. If the file is not present or not readable, and the <b>--synthesize-missing</b> flag is specified, then <b>genhtml</b> will synthesize fake data for the file.</p> <p><b>genhtml</b> will emit an error if you have specified an annotation script but no files are successfully annotated (see below). This can happen, for example, if your P4USER, P4CLIENT, or P4PORT environment variables are not set correctly - <i>e.g.</i>, if the Jenkins user who generates coverage reports is not the same and the user who checked out the code and owns the sandbox.</p> <p>Sample annotation scripts for Perforce (&quot;p4annotate&quot;) and git (&quot;gitblame&quot;) are provided as part of this package in the following locations:</p> </dd>
</dl> <p><b>scripts/p4annotate</b></p><p>and</p> <p><b>scripts/gitblame</b></p><p>Note that these scripts generate annotations from the file version checked in to the repository - not the locally modified file in the build directory. If you need annotations for locally modified files, you can shelve your changes in P4, or check them in to a local branch in git.</p>
<p><b>Creating your own script</b></p>
<p>When creating your own script, please first see <b>Script considerations</b> above for general calling conventions and script requirements.</p>
<p><i>script</i> is called by genhtml with the following command line:</p> <p><b>script</b> <i>[additional_parameters]</i> <i>source_file_name</i></p><p>where</p> <dl> 
<dt><b><b>script</b></b></dt> 
<dd>is the script executable</dd> 
<dt><b><b>additional_parameters</b></b></dt> 
<dd>includes any optional parameters specified (see <b>Script conventions</b> above)</dd> 
<dt><b><b>source_file_name</b></b></dt> 
<dd>is the source code file name</dd>
</dl>
<p>The <i>script</i> executable should output a line to the standard output stream in the following format for each line in file <i>source_file_name</i>:</p> <p><i>commit_id</i> | <i>author_data</i> | <i>date</i> | <i>source_code</i></p><p>where</p> <dl> 
<dt><b><b>commit_id</b></b></dt> 
<dd>is an ID identifying the last change to the line or NONE if this file is not checked in to your revision control system. <p><b>genhtml</b> counts the file as not 'successfully annotated' if <b>commit_id</b> is <i>NONE</i> and as 'successfully annotated' otherwise.</p> </dd> 
<dt><b><b>author_data</b></b></dt> 
<dd>identifies the author of the last change. <p>For backward compatibility with existing annotate-script implementations, two <i>author_data</i> formats are supported:</p> </dd>
</dl> <ul> <li><i>string</i>: the string used as both the 'abbreviated name' (used as 'owner' name in HTML output and callbacks) and as 'full name' (used in tooltip callbacks)</li> <li><i>abbrev_string;full_name</i>: the <i>author_data</i> string contains both an 'abbreviated name' and a 'full name' - separated by a semicolon character (';'). <p>This is useful when generating coverage reports for opensource software components where there are many 'External' contributors who you do not want to distinguish in 'owner' summary tables but you still want to know who the actual author was. (See the <b>gitblame</b> callback script for an example.)</p> </li>
</ul>
<dl> 
<dt><b><b>date</b></b></dt> 
<dd>is the data of last change in W3CDTF format (&lt;YYYY&gt;-&lt;MM&gt;-&lt;DD&gt;T&lt;hh&gt;:&lt;mm&gt;:&lt;ss&gt;&lt;TZD&gt;)</dd> 
<dt><b><b>source_code</b></b></dt> 
<dd>is the line's source code</dd>
</dl>
<p>The script should return 0 (zero) if processing was successful and non-zero if it encountered an error.</p>
<dl> 
<dt><b><b>--criteria-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to test for coverage acceptance criteria. <p>Use this option to specify an external tool or command line that <b>genhtml</b> can use to determine if coverage results meet custom acceptance criteria. Criteria checking results are shown in the standard output log of <b>genhtml</b>. If at least one check fails, <b>genhtml</b> will exit with a non-zero exit code after completing its processing.</p> <p>A sample coverage criteria script is provided as part of this package in the following location:</p> </dd>
</dl> <p><b>scripts/criteria</b></p><p>The sample script checks that top-level line coverage meets the criteria &quot;UNC + LBC + UIC == 0&quot; (added code and newly activated code must be tested, and existing tested code must not become untested).</p>
<p>As another example, it is possible to create scripts that mimic the <b>lcov --fail-under-lines</b> feature by checking that the ratio of exercised lines to total lines (&quot;(GNC + GIC + CBC) / (GNC + GIC + CBC + UNC + UIC + UBC)&quot;) is greater than the threshold - either only at the top level, in every directory, or wherever desired. Similarly, criteria may include branch and function coverage metrics.</p>
<p>By default the criteria script is called for all source code hierarchy levels, <i>i.e.</i>: top-level, directory, and file-level. The <i>criteria_callback_levels</i> configuration file option can be used to limit the hierarchy levels to any combination of 'top', 'directory', or 'file' levels.</p>
<p>Example:</p> 
<pre>genhtml --rc criteria_callback_levels=directory,top ...
</pre>
<p>You can increase the amount of data passed to the criteria script using configuration file option <i>criteria_callback_data</i>. By default, only total counts are included. Specifying &quot;date&quot; adds per date-bin counts, &quot;owner&quot; adds per owner-bin counts.</p>
<p>Example:</p> 
<pre>genhtml --rc criteria_callback_data=date,owner ...
</pre>
<p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details.</p>
<p><b>Creating your own script</b></p>
<p>When creating your own script, please first see <b>Script considerations</b> above for general calling conventions and script requirements.</p>
<p><i>script</i> is run with the following command line for each source code file, leaf-directory, and top-level coverage results:</p> 
<pre>script [additional_parameters] &quot;name &quot; &quot; type&quot; &quot;coverage_data&quot;
</pre>
<p>where</p> <dl> 
<dt><b><b>script</b></b></dt> 
<dd>is the script executable</dd> 
<dt><b><b>additional_parameters</b></b></dt> 
<dd>includes any optional parameters specified (see <b>Script conventions</b> above)</dd> 
<dt><b><b>name</b></b></dt> 
<dd>is the name of the object for which coverage criteria should be checked, that is either the source code file name, directory name, or &quot;top&quot; if the script is called for top-level data</dd> 
<dt><b><b>type</b></b></dt> 
<dd>is the type of source code object for which coverage criteria should be checked, that is one of &quot;file&quot;, &quot;directory&quot;, or &quot;top&quot;</dd> 
<dt><b><b>coverage_data</b></b></dt> 
<dd>is either a coverage data hash or a JSON representation of coverage data hash of the corresponding source code object. If the callback is a Perl module, then the it is passes a hash object - other wise, it is passed a JSON representation of that data.</dd>
</dl>
<p>The JSON data format is defined as follows:</p> 
<pre>{
  &quot;&lt;type&gt;&quot;: {
    &quot;found&quot;: &lt;count&gt;,
    &quot;hit&quot;: &lt;count&gt;,
    &quot;&lt;category&gt;&quot;: &lt;count&gt;,
    ...
  },
  &quot;&lt;bin_type&gt;&quot;: {
    &quot;&lt;bin_id&gt;&quot; : {
      &quot;found&quot;: &lt;count&gt;,
      &quot;hit&quot;: &lt;count&gt;,
      &quot;&lt;category&gt;&quot;: &lt;count&gt;,
      ...
    },
    ...
  },
  ...
}
</pre>
<p>where</p> <dl> 
<dt><b><b>type</b></b></dt> 
<dd>specifies the type of coverage as one of &quot;line&quot;, &quot;function&quot;, or &quot;branch&quot;</dd> 
<dt><b><b>bin_type</b></b></dt> 
<dd>specifies the type of per-bin coverage as one of &quot;line_age&quot;, &quot;function_age&quot;, or &quot;branch_age&quot; for date-bin data, and &quot;line_owners&quot; or &quot;branch_owners&quot; for owner-bin data</dd> 
<dt><b><b>bin_id</b></b></dt> 
<dd>specifies the date-bin index for date-bin data, and owner ID for owner-bin data.</dd> 
<dt><b><b>found</b></b></dt> 
<dd>defines the number of found lines, functions, or branches</dd> 
<dt><b><b>hit</b></b></dt> 
<dd>defines the number of hit lines, functions, or branches</dd> 
<dt><b><b>category</b></b></dt> 
<dd>defines the number of lines, functions, or branches that fall in the specified category (see <b>Differential coverage</b> above)</dd>
</dl>
<p>Note that data is only reported for non-empty coverage types and bins.</p>
<p>The script should return 0 (zero) if the criteria are met and non-zero otherwise.</p>
<p>If desired, it may print a single line output string which will be appended to the error log if the return status is non-zero. Additionally, non-empty lines are appended to the genhtml standard output log.</p>
<dl> 
<dt><b><b>--version-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to get source code file version data. <p>Use this option to specify an external tool or command line that <b>genhtml</b> can use to obtain a source code file's version ID when generating HTML or applying source filters (see <b>--filter</b> option).</p> <p>A version ID can be a file hash or commit ID from revision control. It is used to check the version of the source file which is loaded against the version which was used to generate coverage data (<i>i.e.</i>, the file version seen by lcov/geninfo). It is important that source code versions match - otherwise inconsistent or confusing results may be produced.</p> <p>Version mismatches typically happen when the tasks of capture, aggregation, and report generation are split between multiple jobs - <i>e.g.</i>, when the same source code is used in multiple projects, a unified/global coverage report is required, and the projects accidentally use different revisions.</p> <p>If your .info (coverage data) file does not contain version information - for example, because it was generated by a tool which did not support versioning - then you can use the <i>compute_file_version</i> = 1 config file option to generate the data afterward. A convenient way to do this might be to use <b>lcov</b> <i>--add-tracefile</i> to read the original file, insert version information, and write out the result. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details.</p> <p>Sample scripts for Perforce (&quot;getp4version&quot;), git (&quot;gitversion&quot;) and using an md5 hash (&quot;get_signature&quot;) are provided as part of this package in the following locations:</p> </dd>
</dl> <p><b>scripts/getp4version</b></p><p><b>scripts/gitversion</b></p>
<p>and</p> <p><b>scripts/get_signature</b></p><p>Note that you must use the same script/same mechanism to determine the file version when you extract, merge, and display coverage data - otherwise, you may see spurious mismatch reports.</p>
<p><b>Creating your own script</b></p>
<p>When creating your own script, please first see <b>Script considerations</b> above for general calling conventions and script requirements.</p>
<p><i>&quot;script &quot;</i> is used both to generate and to compare the version ID to enable retaining history between calls or to do more complex processing to determine equivalence. It will be called by <b>genhtml</b> with either of the following command lines:</p> <dl> 
<dt>1.</dt> 
<dd>Determine source file version ID <p><b>script</b> <i>source_file_name</i></p> <p>It should write the version ID of <i>source_file_name</i> to stdout and return a 0 exit status. If the file is not versioned, it should write an empty string and return a 0 exit status.</p> </dd> 
<dt>2.</dt> 
<dd>Compare source file version IDs <p><b>script --compare</b> <i>source_file_name</i> <i>source_file_id</i> <i>info_file_id</i></p> <p>where</p> </dd>
</dl> <dl> 
<dt><b>&quot;source_file_name&quot;</b></dt> 
<dd>is the source code file name</dd> 
<dt><b>&quot;source_file_id &quot;</b></dt> 
<dd>is the version ID returned by calling &quot;script source_file_name&quot;</dd> 
<dt><b>&quot;info_file_id &quot;</b></dt> 
<dd>is the version ID found in the corresponding .info file</dd>
</dl>
<p>It should return non-zero if the IDs do not match.</p>
<dl> 
<dt><b><b>--resolve-script</b> <i>script</i></b></dt> 
<dd>Use <i>script</i> to find the file path for some source file which which appears in an input data file if the file is not found after applying <i>--substitute</i> patterns and searching the <i>--source-directory</i> list. This option is equivalent to the <i>resolve_script</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</dd> 
<dt><b><b>--select-script</b> <i>callback</i></b></dt> 
<dd>Use <i>callback</i> to decide whether a particular source line is interesting and should be included in the output data/generated report or not. <p>This option is equivalent to the <i>select_script</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>--simplify-script</b> <i>callback</i></b></dt> 
<dd>Use <i>callback</i> to shorten/simplify long demangled C++ function and template names to make the function detail table more compact and readable - for example, to remove nested namespace names. <p>Note that the simplifications affect only the display and not the actual names stored in the coverage DB. In particular, the DB name (not the simplified name) is the one used to match <i>--erase-function</i> patterns.</p> <p>This option is equivalent to the <i>simplify_script</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details</p> </dd> 
<dt><b><b>--unreachable-script</b> <i>module</i></b></dt> 
<dd>Use <i>module</i> to decide whether particular branch expressions and/or MC/DC conditions should be removed from the coverage report. This option is equivalent to the <i>unreachable_script</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details. <p>Note that <i>&quot;module&quot;</i> is required to be a Perl module.</p> <p>See the <i>--unreachable-script</i> discussion in the <i>&quot;Script conventions&quot;</i> section, above, and the <i>&quot;Exclusion markers&quot;</i> section in <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>.</p> </dd> 
<dt><b><b>--checksum</b></b></dt> 
<dd>Specify whether to compare stored tracefile checksum to checksum computed from the source code. <p>Checksum verification is <b>disabled</b> by default.</p> <p>When checksum verification is enabled, a checksum will be computed for each source code line and compared to the checksum found in the 'current' tracefile. This will help to prevent attempts to display source code which is not identical to the code used to generate the coverage data.</p> <p>Note that this option is somewhat subsumed by the <b>--version-script</b> option - which does something similar, but at the 'whole file' level.</p> </dd> 
<dt><b><b>--fail-under-branches</b> <i>percentage</i></b></dt> 
<dd>Use this option to tell genhtml to exit with a status of 1 if the total branch coverage is less than <i>percentage</i>. See <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b> for more details.</dd> 
<dt><b><b>--fail-under-lines</b> <i>percentage</i></b></dt> 
<dd>Use this option to tell genhtml to exit with a status of 1 if the total line coverage is less than <i>percentage</i>. See <b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b> for more details.</dd> 
<dt><b><b>--new-file-as-baseline</b></b></dt> 
<dd>By default, when code is identified on source lines in the 'current' data which were not identified as code in the 'baseline' data, but the source text has not changed, their coverpoints are categorized as &quot;included code&quot;: <i>GIC</i> or <i>UIC</i>. <p>However, if the configuration of the coverage job has been recently changed to instrument additional files, then all un-exercised coverpoints in those files will fall into the <i>GIC</i> category - which may cause certain coverage criteria checks to fail.</p> <p>When this option is specified, genhtml pretends that the baseline data for the file is the same as the current data - so coverpoints are categorized as <i>CBC</i> or <i>UBC</i> which do not trigger the coverage criteria check.</p> <p>Please note that coverpoints in the file are re-categorized only if:</p> </dd>
</dl> <ul> <li>There is no 'baseline' data for any coverpoint in this file, AND</li> <li>The file pre-dates the baseline: the oldest line in the file is older than the 'baseline' data file (or the value specified by the <b>--baseline-date</b> option).</li>
</ul>
<dl> 
<dt><b><b>--elide-path-mismatch</b></b></dt> 
<dd>Differential categorization uses file pathnames to match coverage entries from the &quot;.info&quot; file with file difference entries in the unified-diff-file. If the entries are not identical, then categorization may be incorrect or strange. <p>When paths do not match, genhtml will produce &quot;path&quot; error messages to tell you about the mismatches.</p> <p>If mismatches occur, the best solution is to fix the incorrect entries in the .info and/or unified-diff-file files. However, fixing these entries is not possible, then you can use this option to attempt to automatically work around them.</p> <p>When this option is specified, genhtml will pretend that the unified-diff-file entry matches the .info file entries if:</p> </dd>
</dl> <ul> <li>the same path is found in both the 'baseline' and 'current' .info files, and</li> <li>the basename of the path in the .info file and the path in the unified-diff-file are the same, and</li> <li>there is only one unmatched unified-diff-file entry with that basename.</li>
</ul>
<p>See the <b>--diff-file</b> and <b>--build-directory</b> entries for a discussion of how to avoid spurious warnings and/or incorrect matches.</p>
<dl> 
<dt><b><b>--synthesize-missing</b></b></dt> 
<dd>Generate (fake) file content if source file does not exist. This option can be used to work around otherwise fatal annotation errors. <p>When generating annotated file content, <b>genhtml</b> assumes that the source was written 'now' (so age is zero), the author is <i>no.body</i> and the commit ID is <i>synthesized</i>. These names and ages will appear in your HTML reports.</p> <p>This option is equivalent config file <i>genhtml_synthesize_missing</i> parameter; see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>--date-bins</b> <i>day[,day,...]</i></b></dt> 
<dd>The <b>--date-bins</b> option is used to specify age boundaries (cutpoints) for date-binning classification. Each <i>age</i> element is expected to be an integer number of days prior to today (or prior to your SOURCE_DATE_EPOCH environment variable, if set). If <i>--date-bins</i> is not specified, the default is to use 4 age ranges: less than 7 days, 7 to 30 days, 30 to 180 days, and more than 180 days. This option is equivalent to the <i>genhtml_date_bins</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>. <p>This argument has no effect if there is no <i>source-annotation-script</i>.</p> </dd> 
<dt><b><b>--date-labels</b> <i>string[,string,...]</i></b></dt> 
<dd>The <b>--date-labels</b> option is used to specify labels used for the 'date-bin' table entries in the HTML report. The number of labels should be one greater than the number of cutpoints. If not specified, the default is to use label strings which specify the <i>[from ..to)</i> range of ages held by the corresponding bin. <p>One possible use of this option is to use release names in the tables - <i>i.e.</i>, to indicate the release in which each particular line first appeared.</p> <p>This option is equivalent to the <i>genhtml_date_labels</i> config file option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p> <p>This argument has no effect if there is no <i>source-annotation-script</i>.</p> </dd> 
<dt><b><b>--show-owners</b> [ <i>all</i> ]</b></dt> 
<dd>If the <b>--show-owners</b> option is used, each coverage report header report contain a summary table, showing counts in the various coverage categories for everyone who appears in the revision control annotation as the most recent editor of the corresponding line. If the optional argument 'all' is not specified, the table will show only users who are responsible for un-exercised code lines. If the optional argument is specified, then users responsible for any code lines will appear. In both cases, users who are responsible for non-code lines (e.g, comments) are not shown. This option does nothing if <b>--annotate-script</b> is not used; it needs revision control information provided by calling the script. <p>Please note: if the <i>all</i> option is not specified, the summary table will contain &quot;Total&quot; rows for all date/owner bins which are not empty - but there will be no secondary &quot;File/Directory&quot; entries for elements which have no &quot;missed&quot; coverpoints.</p> <p>This option is equivalent config file <i>genhtml_show_owner_table</i> parameter; see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> <p>The lcovrc controls <i>owner_table_entries</i> and <i>truncate_owner_table</i> can be used to improve readability by limiting the number of authors who are displayed in the table when the author number is large. For example, if your configuration is:</p> </dd>
</dl> <p><i>owner_table_entries</i> = 5</p><p><i>truncate_owner_table</i> = top,directory</p>
<p>then the owner table displayed at the top- and directory-levels will be truncated while the table shown at the 'file' level will display the full list.</p>
<p>See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p>
<dl> 
<dt><b><b>--show-noncode</b></b></dt> 
<dd>By default, the source code detail view does not show owner or date annotations in the far-left column for non-code lines (<i>e.g.</i>, comments). If the <b>--show-noncode</b> option is used, then the source code view will show annotations for both code and non-code lines. This argument has no effect if there is no <i>source-annotation-script</i>. <p>This option is equivalent config file <i>genhtml_show_noncode_owners</i> parameter; see <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</p> </dd> 
<dt><b><b>--show-zero-columns</b></b></dt> 
<dd>By default, columns whose entries are all zero are removed (not shown) in the summary table at the top of each HTML page. If the <b>--show-zero-columns</b> option is used, then those columns will be shown. <p>When columns are retained, then all the tables have the same width/contain the same number of columns - which may be a benefit in some situations.</p> <p>When columns are removed, then the tables are more compact and easier to read. This is especially true in relatively mature development environments, when there are very few un-exercised coverpoints in the project.</p> </dd> 
<dt><b><b>--show-navigation</b></b></dt> 
<dd>By default, the summary table in the source code detail view does not contain hyperlinks from the number to the first line in the corresponding category ('Hit' or 'Missed') and from the current location to the next location in the current category, in non-differential coverage reports. (This is the lcov 'legacy' view non-differential reports.) <p>If the <b>--show-navigation</b> option is used, then the source code summary table will be generated with navigation links. Hyperlinks are always generated for differential coverage reports.</p> <p>This feature enables developers to find and understand coverage issues more quickly than they might otherwise, if they had to rely on scrolling.</p> <p>See the <i>--frames</i> description above for a description of a browser bug which disables these hyperlinks in certain conditions.</p> <p>Navigation hyperlinks are always enabled in differential coverage report.</p> </dd> 
<dt><b><b>--show-proportions</b></b></dt> 
<dd>In the 'function coverage detail' table, also show the percentage of lines and branches within the function which are exercised. <p>This feature enables developers to focus attention on functions which have the largest effect on overall code coverage.</p> <p>This feature is disabled by default. Note that this option requires that you use a compiler version which is new enough to support function begin/end line reports or that you configure the tool to derive the required data - see the <i>derive_function_end_line</i> discussion in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p> </dd> 
<dt><b><b>--simplified-colors</b></b></dt> 
<dd>By default, each differential category is colorized uniquely in the source code detail view. With this option, only two colors are used: one for covered code and another for uncovered code. Note that ECB and EUB code is neither covered nor uncovered - and so may be difficult to distinguish in the source code view, as they will be presented in normal background color.</dd> 
<dt><b><b>--exclude</b> <i>pattern</i></b></dt> 
<dd>pattern is a glob-match pattern of filenames to exclude from the report. Files which do NOT match will be included. See the lcov man page for details.</dd> 
<dt><b><b>--include</b> <i>pattern</i></b></dt> 
<dd>pattern is a glob-match pattern of filenames to include in processing. Files which do not match will be excluded from the report. See the lcov man page for details.</dd> 
<dt><b><b>--erase-functions</b> <i>regexp</i></b></dt> 
<dd>Exclude coverage data from lines which fall within a function whose name matches the supplied regexp. Note that this is a mangled or demangled name, depending on whether the <b>--demangle-cpp</b> option is used or not. <p>Note that this option requires that you use a compiler version which is new enough to support function begin/end line reports or that you configure the tool to derive the required data - see the <i>derive_function_end_line</i> discussion in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p> </dd> 
<dt><b><b>--substitute</b> <i>regexp_pattern</i></b></dt> 
<dd>Apply Perl regexp <i>regexp_pattern</i> to source file names found during processing. This is useful when some file paths in the baseline or current .info file do not match your source layout and so the source code is not found. See the lcov man page for more details. <p>Note that the substitution patterns are applied to the <i>--diff-file</i> entries as well as the baseline and current .info files.</p> </dd> 
<dt><b><b>--omit-lines</b> <i>regexp_pattern</i></b></dt> 
<dd>Exclude coverage data from lines whose content matches <i>regexp</i>. <p>Use this switch if you want to exclude line and branch coverage data for some particular constructs in your code (<i>e.g.</i>, some complicated macro). See the lcov man page for details.</p> </dd> 
<dt><b><b>--parallel</b> [<i>integer</i>], <b>-j</b> [<i>integer</i>]</b></dt> 
<dd>Specify parallelism to use during processing (maximum number of forked child processes). If the optional integer parallelism parameter is zero or is missing, then use up the number of cores on the machine. Default is to use a single process (no parallelism). <p>Also see the <i>memory, memory_percentage, max_fork_fails</i> and <i>fork_fail_timeout</i> entries in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p> <p>A previously generated execution profile may help to enable better utilization and faster parallel execution. See the <i>--profile</i> and <i>--history-script</i> sections of this man page.</p> </dd> 
<dt><b><b>--memory</b> <i>integer</i></b></dt> 
<dd>Specify the maximum amount of memory to use during parallel processing, in Mb. Effectively, the process will not fork() if this limit would be exceeded. Default is 0 (zero) - which means that there is no limit. <p>This option may be useful if the compute farm environment imposes strict limits on resource utilization such that the job will be killed if it tries to use too many parallel children - but the user does not know a priori what the permissible maximum is. This option enables the tool to use maximum parallelism - up to the limit imposed by the memory restriction.</p> <p>The configuration file <i>memory_percentage</i> option provided another way to set the maximum memory consumption. See man <b>lcovrc (5)</b> for details.</p> </dd> 
<dt><b><b>--filter</b> <i>filters</i></b></dt> 
<dd>Specify a list of coverpoint filters to apply to input data. <p>Note that certain filters apply only to C/C++ source files. <b>genhtml</b> associates the file extension ('.c', '.vhd', <i>etc.</i>) with its source language. See the <i>c_file_extensions</i> and <i>rtl_file_extensions</i> sections of <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a description of the default associations and how they can be changed.</p> <p>Note that filters are applied to both 'branch' and 'MC/DC' coverpoints, where appropriate: if a particular filter would remove some branch, then it will also remove corresponding MC/DC coverpoints - for example, <i>--filter branch</i> will remove MC/DC coverpoints if there is no conditional expression on the corresponding line, and <i>--filter branch_region</i> will remove both branch and MC/DC coverpoints in the marked region.</p> <p>Most filters need the source code; filters are not applied if the source file is not available. Similarly, for each source file, if the version recorded in the coverage data (the '.info' file) does not match the version found on the filesystem, then a <i>version</i> error is reported. If the <i>version</i> error is ignored, then filtering is not applied to the mismatched file. See the <i>--version-script</i> for more information.</p> <p><i>filters</i> can be a comma-separated list of the following keywords:</p> </dd>
</dl> <dl> 
<dt><b>branch:</b></dt> 
<dd>ignore branch counts for C/C++ source code lines which do not appear to contain conditionals. These may be generated automatically by the compiler (<i>e.g.</i>, from C++ exception handling) - and are not interesting to users. This option has no effect unless <b>--branch-coverage</b> is used. <p>See also <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> - which describes several variables which affect branch filtering: <i>filter_lookahead</i> and <i>filter_bitwise_conditional</i>.</p> <p>The most common use for branch filtering is to remove compiler-generated branches related to C++ exception handlers. See the no_exception_branch' option in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a way to remove all identified exception branches.</p> </dd> 
<dt><b>brace:</b></dt> 
<dd>ignore line coverage counts on the closing brace of C/C++ code block, if the line contains only a closing brace and the preceding line has the same count or if the close brace has a zero count and either the preceding line has a non-zero count, or the close brace is not the body of a conditional. <p>These lines seem to appear and disappear in gcov output - and cause differential coverage to report bogus LBC and/or GIC and/or UIC counts. Bogus LBC or UIC counts are a problem because an automated regression which uses pass criteria &quot;LBC + UIC + UNC == 0&quot; will fail.</p> </dd> 
<dt><b>blank:</b></dt> 
<dd>ignore lines which contain only whitespace (or whitespace + comments) whose 'hit' count is zero. These appear to be a 'gcov' artifact related to compiler-generated code - such as exception handlers and destructor calls at the end of scope - and can confuse differential coverage criteria. <p>If lcovrc option <i>filter_blank_aggressive</i> = 1 is enabled, then blank lines will be ignored whether their 'hit' count is zero or not. Aggressive filtering may be useful in LLVM-generated coverage data, which tends to include large numbers of such lines.</p> </dd> 
<dt><b>directive:</b></dt> 
<dd>ignore lines which look like C compiler directives: #ifdef, #include, #define, <i>etc.</i> These lines are sometimes included by <i>llvm-cov</i> when LLVM profile data is translated to LCOV format.</dd> 
<dt><b>exception:</b></dt> 
<dd>Exclude branches related to C++ exception handling from branch coverage. Whether C++ exception branches are identified and removed is dependent on your compiler/toolchain correctly marking them in the generated coverage data. See the <i>no_exception_branch</i> section of <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</dd> 
<dt><b>initializer:</b></dt> 
<dd>Exclude lines which appear to be part of a C++ std::initializer_list.</dd> 
<dt><b>line:</b></dt> 
<dd>alias for &quot;--filter brace,blank&quot;.</dd> 
<dt><b>mcdc:</b></dt> 
<dd>Remove MC/DC coverpoint which contains single expression, if 'branch' coverpoint is present on the same line. Single-element MC/DC coverpoints are identical to the corresponding branch - except in the case of compile-time expression evaluation, for example, in a template function.</dd> 
<dt><b>orphan:</b></dt> 
<dd>Remove branches which appear by themselves - <i>i.e.</i>, the branch has only one destination and so cannot be a conditional. <p>These occur most frequently as a result of exception branch filtering.</p> </dd> 
<dt><b>range:</b></dt> 
<dd>Ignore line and branch coverpoints on lines which are out-of range/whose line number is beyond the end of the source file. These appear to be gcov artifacts caused by a macro instantiation on the last line of the file.</dd> 
<dt><b>region:</b></dt> 
<dd>apply LCOV_EXCL_START/LCOV_EXCL_STOP/LCOV_EXCL_LINE and LCOV_UNREACHABLE_START/LCOV_UNREACHABLE_STOP/LCOV_UNREACHABLE_LINE directives found in source text to the coverpoints found in the current and baseline .info files. This option may be useful in cases that the source code was not found during 'lcov --capture ...' but is accessible now.</dd> 
<dt><b>branch_region:</b></dt> 
<dd>apply LCOV_EXCL_BR_START/LCOV_EXCL_BR_STOP/LCOV_EXCL_BR_LINE directives found in source text to the coverpoints found in the current and baseline .info files. This is similar to the 'region option, above - but applies to branch coverpoints only.</dd> 
<dt><b>function:</b></dt> 
<dd>combine data for every &quot;unique&quot; function which is defined at the same file/line. <i>geninfo/gcov</i> seem to have a bug such that they create multiple entries for the same function. This feature also merges all instances of the same template function/template method.</dd> 
<dt><b>trivial:</b></dt> 
<dd>remove trivial functions and associated coverpoints. 'Trivial' functions are whose body is empty/do not contain any statements. Commonly, these include compiler-generated methods (<i>e.g.</i>, default constructors and assignment operators) as well as static initialization wrappers, etc. <p>Note that the <i>trivial</i> filter requires function end line information - and so requires that you use a compiler version which is new enough to support begin/end line reports (<i>e.g.</i>, gcc/9 or newer) or that you enable lcov/genhtml/geninfo to derive the information:</p> <p>In <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>, see the <i>derive_function_end_line</i> setting as well as the <i>trivial_function_threshold</i> setting. The former is used to turn end line calculation on or off, and the latter to change the lookahead used to determine whether the function body is empty. Also see the <i>lcov_filter_parallel</i> and <i>lcov_filter_chunk_size</i> settings, which may improve CPU performance if the number of files to process is very large.</p> </dd>
</dl>
<dl> 
<dt><b><b>-o</b>, <b>--output-directory</b> <i>output-directory</i></b></dt> 
<dd>Create files in <i>output-directory</i>. <p>Use this option to tell <b>genhtml</b> to write the resulting files to a directory other than the current one. If <i>output-directory</i> does not exist, it will be created.</p> <p>It is advisable to use this option since depending on the project size, a lot of files and subdirectories may be created.</p> </dd> 
<dt><b><b>-t</b>, <b>--title</b> <i>title</i></b></dt> 
<dd>Display <i>title</i> in header table of all pages. <p><i>title</i> is written to the &quot;Test:&quot;-field in the header table at the top of each generated HTML page to identify the context in which a particular output was created. By default, this is the name of the 'current; tracefile.</p> <p>A common use is to specify a test run name, or a version control system identifier (perforce changelist or git SHA, for example) that indicates the code level that was tested.</p> </dd> 
<dt><b><b>--header-title</b> <i>BANNER</i></b></dt> 
<dd>Display <i>BANNER</i> in header of all pages. <p><i>BANNER</i> is written to the header portion of each generated HTML page. By default, this simply identifies this as an LCOV (differential) coverage report.</p> <p>A common use is to specify the name of the project or project branch and the Jenkins build ID.</p> </dd> 
<dt><b><b>--footer</b> <i>FOOTER</i></b></dt> 
<dd>Display <i>FOOTER</i> in footer of all pages. <p><i>FOOTER</i> is written to the footer portion of each generated HTML page. The default simply identifies the LCOV tool version used to generate the report.</p> </dd> 
<dt><b><b>-d</b>, <b>--description-file</b> <i>description-file</i></b></dt> 
<dd>Read test case descriptions from <i>description-file</i>. <p>All test case descriptions found in <i>description-file</i> and referenced in the input data file are read and written to an extra page which is then incorporated into the HTML output.</p> <p>The file format of <i>description-file</i> is:</p> <p>for each test case:</p> </dd>
</dl> <p>TN:&lt;testname&gt; TD:&lt;test description&gt;</p><p>Valid test case names can consist of letters, numbers and the underscore character ('_').</p>
<dl> 
<dt><b><b>-k</b>, <b>--keep-descriptions</b></b></dt> 
<dd>Do not remove unused test descriptions. <p>Keep descriptions found in the description file even if the coverage data indicates that the associated test case did not cover any lines of code.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_keep_descriptions</i>.</p> </dd> 
<dt><b><b>-c</b>, <b>--css-file</b> <i>css-file</i></b></dt> 
<dd>Use external style sheet file <i>css-file</i>. <p>Using this option, an extra .css file may be specified which will replace the default one. This may be helpful if the default colors make your eyes want to jump out of their sockets :)</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_css_file</i>.</p> </dd> 
<dt><b><b>--build-directory</b> <i>dirname</i></b></dt> 
<dd>To support 'linked build directory' structures, add 'dirname' to the list of places to search for soft links to source files - <i>e.g.</i>, to handle the case that the links point to source files which are held in your revision control system, and appear in the <i>--diff-file</i> data. In this use case, paths in the coverage data very likely refer to the structure seen by the compiler during the build - so resolving them back to the corresponding revsion-controlled source structure is likely to be successful. <p>Look in <i>dirname</i> for file paths which appear in <i>tracefile</i> - possibly after substitutions have been applied - which are soft links. Both the original file path and the path to the linked file will resolve to the same <i>--diff-file</i> entry.</p> <p>This option can be specified multiple times, to add more directories to the search path.</p> </dd> 
<dt><b><b>--source-directory</b> <i>dirname</i></b></dt> 
<dd>Add 'dirname' to the list of places to look for source files. <p>For relative source file paths <i>e.g.</i> paths found in <i>tracefile</i>, or in <i>diff-file</i> - possibly after substitutions have been applied - <b>genhtml</b> will first look for the path from 'cwd' (where genhtml was invoked) and then from each alternate directory name in the order specified. The first location matching location is used.</p> <p>This option can be specified multiple times, to add more directories to the source search path.</p> </dd> 
<dt><b><b>-p</b>, <b>--prefix</b> <i>prefix</i></b></dt> 
<dd>Remove <i>prefix</i> from all directory names. <p>Because lists containing long filenames are difficult to read, there is a mechanism implemented that will automatically try to shorten all directory names on the overview page beginning with a common prefix. By default, this is done using an algorithm that tries to find the prefix which, when applied, will minimize the resulting sum of characters of all directory names.</p> <p>Use this option to specify the prefix to be removed by yourself.</p> </dd> 
<dt><b><b>--no-prefix</b></b></dt> 
<dd>Do not remove prefix from directory names. <p>This switch will completely disable the prefix mechanism described in the previous section.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_no_prefix</i>.</p> </dd> 
<dt><b><b>--no-source</b></b></dt> 
<dd>Do not create source code view. <p>Use this switch if you don't want to get a source code view for each file.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_no_source</i>.</p> </dd> 
<dt><b><b>--no-html</b></b></dt> 
<dd>Do not create HTML report. <p>Use this switch if you want some artifact of coverage report generation - <i>e.g.</i>, the coverage criteria check or the serialized coverage DB, <i>etc.</i> - but do not need the coverage report HTML itself.</p> </dd> 
<dt><b><b>--num-spaces</b> <i>spaces</i></b></dt> 
<dd>Change appearance of tabs in source view according to <i>spaces</i>. <p>When set to 0, tabs and their behaviour will be the browser's default.</p> <p>Negative values will set the rendered width in the source view to <i>spaces</i> spaces.</p> <p>Positive values will replace tabs with <i>spaces</i> spaces.</p> <p>Default value is 8.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_num_spaces</i>.</p> </dd> 
<dt><b><b>--highlight</b></b></dt> 
<dd>Highlight lines with converted-only coverage data. <p>Use this option in conjunction with the <b>--diff</b> option of <b>lcov</b> to highlight those lines which were only covered in data sets which were converted from previous source code versions.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_highlight</i>.</p> </dd> 
<dt><b><b>--legend</b></b></dt> 
<dd>Include color legend in HTML output. <p>Use this option to include a legend explaining the meaning of color coding in the resulting HTML output.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_legend</i>.</p> </dd> 
<dt><b><b>--html-prolog</b> <i>prolog-file</i></b></dt> 
<dd>Read customized HTML prolog from <i>prolog-file</i>. <p>Use this option to replace the default HTML prolog (the initial part of the HTML source code leading up to and including the &lt;body&gt; tag) with the contents of <i>prolog-file</i>. Within the prolog text, the following words will be replaced when a page is generated:</p> </dd>
</dl> <dl> 
<dt><b><b>@pagetitle@</b></b></dt> 
<dd>The title of the page.</dd> 
<dt><b><b>@basedir@</b></b></dt> 
<dd>A relative path leading to the base directory (<i>e.g.</i>, for locating css-files).</dd>
</dl>
<p>This option can also be configured permanently using the configuration file option <i>genhtml_html_prolog</i>.</p>
<dl> 
<dt><b><b>--html-epilog</b> <i>epilog-file</i></b></dt> 
<dd>Read customized HTML epilog from <i>epilog-file</i>. <p>Use this option to replace the default HTML epilog (the final part of the HTML source including &lt;/body&gt;) with the contents of <i>epilog-file</i>.</p> <p>Within the epilog text, the following words will be replaced when a page is generated:</p> </dd>
</dl> <dl> 
<dt><b><b>@basedir@</b></b></dt> 
<dd>A relative path leading to the base directory (<i>e.g.</i>, for locating css-files).</dd>
</dl>
<p>This option can also be configured permanently using the configuration file option <i>genhtml_html_epilog</i>.</p>
<dl> 
<dt><b><b>--html-extension</b> <i>extension</i></b></dt> 
<dd>Use customized filename extension for generated HTML pages. <p>This option is useful in situations where different filename extensions are required to render the resulting pages correctly (<i>e.g.</i>, php). Note that a '.' will be inserted between the filename and the extension specified by this option.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_html_extension</i>.</p> </dd> 
<dt><b><b>--html-gzip</b></b></dt> 
<dd>Compress all generated html files with gzip and add a .htaccess file specifying gzip-encoding in the root output directory. <p>Use this option if you want to save space on your webserver. Requires a webserver with .htaccess support and a browser with support for gzip compressed html.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_html_gzip</i>.</p> </dd> 
<dt><b><b>--sort-tables</b>, <b>--no-sort</b></b></dt> 
<dd>Specify whether to include sorted views of file and directory overviews. <p>Use <b>--sort-tables</b> to include sorted views or <b>--no-sort</b> to not include them. Sorted views are <b>enabled</b> by default.</p> <p>When sorted views are enabled, each overview page will contain links to views of that page sorted by coverage rate.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_sort</i>.</p> </dd> 
<dt><b><b>--function-coverage</b>, <b>--no-function-coverage</b></b></dt> 
<dd>Specify whether to display function coverage summaries in HTML output. <p>Use --function-coverage to enable function coverage summaries or --no-function-coverage to disable it. Function coverage summaries are <b>enabled</b> by default.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_function_coverage</i>.</p> <p>When function coverage summaries are enabled, each overview page will contain the number of functions found and hit per file or directory, together with the resulting coverage rate. In addition, each source code view will contain a link to a page which lists all functions found in that file plus the respective call count for those functions. The function coverage page groups the data for every alias of each function, sorted by name or execution count. The representative name of the group of functions is the shorted (<i>i.e.</i>, containing the fewest characters).</p> <p>If using differential coverage and a sufficiently recent compiler version which report both begin and end line of functions (<i>e.g.</i>, gcc/9 and newer), functions are considered 'new' if any of their source lines have changed. With older compiler versions, functions are considered 'new' if the function signature has changed or if the entire function is new.</p> </dd> 
<dt><b><b>--branch-coverage</b>, <b>--no-branch-coverage</b></b></dt> 
<dd>Specify whether to display branch coverage data in HTML output. <p>Use <b>--branch-coverage</b> to enable branch coverage display or <b>--no-branch-coverage</b> to disable it. Branch coverage data display is <b>disabled</b> by default.</p> <p>When branch coverage display is enabled, each overview page will contain the number of branches found and hit per file or directory, together with the resulting coverage rate. In addition, each source code view will contain an extra column which lists all branches of a line with indications of whether the branch was taken or not. Branches are shown in the following format:</p> </dd>
</dl> 
<pre>' + ': Branch was taken at least once
' - ': Branch was not taken
' # ': The basic block containing the branch was never executed
</pre>
<p>Note that it might not always be possible to relate branches to the corresponding source code statements: during compilation, GCC might shuffle branches around or eliminate some of them to generate better code.</p>
<p>This option can also be configured permanently using the configuration file option <i>branch_coverage</i>.</p>
<dl> 
<dt><b><b>--mcdc-coverage</b></b></dt> 
<dd>Specify whether to display Modified Condition / Decision Coverage (MC/DC) data in HTML output. <p>MC/DC data display is <b>disabled</b> by default.</p> <p>MC/DC coverage is supported for GCC versions 14.2 and higher, or LLVM 18.1 and higher.</p> <p>See <i>llvm2lcov --help</i> for details on MC/DC data capture in LLVM.</p> <p>When MC/DC display is enabled, each overview page will contain the number of MC/DC expressions found and hit per file or directory - two senses per expression - together with the resulting coverage rate. In addition, each source code view will contain an extra column which lists all expressions and condition senses of a line with indications of whether the condition was sensitized or not. Conditions are shown in the following format:</p> </dd>
</dl> <dl> 
<dt><b>T:</b></dt> 
<dd>True sense of subexpression was sensitized: if this subexpression's value had been false, then the condition result would have been different.</dd> 
<dt><b>t:</b></dt> 
<dd>True sense of subexpression was <b>not</b> sensitized: the condition result would not change if the subexpression value was different.</dd> 
<dt><b>F:</b></dt> 
<dd>False sense of subexpression was sensitized: if this subexpression's value had been true, then the condition result would have been different.</dd> 
<dt><b>f:</b></dt> 
<dd>False sense of subexpression was <b>not</b> sensitized: the condition result would not change if the subexpression value was different.</dd>
</dl>
<p>Note that branch and MC/DC coverage are identical if the condition is a simple expression - <i>e.g.</i>,</p> 
<pre>if (enable) ...
</pre>
<p>Note that, where appropriate, filters are applied to both 'branch' and 'MC/DC' coverpoints: if a particular filter would remove some branch, then it will also remove corresponding MC/DC coverpoints. See the <i>--filter</i> section, above.</p>
<p>This option can also be configured permanently using the configuration file option <i>mcdc_coverage</i>. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</p>
<p>Note that MC/DC coverpoints are defined differently by GCC and LLVM.</p> <dl> 
<dt><b>GCC:</b></dt> 
<dd>evaluates the sensitivity of the condition to the 'true' and 'false' sense of each constituent (leaf) expression independently. <p>That is: it evaluates the question: does the result of the condition change if <i>this</i> constituent expression changed from true to false (termed the 'true' sense, above) or from false to true (termed the 'false' sense, above).</p> <p>For example, the expression <i>A || B</i> is sensitive to <i>A==true</i> when <i>B==false</i>, but is not sensitive to <i>A==true</i> when <i>B==true</i>.</p> </dd> 
<dt><b>LLVM:</b></dt> 
<dd>records the subexpression as covered if and only if there is a pair of evaluations of the condition such that the condition was sensitized for both 'true' and 'false' values of the subexpression. This is defined as an <i>independence pair</i> in the LLVM documentation. <p>That is: the testcase must sensitize both values in order to be marked covered by LLVM, whereas GCC will independently mark each. Consequently: in LLVM-generated <b>lcov</b> reports, either both 'true' and 'false' sensitizations will be covered, or neither will be.</p> <p>See the examples in testcase <i>.../tests/lcov/mcdc</i>.</p> </dd>
</dl>
<dl> 
<dt><b><b>--demangle-cpp</b> [ <i>param</i> ]</b></dt> 
<dd>Specify whether to demangle C++ function names. <p>Use this option if you want to convert C++ internal function names to human readable format for display on the HTML function overview page.</p> <p>If called with no parameters, genhtml will use <i>c++filt</i> for demangling. This requires that the c++filt tool is installed (see <b><a href="/docs/linux/man/1-c-filt/">c++filt</a>(1)</b>).</p> <p>If <i>param</i> is specified, it is treated as th tool to call to demangle source code. The <b>--demangle-cpp</b> option can be used multiple times to specify the demangling tool and a set of command line options that are passed to the tool - similar to how the gcc <i>-Xlinker</i> parameter works. In that case, you callback will be executed as <i>| demangle_param0 demangle_param1 ...</i> Note that the demangle tool is called as a pipe and is expected to read from stdin and write to stdout.</p> </dd> 
<dt><b><b>--msg-log</b> [ <i>log_file_name</i> ]</b></dt> 
<dd>Specify location to store error and warning messages (in addition to writing to STDERR). If <i>log_file_name</i> is not specified, then default location is used.</dd> 
<dt><b><b>--ignore-errors</b> <i>errors</i></b></dt> 
<dd>Specify a list of errors after which to continue processing. <p>Use this option to specify a list of error classes after which <b>genhtml</b> should continue processing with a warning message instead of aborting. To suppress the warning message, specify the error class twice.</p> <p><i>errors</i> can be a comma-separated list of the following keywords:</p> </dd>
</dl> <dl> 
<dt><b>annotate:</b></dt> 
<dd><b>--annotate-script</b> returned non-zero exit status - likely a file path or related error. HTML source code display will not be correct and ownership/date information may be missing.</dd> 
<dt><b>branch:</b></dt> 
<dd>Branch ID (2nd field in the .info file 'BRDA' entry) does not follow expected integer sequence.</dd> 
<dt><b>callback:</b></dt> 
<dd>Annotate, version, or criteria script error.</dd> 
<dt><b>category:</b></dt> 
<dd>Line number categorizations are incorrect in the .info file, so branch coverage line number turns out to not be an executable source line.</dd> 
<dt><b>child:</b></dt> 
<dd>child process returned non-zero exit code during <i>--parallel</i> execution. This typically indicates that the child encountered an error: see the log file immediately above this message. In contrast: the <i>parallel</i> error indicates an unexpected/unhandled exception in the child process - not a 'typical' lcov error.</dd> 
<dt><b>count:</b></dt> 
<dd>An excessive number of messages of some class has been reported - subsequent messages of that type will be suppressed. The limit can be controlled by the 'max_message_count' variable. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</dd> 
<dt><b>corrupt:</b></dt> 
<dd>Corrupt/unreadable coverage data file found.</dd> 
<dt><b>deprecated:</b></dt> 
<dd>You are using a deprecated option. This option will be removed in an upcoming release - so you should change your scripts now.</dd> 
<dt><b>empty:</b></dt> 
<dd>The patch file specified by the <b>--diff-file</b> argument does not contain any differences. This may be OK if there were no source code changes between 'baseline' and 'current' (<i>e.g.</i>, the only change was to modify a Makefile) - or may indicate an unsupported file format.</dd> 
<dt><b>excessive:</b></dt> 
<dd>your coverage data contains a suspiciously large 'hit' count which is unlikely to be correct - possibly indicating a bug in your toolchain. See the <i>excessive_count_threshold</i> section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details.</dd> 
<dt><b>fork:</b></dt> 
<dd>Unable to create child process during <i>--parallel</i> execution. <p>If the message is ignored (<i>--ignore-errors fork</i>), then genhtml will wait a brief period and then retry the failed execution.</p> <p>If you see continued errors, either turn off or reduce parallelism, set a memory limit, or find a larger server to run the task.</p> </dd> 
<dt><b>format:</b></dt> 
<dd>Unexpected syntax or value found in .info file - for example, negative number or zero line number encountered.</dd> 
<dt><b>inconsistent:</b></dt> 
<dd>This error indicates that your coverage data is internally inconsistent: it makes two or more mutually exclusive claims. For example:</dd>
</dl> <ul> <li>Files have been moved or repository history presented by <b>--diff-file</b> data is not consistent with coverage data; for example, an 'inserted' line has baseline coverage data. These issues are likely to be caused by inconsistent handling in the 'diff' data compared to the 'baseline' and 'current' coverage data (<i>e.g.</i>, using different source versions to collect the data but incorrectly annotating those differences), or by inconsistent treatment in the 'annotate' script. Consider using a <b>--version-script</b> to guard against version mismatches.</li> <li>Two or more <b>gcov</b> data files or <b>lcov</b> &quot;.info&quot; files report different end lines for the same function. This is likely due either to a gcc/gcov bug or to a source version mismatch.</li>
</ul> <p>In this context, if the <i>&quot;inconsistent&quot;</i> error is ignored, then the tool will record the largest number as the function end line.</p><dl> 
<dt>•</dt> 
<dd>Two or more <b>gcov</b> data files or <b>lcov</b> &quot;.info&quot; files report different start lines for the same function. This is likely due either to a gcc/gcov bug or to a source version mismatch.</dd>
</dl> <p>In this context, if the <i>&quot;inconsistent&quot;</i> error is ignored, then the tool will retain only the first function definition that it saw.</p><dl> 
<dt>•</dt> 
<dd>Mismatched function declaration/alias records encountered:</dd>
</dl> <ul> <li>(backward compatible LCOV format) function execution count record ( <i>FNDA</i> ) without matching function declaration record ( <i>FN</i> ).</li> <li>(enhanced LCOV format) function alias record ( <i>FNA</i> ) without matching function declaration record ( <i>FLN</i> ).</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>branch expression (3rd field in the .info file 'BRDA' entry) of merge data does not match</dd>
</dl> <p>If the error is ignored, the offending record is skipped.</p><dl> 
<dt><b>internal:</b></dt> 
<dd>internal tool issue detected. Please report this bug along with a testcase.</dd> 
<dt><b>mismatch:</b></dt> 
<dd>Incorrect or inconsistent information found in coverage data and/or source code - for example, the source code contains overlapping exclusion directives.</dd> 
<dt><b>missing:</b></dt> 
<dd>remove all coverpoints associated with source files which are not found or are not readable. This is equivalent to adding a <i>--exclude</i> &lt;name&gt; pattern for each file which is not found. <p>If a <i>--resolve-script</i> callback is specified, then the file is considered missing if it is not locally visible and the callback returns &quot;&quot; (empty string) or 'undef' - otherwise not missing.</p> </dd> 
<dt><b>negative:</b></dt> 
<dd>negative 'hit' count found. <p>Note that negative counts may be caused by a known GCC bug - see</p> </dd>
</dl> 
<pre>https://gcc.gnu.org/bugzilla/show_bug.cgi?id=68080
</pre>
<p>and try compiling with &quot;-fprofile-update=atomic&quot;. You will need to recompile, re-run your tests, and re-capture coverage data.</p>
<dl> 
<dt><b>package:</b></dt> 
<dd>A required perl package is not installed on your system. In some cases, it is possible to ignore this message and continue - however, certain features will be disabled in that case.</dd> 
<dt><b>parallel:</b></dt> 
<dd>various types of errors related to parallelism - <i>i.e.</i>, a child process died due to an error. The corresponding error message appears in the log file immediately before the <i>parallel</i> error. If you see an error related to parallel execution that seems invalid, it may be a good idea to remove the --parallel flag and try again. If removing the flag leads to a different result, please report the issue (along with a testcase) so that the tool can be fixed.</dd> 
<dt><b>path:</b></dt> 
<dd>File name found in <b>--diff-file</b> file but does not appear in either baseline or current trace data. These may be mapping issues - different pathname in the tracefile vs. the diff file.</dd> 
<dt><b>range:</b></dt> 
<dd>Coverage data refers to a line number which is larger than the number of lines in the source file. This can be caused by a version mismatch or by an issue in the <i>gcov</i> data.</dd> 
<dt><b>source:</b></dt> 
<dd>The source code file for a data set could not be found.</dd> 
<dt><b>unmapped:</b></dt> 
<dd>Coverage data for a particular line cannot be found, possibly because the source code was not found, or because the line number mapping in the .info file is wrong. <p>This can happen if the source file used in HTML generation is not the same as the file used to generate the coverage data - for example, lines have been added or removed.</p> </dd> 
<dt><b>unreachable:</b></dt> 
<dd>a coverpoint (line, branch, function, or MC/DC) within an &quot;unreachable&quot; region is executed (hit); either the code, directive placement, or both are wrong. If the error is ignored, the offending coverpoint is retained (not excluded) or not, depending on the value of the <i>retain_unreachable_coverpoints_if_executed</i> configuration parameter. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> and the <i>&quot;Exclusion markers&quot;</i> section of <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b> for more information.</dd> 
<dt><b>unsupported:</b></dt> 
<dd>The requested feature is not supported for this tool configuration. For example, function begin/end line range exclusions use some GCOV features that are not available in older GCC releases.</dd> 
<dt><b>unused:</b></dt> 
<dd>The include/exclude/erase/substitute/omit pattern did not match any file pathnames.</dd> 
<dt><b>usage:</b></dt> 
<dd>unsupported usage detected - <i>e.g.</i> an unsupported option combination.</dd> 
<dt><b>utility:</b></dt> 
<dd>a tool called during processing returned an error code (<i>e.g.</i>, 'find' encountered an unreadable directory).</dd> 
<dt><b>version:</b></dt> 
<dd>--version-script comparison returned non-zero mismatch indication. It likely that the version of the file which was used in coverage data extraction is different than the source version which was found. File annotations may be incorrect.</dd>
</dl>
<p>Note that certain error messages are caused by issues that you probably cannot fix by yourself - for example, bugs in your tool chain which result in <i>inconsistent</i> coverage DB data (see above). In those cases, after reviewing the messages you may want to exclude the offending code or the entire offending file, or you may simply ignore the messages - either by converting to warning or suppressing entirely. Another alternative is to tell <b>genhtml</b> about the number of messages you expect - so that it can warn you if something changes such that the count differs, such that you know to review the messages again. See the <i>--expect-message-count</i> flag, below.</p>
<p>Also see '<b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>' for a discussion of the 'max_message_count' parameter which can be used to control the number of warnings which are emitted before all subsequent messages are suppressed. This can be used to reduce log file volume.</p>
<dl> 
<dt><b><b>--expect-message-count message_type:expr[,message_type:expr]</b></b></dt> 
<dd>Give <b>genhtml</b> a constraint on the number of messages of one or more types which are expected to be produced during execution. Note that the total includes _all_ messages of the given type - including those which have been suppressed. If the constraint is not true, an error of type <i>count</i> (see above) is generated. <i>message_type</i> is one of the message mnemonics described above, and <i>expr</i> may be either</dd>
</dl> <ul> <li>an integer - interpreted to mean that there should be exactly that number of messages of the corresponding type, or</li> <li>a Perl expression containing the substring <b>%C</b>; %C is replaced with the total number of messages of the corresponding type and then evaluated. The constraint is met if the result is non-zero and is not met otherwise.</li>
</ul>
<p>For example:</p> 
<pre>--expect-message-count inconsistent:5
</pre>
<p>says that we expect exactly 5 messages of type 'inconsistent'.</p> 
<pre>--expect-message-count inconsistent:%C==5
</pre>
<p>also says that we expect exactly 5 messages of this type, but specified using expression syntax.</p> 
<pre>--expect-message-count 'inconsistent : %C &gt; 6 &amp;&amp; %C &lt;= 10'
</pre>
<p>says that we expect the number of messages to be in the range (6:10]. (Note that quoting may be necessary, to protect whitespace from interpretation by your shell, if you want to improve expression readability by adding spaces to your expression.)</p>
<p>Multiple constraints can be specified using a comma-separated list or by using the option multiple times.</p>
<p>This flag is equivalent to the <i>expect_message_count</i> configuration option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details on the expression syntax and how expressions are interpreted. The number of messages of the particular type is substituted into the expression before it is evaluated.</p>
<dl> 
<dt><b><b>--keep-going</b></b></dt> 
<dd>Do not stop if error occurs: attempt to generate a result, however flawed. <p>This command line option corresponds to the <i>stop_on_error</i> lcovrc option. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for more details.</p> </dd> 
<dt><b><b>--config-file</b> <i>config-file</i></b></dt> 
<dd>Specify a configuration file to use. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for details of the file format and options. Also see the <i>config_file</i> entry in the same man page for details on how to include one config file into another. <p>When this option is specified, neither the system-wide configuration file /etc/lcovrc, nor the per-user configuration file ~/.lcovrc is read.</p> <p>This option may be useful when there is a need to run several instances of <b>genhtml</b> with different configuration file options in parallel.</p> <p>Note that this option must be specified in full - abbreviations are not supported.</p> </dd> 
<dt><b><b>--profile</b> [ <i>profile-data-file</i> ]</b></dt> 
<dd>Tell the tool to keep track of performance and other configuration data. If the optional <i>profile-data-file</i> is not specified, then the profile data is written to a file named <i>genhtml.json</i> in the output directory. <p>Profile data is useful if you are trying to optimize the <b>lcov</b> implementation (see <b>$LCOV_ROOT/share/lcov/support-scripts/spreadsheet.py</b>), and can also enable faster 'genhtml --parallel' execution (see the &quot;--history-script&quot; section of this man page).</p> </dd> 
<dt><b><b>--history-script</b> <i>script</i></b></dt> 
<dd>Tell the tool to use performance data from a prior job to predict resource usage by the current job. This may allow better segmentation to enable more balanced workloads between parallel threads - thus improving wall clock execution time. <p>A common source for the <i>previous-profile-data-file</i> is the profile data generated by a prior regression suite execution. See <b>$LCOV_ROOT/share/lcov/example</b> and <b>$LCOV_ROOT/share/lcov/support-scripts/history.pm</b> in the installed release (or <b>.../example</b> in the source repository).</p> </dd> 
<dt><b><b>--rc</b> <i>keyword</i> = <i>value</i></b></dt> 
<dd>Override a configuration directive. <p>Use this option to specify a <i>keyword</i> = <i>value</i> statement which overrides the corresponding configuration statement in the lcovrc configuration file. You can specify this option more than once to override multiple configuration statements. See <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b> for a list of available keywords and their meaning.</p> </dd> 
<dt><b><b>--precision</b> <i>num</i></b></dt> 
<dd>Show coverage rates with <i>num</i> number of digits after the decimal point. <p>Default value is 1.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_precision</i>.</p> </dd> 
<dt><b><b>--merge-aliases</b></b></dt> 
<dd>Functions whose file/line is the same are considered to be aliases; <b>genhtml</b> uses the shortest name in the list of aliases (fewest characters) as the leader. <p>This option counts each alias group as a single object - so the 'function' count will be the number of distinct function groups rather than the total number of aliases of all functions - and displays them as groups in the 'function detail table.</p> <p>Note that this option has an effect only if <b>&quot;--filter function&quot;</b> has been applied to the coverage DB.</p> <p>This parameter an be configured via the configuration file <i>merge_function_aliases</i> option. See <b><a href="/docs/linux/man/5-man/">man</a>(5) lcovrc</b>.</p> </dd> 
<dt><b><b>--suppress-aliases</b></b></dt> 
<dd>Suppress list of aliases in function detail table. <p>Functions whose file/line is the same are considered to be aliases; <b>genhtml</b> uses the shortest name in the list of aliases (fewest characters) as the leader.</p> <p>The number of aliases can be large, for example due to instantiated templates - which can make function coverage results difficult to read. This option removes the list of aliases, making it easier to focus on the overall function coverage number, which is likely more interesting.</p> <p>Note that this option has an effect only if <b>&quot;--filter function&quot;</b> has been applied to the coverage DB.</p> <p>This parameter an be configured via the configuration file <i>merge_function_aliases</i> option. See <b><a href="/docs/linux/man/5-man/">man</a>(5) lcovrc</b>.</p> </dd> 
<dt><b><b>--forget-test-names</b></b></dt> 
<dd>If non-zero, ignore testcase names in .info file - <i>i.e.</i>, treat all coverage data as if it came from the same testcase. This may improve performance and reduce memory consumption if user does not need per-testcase coverage summary in coverage reports. <p>This option can also be configured permanently using the configuration file option <i>forget_testcase_names</i>.</p> </dd> 
<dt><b><b>--missed</b></b></dt> 
<dd>Show counts of missed lines, functions, branches, and MC/DC expressions. <p>Use this option to change overview pages to show the count of lines, functions, branches, or MC/DC expressions that were not hit. These counts are represented by negative numbers.</p> <p>When specified together with --sort-tables, file and directory views will be sorted by missed counts.</p> <p>This option can also be configured permanently using the configuration file option <i>genhtml_missed</i>.</p> </dd> 
<dt><b><b>--dark-mode</b></b></dt> 
<dd>Use a light-display-on-dark-background color scheme rather than the default dark-display-on-light-background. <p>The idea is to reduce eye strain due to viewing dark text on a bright screen - particularly at night.</p> </dd> 
<dt><b><b>--tempdir</b> <i>dirname</i></b></dt> 
<dd>Write temporary and intermediate data to indicated directory. Default is &quot;/tmp&quot;.</dd> 
<dt><b><b>--preserve</b></b></dt> 
<dd>Preserve intermediate data files generated by various steps in the tool - <i>e.g.</i>, for debugging. By default, these files are deleted.</dd> 
<dt><b><b>--save</b></b></dt> 
<dd>Copy <i>unified-diff-file, baseline_trace_files,</i> and <i>tracefile(s)</i> to output-directory. <p>Keeping copies of the input data files may help to debug any issues or to regenerate report files later.</p> </dd> 
<dt><b><b>--sort-input</b></b></dt> 
<dd>Specify whether to sort file names before capture and/or aggregation. Sorting reduces certain types of processing order-dependent output differences. See the <i>sort_input</i> section in <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>.</dd> 
<dt><b><b>--serialize</b> <i>file_name</i></b></dt> 
<dd>Save coverage database to <i>file_name</i>. <p>The file is in Perl &quot;Storable&quot; format.</p> <p>Note that this option may significantly increase <i>genhtml</i> memory requirements, as a great deal of data must be retained.</p> </dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><i>/etc/lcovrc</i></b></dt> 
<dd>The system-wide configuration file.</dd> 
<dt><b><i>~/.lcovrc</i></b></dt> 
<dd>The per-user configuration file.</dd>
</dl><p>Sample <i>--diff-file</i> data creation scripts:</p> <dl> 
<dt><b><b>scripts/p4udiff</b></b></dt> 
<dd>Sample script for use with <b>--diff-file</b> that creates a unified diff file via <b>Perforce</b>.</dd> 
<dt><b><b>scripts/gitdiff</b></b></dt> 
<dd>Sample script for use with <b>--diff-file</b> that creates a unified diff file via <b>git</b>.</dd>
</dl>
<p>Sample <i>--annotate-script</i> callback Perl modules:</p> <dl> 
<dt><b><b>scripts/p4annotate.pm</b></b></dt> 
<dd>Sample script written as Perl module for use with <b>--annotate-script</b> that provides annotation data via <b>Perforce</b>.</dd> 
<dt><b><b>scripts/gitblame.pm</b></b></dt> 
<dd>Sample script written as Perl module for use with <b>--annotate-script</b> that provides annotation data via git.</dd>
</dl>
<p>Sample <i>--criteria-script</i> callback Perl modules:</p> <dl> 
<dt><b><b>scripts/criteria.pm</b></b></dt> 
<dd>Sample script written as Perl module for use with <b>--criteria-script</b> that implements a check for &quot;UNC + LBC + UIC == 0&quot;.</dd> 
<dt><b><b>scripts/threshold.pm</b></b></dt> 
<dd>Sample script written as Perl module to check for minimum acceptable line and/or branch and/or and/or MC/DC function coverage. For example, the <p><i>&quot;genhtml --fail_under_lines 75 ...&quot;</i></p> <p>feature can instead be realized by</p> <p><i>&quot;genhtml --criteria-script scripts/threshold.pm,--line,75 ...&quot;</i></p> </dd>
</dl>
<p>Sample <i>--simplify-script</i> callback Perl module:</p> <dl> 
<dt><b><b>scripts/simplify.pm</b></b></dt> 
<dd>Sample script written as Perl module for use with <b>--simplify-script</b> that implements regular expression substitutions for function name simplification.</dd>
</dl>
<p>Sample <i>--version-script</i> callback Perl modules and scripts:</p> <dl> 
<dt><b><b>scripts/getp4version</b></b></dt> 
<dd>Sample script for use with <b>--version-script</b> that obtains version IDs via <b>Perforce</b>.</dd> 
<dt><b><b>scripts/P4version.pm</b></b></dt> 
<dd>A perl module with similar functionality to <b>getp4version</b> but higher performance.</dd> 
<dt><b><b>scripts/get_signature</b></b></dt> 
<dd>Sample script for use with <b>--version-script</b> that uses md5hash as version IDs.</dd> 
<dt><b><b>scripts/gitversion.pm</b></b></dt> 
<dd>A perl module with for use with <b>--version-script</b> which retrieves version IDs from <b>git</b>.</dd> 
<dt><b><b>scripts/batchGitVersion.pm</b></b></dt> 
<dd>A perl module with similar functionality to <b>gitversion.pm</b> but higher performance.</dd>
</dl>
<h2>AUTHORS</h2>
<p>Peter Oberparleiter &lt;&lt;Peter.Oberparleiter@de.ibm.com&gt;&gt;</p> <dl> 
<dt><b>Henry Cox &lt;&lt;henry.cox@mediatek.com&gt;&gt;</b></dt> 
<dd>Differential coverage and date/owner binning, filtering, error management, parallel execution sections,</dd>
</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/5-lcovrc/">lcovrc</a>(5) &lt;file://../man/lcovrc.5.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b>llvm2lcov(1) &lt;file://../man/llvm2lcov.1.html&gt;</b>, <b>perl2lcov(1) &lt;file://../man/perl2lcov.1.html&gt;</b>, <b>py2lcov(1) &lt;file://../man/py2lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gendesc/">gendesc</a>(1) &lt;file://../man/gendesc.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b></p>
<p><i>https://github.com/linux-test-project/lcov</i></p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
