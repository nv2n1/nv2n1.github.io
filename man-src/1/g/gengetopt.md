---

title: "gengetopt(1)"
name: "gengetopt"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gengetopt/"
description: "gengetopt – manual page for gengetopt 2.22.6"
---

<p> gengetopt &#8211; manual page for gengetopt 2.22.6</p>
<h2>SYNOPSIS</h2>
<p> <code>gengetopt</code> [<i>OPTIONS</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> GNU gengetopt 2.22.6 </p>
<p> This program generates a C function that uses getopt_long function to parse the command line options, validate them and fill a struct.</p>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Print help and exit</dd>
<dt><code>--detailed-help</code></dt>
<dd> Print help, including all details and hidden options, and exit</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> Print version and exit</dd></dl>
<p> Main options:</p>
<dl>
<dt><code>-i</code>, <code>--input</code>=<i>filename</i></dt>
<dd> input file (default std input)</dd>
<dt><code>-f</code>, <code>--func-name</code>=<i>name</i></dt>
<dd> name of generated function (default=`cmdline_parser&#8217;)</dd>
<dt><code>-a</code>, <code>--arg-struct-name</code>=<i>name</i></dt>
<dd> name of generated args info struct (default=`gengetopt_args_info&#8217;)</dd>
<dt><code>-F</code>, <code>--file-name</code>=<i>name</i></dt>
<dd> name of generated file (default=`cmdline&#8217;)</dd>
<dt><code>--output-dir</code>=<i>path</i></dt>
<dd> output directory</dd>
<dd> if this option is not specified, the files are generated in the current directory.</dd>
<dt><code>--header-output-dir</code>=<i>path</i></dt>
<dd> header output directory</dd>
<dt><code>--src-output-dir</code>=<i>path</i></dt>
<dd> source output directory</dd>
<dt><code>-c</code>, <code>--c-extension</code>=<i>ext</i></dt>
<dd> extension of c file (default=`c&#8217;)</dd>
<dt><code>-H</code>, <code>--header-extension</code>=<i>ext</i></dt>
<dd> extension of header file (default=`h&#8217;)</dd>
<dt><code>-l</code>, <code>--long-help</code></dt>
<dd> long usage line in help</dd>
<dd> The usage line will print all the options, e.g.,</dd>
<dd> sample1 <code>-iINT</code>|&#8211;int-opt=INT [-h|&#8211;help]</dd>
<dt><code>--default-optional</code></dt>
<dd> by default, an option is considered optional if not specified otherwise</dd>
<dt><code>-u</code>, <code>--unamed-opts</code>[=<i>STRING</i>]</dt>
<dd> accept options without names (e.g., file names) (default=`FILES&#8217;)</dd></dl>
<p> The parser generated is thought to be used to parse the command line arguments. However, you can also generate parsers for configuration files, or strings that contain the arguments to parse, by using the following two options.</p>
<dl>
<dt><code>-C</code>, <code>--conf-parser</code></dt>
<dd> generate a config file parser</dd>
<dt><code>-S</code>, <code>--string-parser</code></dt>
<dd> generate a string parser (the string contains the command line)</dd></dl>
<h3>Additional options:</h3>
<dl>
<dt><code>-G</code>, <code>--include-getopt</code></dt>
<dd> adds the code for getopt_long in the generated C file</dd>
<dt><code>-n</code>, <code>--no-handle-help</code></dt>
<dd> do not handle <code>--help</code>|-h automatically</dd>
<dd> If <code>--no-handle-help</code> is specified, the command line option <code>--help</code>|-h will not be handled automatically, so the programmer will be able to print some other information; then the function for printing the standard help output can be used; this function is called &lt;parser-name&gt;_print_help.</dd>
<dd> Notice that, although the programmer can handle <code>--help</code>|-h manually, the parser will return after finding such option: the other command line options, if any, will be ignored. In case you want to have full control on <code>--help</code>|-h, you should use <code>--ho-help</code>.</dd>
<dt><code>--no-help</code></dt>
<dd> do not add <code>--help</code>|-h automatically</dd>
<dd> With this option you can disable the automatic addition of options <code>--help</code>|-h. The programmer will then be able to add this option in the input file and handle it as he sees fit. Notice that <code>--no-help</code> will also disable the automatic options <code>--detailed-help</code> and <code>--full-help</code>.</dd>
<dd> The programmer can still define options with short character h as he wants, but he cannot define options help, unless he specifies <code>--no-help</code> (otherwise an error will be printed).</dd>
<dt><code>-N</code>, <code>--no-handle-version</code></dt>
<dd> do not handle <code>--version</code>|-V automatically</dd>
<dt><code>--no-version</code></dt>
<dd> do not add <code>--version</code>|-V automatically</dd>
<dd> See above the details about <code>--no-handle-help</code> and <code>--no-help</code>, respectively.</dd>
<dt><code>-e</code>, <code>--no-handle-error</code></dt>
<dd> do not exit on errors</dd>
<dd> With this option, if the generated parser encounters an error (e.g., an unknown option) it does not make the main program exit; instead, the parser function returns a value different 0, and the main program can print a help message.</dd>
<dt><code>--show-required</code>[=<i>STRING</i>]</dt>
<dd> in the output of help will specify which options are mandatory, by using the optional passed string (default=`(mandatory)&#8217;)</dd>
<dt><code>--strict-hidden</code></dt>
<dd> completely hide hidden options</dd>
<dt><code>-g</code>, <code>--gen-version</code></dt>
<dd> put gengetopt version in the generated file (default=on)</dd>
<dt><code>--set-package</code>=<i>STRING</i></dt>
<dd> set the package name (override package defined in the .ggo file)</dd>
<dt><code>--set-version</code>=<i>STRING</i></dt>
<dd> set the version number (override version defined in the .ggo file)</dd>
<dt><code>--show-help</code></dt>
<dd> show the output of <code>--help</code> instead of generating code</dd>
<dt><code>--show-full-help</code></dt>
<dd> show the output of <code>--full-help</code> (i.e., including hidden options) instead of generating code</dd>
<dt><code>--show-detailed-help</code></dt>
<dd> show the output of <code>--detailed-help</code> (i.e., including details and hidden options) instead of generating code</dd>
<dt><code>--show-version</code></dt>
<dd> show the output of <code>--version</code> instead of generating code</dd></dl>
<p> Please refer to the info manual for further explanations. </p>
<p> Maintained by Lorenzo Bettini &lt;<a rel="nofollow" href="http://www.lorenzobettini.it">http://www.lorenzobettini.it</a>&gt;</p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 1999-2011 Free Software Foundation Inc. This program comes with ABSOLUTELY NO WARRANTY; for details please see the file &#8216;COPYING&#8217; supplied with the source code.<br/>
 This is free software, and you are welcome to redistribute it under certain conditions; again, see &#8216;COPYING&#8217; for details. This program is released under the GNU General Public License.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>gengetopt</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>gengetopt</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info gengetopt</code></dd></dl>
<p> should give you access to the complete manual. </p>
