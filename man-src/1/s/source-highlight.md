---

title: "source-highlight(1)"
name: "source-highlight"
section: "1"
letter: "s"
url: "/docs/linux/man/1-source-highlight/"
description: "Source-highlight – convert source code to syntax highlighted document"
---

<p> Source-highlight &#8211; convert source code to syntax highlighted document</p>
<h2>SYNOPSIS</h2>
<p> <code>source-highlight</code> [<i>OPTIONS</i>]&#8230; <i>&lt; input_file &gt; output_file</i></p>
<h2>DESCRIPTION</h2>
<p> GNU source-highlight 3.1.6 </p>
<p> Highlight the syntax of a source file (e.g. Java) into a specific format (e.g. HTML)</p>
<dl>
<dd> source-highlight [OPTIONS]&#8230; <code>-i</code> input_file <code>-o</code> output_file source-highlight [OPTIONS]&#8230; [FILES]&#8230;</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Print help and exit</dd>
<dt><code>--detailed-help</code></dt>
<dd> Print help, including all details and hidden options, and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print version and exit</dd>
<dt><code>-i</code>, <code>--input</code>=<i>filename</i></dt>
<dd> input file. default std input</dd>
<dt><code>-o</code>, <code>--output</code>=<i>filename</i></dt>
<dd> output file. default std output (when the third invocation form is used). If STDOUT is specified, the output is directed to standard output</dd></dl>
<p> you can simply specify some files at the command line and also use regular expressions (for instance *.java). In this case the name for the output files will be formed using the name of the source file with a .&lt;ext&gt; appended, where &lt;ext&gt; is the extension chosen according to the output format specified (for instance .html).</p>
<dl>
<dt><code>-s</code>, <code>--src-lang</code>=<i>STRING</i></dt>
<dd> source language (use <code>--lang-list</code> to get the complete list). If not specified, the source language will be guessed from the file extension.</dd>
<dt><code>--lang-list</code></dt>
<dd> list all the supported language and associated language definition file</dd>
<dt><code>--outlang-list</code></dt>
<dd> list all the supported output language and associated language definition file</dd>
<dt><code>-f</code>, <code>--out-format</code>=<i>STRING</i></dt>
<dd> output format (use <code>--outlang-list</code> to get the complete list) (default=`html&#8217;)</dd>
<dt><code>-d</code>, <code>--doc</code></dt>
<dd> create an output file that can be used as a stand alone document (e.g., not to be included in another one)</dd>
<dt><code>--no-doc</code></dt>
<dd> cancel the <code>--doc</code> option even if it is implied (e.g., when css is given)</dd>
<dt><code>-c</code>, <code>--css</code>=<i>filename</i></dt>
<dd> the external style sheet filename. Implies <code>--doc</code></dd>
<dt><code>-T</code>, <code>--title</code>=<i>STRING</i></dt>
<dd> give a title to the output document. Implies <code>--doc</code></dd>
<dt><code>-t</code>, <code>--tab</code>=<i>INT</i></dt>
<dd> specify tab length. (default=`8&#8242;)</dd>
<dt><code>-H</code>, <code>--header</code>=<i>filename</i></dt>
<dd> file to insert as header</dd>
<dt><code>-F</code>, <code>--footer</code>=<i>filename</i></dt>
<dd> file to insert as footer</dd>
<dt><code>--style-file</code>=<i>filename</i></dt>
<dd> specify the file containing format options (default=`default.style&#8217;)</dd>
<dt><code>--style-css-file</code>=<i>filename</i> specify the file containing format options (in</dt>
<dd> css syntax)</dd>
<dt><code>--style-defaults</code>=<i>filename</i> specify the file containing defaults for format</dt>
<dd> options (default=`style.defaults&#8217;)</dd>
<dt><code>--outlang-def</code>=<i>filename</i></dt>
<dd> output language definition file</dd>
<dt><code>--outlang-map</code>=<i>filename</i></dt>
<dd> output language map file (default=`outlang.map&#8217;)</dd>
<dt><code>--data-dir</code>=<i>path</i></dt>
<dd> directory where language definition files and language maps are searched for. If not specified these files are searched for in the current directory and in the data dir installation directory</dd>
<dt><code>--output-dir</code>=<i>path</i></dt>
<dd> output directory</dd>
<dt><code>--lang-def</code>=<i>filename</i></dt>
<dd> language definition file</dd>
<dt><code>--lang-map</code>=<i>filename</i></dt>
<dd> language map file (default=`lang.map&#8217;)</dd>
<dt><code>--show-lang-elements</code>=<i>filename</i></dt>
<dd> prints the language elements that are defined</dd>
<dd> in the language definition file</dd>
<dt><code>--infer-lang</code></dt>
<dd> force to infer source script language (overriding given language specification)</dd></dl>
<h3>Lines:</h3>
<dl>
<dt><code>-n</code>, <code>--line-number</code>[=<i>padding</i>]</dt>
<dd> number all output lines, using the specified padding character (default=`0&#8242;)</dd>
<dt><code>--line-number-ref</code>[=<i>prefix</i>]</dt>
<dd> number all output lines and generate an anchor,</dd>
<dd> made of the specified prefix + the line number (default=`line&#8217;)</dd></dl>
<p> Filtering output:</p>
<dl>
<dd> Mode: linerange</dd>
<dd> specifying line ranges</dd>
<dt><code>--line-range</code>=<i>STRING</i></dt>
<dd> generate only the lines in the specified range(s)</dd>
<dt><code>--range-separator</code>=<i>STRING</i></dt>
<dd> the optional separator to be printed among ranges (e.g., &quot;&#8230;&quot;)</dd>
<dt><code>--range-context</code>=<i>INT</i></dt>
<dd> number of (context) lines generated even if not in range</dd>
<dd> Mode: regexrange</dd>
<dd> specifying regular expression delimited ranges</dd>
<dt><code>--regex-range</code>=<i>STRING</i></dt>
<dd> generate only the lines within the specified regular expressions</dd></dl>
<h3>reference generation:</h3>
<dl>
<dt><code>--gen-references</code>=<i>STRING</i></dt>
<dd> generate references (possible values=&quot;inline&quot;, &quot;postline&quot;, &quot;postdoc&quot; default=`inline&#8217;)</dd>
<dt><code>--ctags-file</code>=<i>filename</i></dt>
<dd> specify the file generated by ctags that will be used to generate references (default=`tags&#8217;)</dd>
<dt><code>--ctags</code>=<i>cmd</i></dt>
<dd> how to run the ctags command. If this option is not specified, ctags will be executed with the default value. If it is specified with an empty string, ctags will not be executed at all (default=`ctags <code>--excmd</code>=<i>n</i> <code>--tag-relative</code>=<i>yes</i>&#8216;)</dd></dl>
<h3>testing:</h3>
<dl>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> verbose mode on</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> print no progress information</dd>
<dt><code>--binary-output</code></dt>
<dd> write output files in binary mode</dd>
<dt><code>--statistics</code></dt>
<dd> print some statistics (i.e., elapsed time)</dd>
<dt><code>--gen-version</code></dt>
<dd> put source-highlight version in the generated file (default=on)</dd>
<dt><code>--check-lang</code>=<i>filename</i></dt>
<dd> only check the correctness of a language definition file</dd>
<dt><code>--check-outlang</code>=<i>filename</i></dt>
<dd> only check the correctness of an output language definition file</dd>
<dt><code>--failsafe</code></dt>
<dd> if no language definition is found for the input, it is simply copied to the output</dd>
<dt><code>-g</code>, <code>--debug-langdef</code>[=<i>type</i>]</dt>
<dd> debug a language definition. In dump mode just dumps all the steps; in interactive, at each step, waits for some input (press ENTER to step) (possible values=&quot;interactive&quot;, &quot;dump&quot; default=`dump&#8217;)</dd>
<dt><code>--show-regex</code>=<i>filename</i></dt>
<dd> show the regular expression automaton corresponding to a language definition file</dd></dl>
<p> Maintained by Lorenzo Bettini &lt;<a rel="nofollow" href="http://www.lorenzobettini.it">http://www.lorenzobettini.it</a>&gt;</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to &lt;bug-source-highlight at gnu.org&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1999-2008 Lorenzo Bettini &lt;<a rel="nofollow" href="http://www.lorenzobettini.it">http://www.lorenzobettini.it</a>&gt; This program comes with ABSOLUTELY NO WARRANTY.<br/>
 This is free software; you may redistribute copies of the program under the terms of the GNU General Public License. For more information about these matters, see the file named COPYING.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>Source-highlight</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>Source-highlight</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info Source-highlight</code></dd></dl>
<p> should give you access to the complete manual. </p>
