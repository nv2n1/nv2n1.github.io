---

title: "source-highlight(1)"
name: "source-highlight"
section: "1"
letter: "s"
url: "/docs/linux/man/1-source-highlight/"
description: "Source-highlight – convert source code to syntax highlighted document"
---

<p>Source-highlight – convert source code to syntax highlighted document</p> <h2>SYNOPSIS</h2>
<pre><code>source-highlight [OPTIONS]... &lt; INPUT_FILE &gt; OUTPUT_FILE</code></pre><h2>DESCRIPTION</h2>
<p>GNU GNU source-highlight 3.1.9</p>
<p>Highlight the syntax of a source file (e.g. Java) into a specific format (e.g. HTML)</p>
<dl> 
 
<dd>source-highlight [OPTIONS]... <b>-i</b> INPUT_FILE <b>-o</b> OUTPUT_FILE source-highlight [OPTIONS]... [FILES]...</dd>
</dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--detailed-help</b></dt> 
<dd>Print help, including all details and hidden options, and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-i</b>, <b>--input</b>=<i>FILENAME</i></dt> 
<dd>Input file (default=stdin)</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILENAME</i></dt> 
<dd>Output file (default=stdout, when the third invocation form is used). If 'STDOUT' is specified, the output is directed to standard output</dd>
</dl>
<p>You can simply specify some files at the command line and also use regular expressions (for instance *.java). In this case the name for the output files will be formed using the name of the source file with a .EXT appended, where EXT is the extension chosen according to the output format specified (for instance .html).</p>
<dl> 
<dt><b>-s</b>, <b>--src-lang</b>=<i>STRING</i></dt> 
<dd>source language (use <b>--lang-list</b> to get the complete list). If not specified, the source language will be guessed from the file extension.</dd> 
<dt><b>--lang-list</b></dt> 
<dd>list all the supported language and associated language definition file</dd> 
<dt><b>--outlang-list</b></dt> 
<dd>list all the supported output language and associated language definition file</dd> 
<dt><b>-f</b>, <b>--out-format</b>=<i>STRING</i></dt> 
<dd>output format (use <b>--outlang-list</b> to get the complete list) (default=`html')</dd> 
<dt><b>-d</b>, <b>--doc</b></dt> 
<dd>create an output file that can be used as a stand alone document (e.g., not to be included in another one)</dd> 
<dt><b>--no-doc</b></dt> 
<dd>cancel the <b>--doc</b> option even if it is implied (e.g., when css is given)</dd> 
<dt><b>-c</b>, <b>--css</b>=<i>FILENAME</i></dt> 
<dd>the external style sheet filename. Implies <b>--doc</b></dd> 
<dt><b>-T</b>, <b>--title</b>=<i>STRING</i></dt> 
<dd>give a title to the output document. Implies <b>--doc</b></dd> 
<dt><b>-t</b>, <b>--tab</b>=<i>INT</i></dt> 
<dd>specify tab length. (default=`8')</dd> 
<dt><b>-H</b>, <b>--header</b>=<i>FILENAME</i></dt> 
<dd>file to insert as header</dd> 
<dt><b>-F</b>, <b>--footer</b>=<i>FILENAME</i></dt> 
<dd>file to insert as footer</dd> 
<dt><b>--style-file</b>=<i>FILENAME</i></dt> 
<dd>specify the file containing format options (default=`default.style')</dd> 
<dt><b>--style-css-file</b>=<i>FILENAME</i> specify the file containing format options (in</dt> 
<dd>css syntax)</dd> 
<dt><b>--style-defaults</b>=<i>FILENAME</i> specify the file containing defaults for format</dt> 
<dd>options (default=`style.defaults')</dd> 
<dt><b>--outlang-def</b>=<i>FILENAME</i></dt> 
<dd>output language definition file</dd> 
<dt><b>--outlang-map</b>=<i>FILENAME</i></dt> 
<dd>output language map file (default=`outlang.map')</dd> 
<dt><b>--data-dir</b>=<i>PATH</i></dt> 
<dd>directory where language definition files and language maps are searched for. If not specified these files are searched for in the current directory and in the data dir installation directory</dd> 
<dt><b>--output-dir</b>=<i>PATH</i></dt> 
<dd>output directory</dd> 
<dt><b>--lang-def</b>=<i>FILENAME</i></dt> 
<dd>language definition file</dd> 
<dt><b>--lang-map</b>=<i>FILENAME</i></dt> 
<dd>language map file (default=`lang.map')</dd> 
<dt><b>--show-lang-elements</b>=<i>FILENAME</i></dt> 
<dd>prints the language elements that are defined</dd>
<dd>in the language definition file</dd></dl>
<dl> 
<dt><b>--infer-lang</b></dt> 
<dd>force to infer source script language (overriding given language specification)</dd>
</dl> <h3>Lines:</h3>
<dl> 
<dt><b>-n</b>, <b>--line-number</b>[=<i>PADDING</i>]</dt> 
<dd>number all output lines, using the specified padding character (default=`0')</dd> 
<dt><b>--line-number-ref</b>[=<i>PREFIX</i>]</dt> 
<dd>number all output lines and generate an anchor,</dd> 
<dt>made of the specified prefix + the line</dt> 
<dd>number (default=`line')</dd>
</dl>
<p>Filtering output:</p>
<dl> 
 
<dd>Mode: linerange</dd> 
 
<dd>specifying line ranges</dd>
</dl>
<dl> 
<dt><b>--line-range</b>=<i>STRING</i></dt> 
<dd>generate only the lines in the specified range(s)</dd> 
<dt><b>--range-separator</b>=<i>STRING</i></dt> 
<dd>the optional separator to be printed among ranges (e.g., &quot;...&quot;)</dd> 
<dt><b>--range-context</b>=<i>INT</i></dt> 
<dd>number of (context) lines generated even if not in range</dd>
<dd>Mode: regexrange</dd> 
 
<dd>specifying regular expression delimited ranges</dd></dl>
<dl> 
<dt><b>--regex-range</b>=<i>STRING</i></dt> 
<dd>generate only the lines within the specified regular expressions</dd>
</dl> <h3>reference generation:</h3>
<dl> 
<dt><b>--gen-references</b>=<i>STRING</i></dt> 
<dd>generate references (possible values=&quot;inline&quot;, &quot;postline&quot;, &quot;postdoc&quot; default=`inline')</dd> 
<dt><b>--ctags-file</b>=<i>FILENAME</i></dt> 
<dd>specify the file generated by ctags that will be used to generate references (default=`tags')</dd> 
<dt><b>--ctags</b>=<i>CMD</i></dt> 
<dd>how to run the ctags command. If this option is not specified, ctags will be executed with the default value. If it is specified with an empty string, ctags will not be executed at all (default=`ctags <b>--excmd</b>=<i>n</i> <b>--tag-relative</b>=<i>yes</i>')</dd>
</dl> <h3>testing:</h3>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode on</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>print no progress information</dd> 
<dt><b>--binary-output</b></dt> 
<dd>write output files in binary mode</dd> 
<dt><b>--statistics</b></dt> 
<dd>print some statistics (i.e., elapsed time)</dd> 
<dt><b>--gen-version</b></dt> 
<dd>put source-highlight version in the generated file (default=on)</dd> 
<dt><b>--check-lang</b>=<i>FILENAME</i></dt> 
<dd>only check the correctness of a language definition file</dd> 
<dt><b>--check-outlang</b>=<i>FILENAME</i></dt> 
<dd>only check the correctness of an output language definition file</dd> 
<dt><b>--failsafe</b></dt> 
<dd>if no language definition is found for the input, it is simply copied to the output</dd> 
<dt><b>-g</b>, <b>--debug-langdef</b>[=<i>TYPE</i>]</dt> 
<dd>debug a language definition. In dump mode just dumps all the steps; in interactive, at each step, waits for some input (press ENTER to step) (possible values=&quot;interactive&quot;, &quot;dump&quot; default=`dump')</dd> 
<dt><b>--show-regex</b>=<i>FILENAME</i></dt> 
<dd>show the regular expression automaton corresponding to a language definition file</dd>
</dl>
<p>Maintained by Lorenzo Bettini &lt;http://www.lorenzobettini.it&gt;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-source-highlight at gnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2008 Lorenzo Bettini &lt;http://www.lorenzobettini.it&gt; This program comes with ABSOLUTELY NO WARRANTY. <br/> This is free software; you may redistribute copies of the program under the terms of the GNU General Public License. For more information about these matters, see the file named COPYING.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>Source-highlight</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>Source-highlight</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info Source-highlight</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
