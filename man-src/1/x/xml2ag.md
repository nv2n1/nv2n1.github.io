---

title: "xml2ag(1)"
name: "xml2ag"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2ag/"
description: "xml2ag – XML to AutoGen Definiton Converter"
---

<p><b>xml2ag</b> - XML to AutoGen Definiton Converter</p> <h2>SYNOPSIS</h2>
<p>xml2ag [-flags] [-flag [value]] [--option-name[[=| ]value]] [ &lt;def-file&gt; ]</p><p>This program will convert any arbitrary XML file into equivalent AutoGen definitions, and invoke AutoGen.</p><h2>DESCRIPTION</h2>
<p>The template will be derived from either: <br/> * the <b>--override-tpl</b> command line option <br/> * a top level XML attribute named, &quot;template&quot; <br/> One or the other <b>must</b> be provided, or the program will exit with a failure message.</p>
<p>The “base-name” for the output will similarly be either: <br/> * the <b>--base-name</b> command line option <br/> * the base name of the .xml file</p> <h2>OPTIONS</h2> <h3>All other options are derived from autogen</h3>
<dl> 
<dt><b>-O</b> <i>file</i>, <b>--output</b>=<i>file</i></dt> 
<dd>Output file in lieu of AutoGen processing. <p>By default, the output is handed to an AutoGen for processing. However, you may save the definitions to a file instead.</p> </dd>
</dl> <h3>All other options</h3>
<p>These options are <i>mostly</i> just passed throug to <b>autogen</b>. The one exception is <b>--override-tpl</b> which replaces the default template in the output definitions. It does not get passed through on the command line.</p>
<dl> 
<dt><b>-L</b> <i>dir</i>, <b>--templ-dirs</b>=<i>dir</i></dt> 
<dd>Search for templates in <i>DIR</i>. This option may appear an unlimited number of times. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-T</b> <i>tpl-file</i>, <b>--override-tpl</b>=<i>tpl-file</i></dt> 
<dd>Use <i>TPL-FILE</i> for the template. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--definitions</b>=<i>file</i></dt> 
<dd>Read definitions from <i>FILE</i>. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--shell</b>=<i>shell</i></dt> 
<dd>name or path name of shell to use. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-m</b>, <b>--no-fmemopen</b></dt> 
<dd>Do not use in-mem streams. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--equate</b>=<i>char-list</i></dt> 
<dd>characters considered equivalent. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-b</b> <i>name</i>, <b>--base-name</b>=<i>name</i></dt> 
<dd>Specify <b>NAME</b> as the base name for output. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--source-time</b></dt> 
<dd>set mod times to latest source. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--writable</b>, <b>--not-writable</b></dt> 
<dd>Allow output files to be writable. The <i>not-writable</i> form will disable the option. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--loop-limit</b>=<i>lim</i></dt> 
<dd>Limit on increment loops. This option takes an integer number as its argument. The value of <i>lim</i> is constrained to being: <br/> <pre>exactly -1, or
in the range  1 through 0x1000000</pre> The default <i>lim</i> for this option is: <br/> 256 <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-t</b> <i>seconds</i>, <b>--timeout</b>=<i>seconds</i></dt> 
<dd>Limit server shell operations to <b>SECONDS</b>. This option takes an integer number as its argument. The value of <i>seconds</i> is constrained to being: <br/> <pre>in the range  0 through 3600</pre> <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--trace</b>=<i>level</i></dt> 
<dd>tracing level of detail. This option takes a keyword as its argument. The argument sets an enumeration value that can be tested by comparing them against the option value macro. The available keywords are: <br/> <pre>nothing       debug-message server-shell
templates     block-macros  expressions
everything</pre> or their numeric equivalent. <br/> <p>The default <i>level</i> for this option is: <br/> nothing</p> <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--trace-out</b>=<i>file</i></dt> 
<dd>tracing output file or filter. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--show-defs</b></dt> 
<dd>Show the definition tree. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>--used-defines</b></dt> 
<dd>Show the definitions used. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-C</b>, <b>--core</b></dt> 
<dd>Leave a core dump on a failure exit. <p>Many systems default to a zero sized core limit. If the system has the sys/resource.h header and if this option is supplied, then in the failure exit path, autogen will attempt to set the soft core limit to whatever the hard core limit is. If that does not work, then an administrator must raise the hard core size limit.</p> </dd> 
<dt><b>-s</b> <i>suffix</i>, <b>--skip-suffix</b>=<i>suffix</i></dt> 
<dd>Skip the file with this <i>SUFFIX</i>. This option may appear an unlimited number of times. This option must not appear in combination with any of the following options: select-suffix. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-o</b> <i>suffix</i>, <b>--select-suffix</b>=<i>suffix</i></dt> 
<dd>specify this output suffix. This option may appear an unlimited number of times. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-D</b> <i>value</i>, <b>--define</b>=<i>value</i></dt> 
<dd>name to add to definition list. This option may appear an unlimited number of times. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-U</b> <i>name-pat</i>, <b>--undefine</b>=<i>name-pat</i></dt> 
<dd>definition list removal pattern. This option may appear an unlimited number of times. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-M</b> <i>type</i>, <b>--make-dep</b> [<i>type</i>]</dt> 
<dd>emit make dependency file. This option may appear an unlimited number of times. <p>Pass-through AutoGen argument</p> </dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>-v</b> [{<i>v|c|n</i> <b>--version</b> [{<i>v|c|n</i>}]}]</dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>AUTHORS</h2>
<p>Bruce Korb</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1992-2018 Bruce Korb all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please send bug reports to: autogen-users@lists.sourceforge.net</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>xml2ag</b> option definitions.</p>
