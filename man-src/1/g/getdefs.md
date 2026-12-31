---

title: "getdefs(1)"
name: "getdefs"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getdefs/"
description: "getdefs – AutoGen Definition Extraction Tool"
---

<p><b>getdefs</b> - AutoGen Definition Extraction Tool</p> <h2>SYNOPSIS</h2>
<p>getdefs [option-name value]</p><p>All arguments are named options.</p><p>If no input argument is provided or is set to simply "-", and if stdin is not a tty, then the list of input files will be read from stdin.</p><h2>DESCRIPTION</h2>
<p>This program extracts AutoGen definitions from a list of source files. Definitions are delimited by <b>/*=&lt;entry-type&gt; &lt;entry-name&gt;0fP and</b> <b></b><b>=*/0fP.</b></p> <h2>OPTIONS</h2> <h3>Specify which definitions are of interest and what to say about them</h3>
<dl> 
<dt>defs-to-get=<i>reg-ex</i></dt> 
<dd>Regexp to look for after the &quot;/*=&quot;. <p>If you want definitions only from a particular category, or even with names matching particular patterns, then specify this regular expression for the text that must follow the <b>/*=</b>.</p> </dd> 
<dt>subblock=<i>sub-def</i></dt> 
<dd>subblock definition names. This option may appear an unlimited number of times. <p>This option is used to create shorthand entries for nested definitions. For example, with:</p> <p><i>using subblock thus</i> <b>--subblock=arg=argname,type,null</b></p> <p><i>and defining an <b>arg</b> thus</i> <b>arg: this, char *</b></p> <p><i>will then expand to:</i> <b>arg = { argname = this; type = &quot;char *&quot;; @</b>;} <br/> The &quot;this, char *&quot; string is separated at the commas, with the white space removed. You may use characters other than commas by starting the value string with a punctuation character other than a single or double quote character. You may also omit intermediate values by placing the commas next to each other with no intervening white space. For example, &quot;+mumble++yes+&quot; will expand to: <br/> <b>arg = { argname = mumble; null = &quot;yes&quot;; @</b>;}.</p> </dd> 
<dt>listattr=<i>def</i></dt> 
<dd>attribute with list of values. This option may appear an unlimited number of times. <p>This option is used to create shorthand entries for definitions that generally appear several times. That is, they tend to be a list of values. For example, with: <br/> <b>listattr=foo</b> defined, the text: <br/> <b>foo: this, is, a, multi-list</b> will then expand to: <br/> <b>foo = 'this', 'is', 'a', 'multi-list';</b> <br/> The texts are separated by the commas, with the white space removed. You may use characters other than commas by starting the value string with a punctuation character other than a single or double quote character.</p> </dd>
</dl> <h3>specify how to number the definitions</h3>
<dl> 
<dt>ordering [=<i>file-name</i>], <b>--no-ordering</b></dt> 
<dd>Alphabetize or use named file. The <i>no-ordering</i> form will disable the option. This option is enabled by default. <p>By default, ordering is alphabetical by the entry name. Use, <b>no-ordering</b> if order is unimportant. Use <b>ordering</b> with no argument to order without case sensitivity. Use <b>ordering=&lt;file-name&gt;</b> if chronological order is important. getdefs will maintain the text content of <b>file-name</b>. <b>file-name</b> need not exist.</p> </dd> 
<dt>first-index=<i>first-index</i></dt> 
<dd>The first index to apply to groups. This option takes an integer number as its argument. The default <i>first-index</i> for this option is: <br/> 0 <p>By default, the first occurrence of a named definition will have an index of zero. Sometimes, that needs to be a reserved value. Provide this option to specify a different starting point.</p> </dd>
</dl> <h3>Definition insertion options</h3>
<dl> 
<dt>filelist [=<i>file</i>]</dt> 
<dd>Insert source file names into defs. <p>Inserts the name of each input file into the output definitions. If no argument is supplied, the format will be:</p> <pre>    infile = '%s';</pre> If an argument is supplied, that string will be used for the entry name instead of <b>infile</b>.</dd> 
<dt>assign=<i>ag-def</i></dt> 
<dd>Global assignments. This option may appear an unlimited number of times. <p>The argument to each copy of this option will be inserted into the output definitions, with only a semicolon attached.</p> </dd> 
<dt>common-assign=<i>ag-def</i></dt> 
<dd>Assignments common to all blocks. This option may appear an unlimited number of times. <p>The argument to each copy of this option will be inserted into each output definition, with only a semicolon attached.</p> </dd> 
<dt>copy=<i>file</i></dt> 
<dd>File(s) to copy into definitions. This option may appear an unlimited number of times. <p>The content of each file named by these options will be inserted into the output definitions.</p> </dd> 
<dt>srcfile [=<i>file</i>]</dt> 
<dd>Insert source file name into each def. <p>Inserts the name of the input file where a definition was found into the output definition. If no argument is supplied, the format will be:</p> <pre>    srcfile = '%s';</pre> If an argument is supplied, that string will be used for the entry name instead of <b>srcfile</b>.</dd> 
<dt>linenum [=<i>def-name</i>]</dt> 
<dd>Insert source line number into each def. <p>Inserts the line number in the input file where a definition was found into the output definition. If no argument is supplied, the format will be:</p> <pre>    linenum = '%s';</pre> If an argument is supplied, that string will be used for the entry name instead of <b>linenum</b>.</dd>
</dl> <h3>specify which files to search for markers</h3>
<dl> 
<dt>input=<i>src-file</i></dt> 
<dd>Input file to search for defs. This option may appear an unlimited number of times. This option is the default option. <p>All files that are to be searched for definitions must be named on the command line or read from <b>stdin</b>. If there is only one <b>input</b> option and it is the string, &quot;-&quot;, then the input file list is read from <b>stdin</b>. If a command line argument is not an option name and does not contain an assignment operator (<b>=</b>), then it defaults to being an input file name. At least one input file must be specified.</p> </dd>
</dl> <h3>Definition output disposition options:</h3>
<dl> 
<dt>output=<i>file</i></dt> 
<dd>Output file to open. This option is a member of the autogen class of options. <p>If you are not sending the output to an AutoGen process, you may name an output file instead.</p> </dd> 
<dt>autogen [=<i>ag-cmd</i>], <b>--no-autogen</b></dt> 
<dd>Invoke AutoGen with defs. The <i>no-autogen</i> form will disable the option. This option is enabled by default. This option is a member of the autogen class of options. <p>This is the default output mode. Specifying <b>no-autogen</b> is equivalent to <b>output=-</b>. If you supply an argument to this option, that program will be started as if it were AutoGen and its standard in will be set to the output definitions of this program.</p> </dd> 
<dt>template=<i>file</i></dt> 
<dd>Template Name. <p>Specifies the template name to be used for generating the final output.</p> </dd> 
<dt>agarg=<i>ag-opt</i></dt> 
<dd>AutoGen Argument. This option may appear an unlimited number of times. This option must not appear in combination with any of the following options: output. <p>This is a pass-through argument. It allows you to specify any arbitrary argument to be passed to AutoGen.</p> </dd> 
<dt>base-name=<i>name</i></dt> 
<dd>Base name for output file(s). This option must not appear in combination with any of the following options: output. <p>When output is going to AutoGen, a base name must either be supplied or derived. If this option is not supplied, then it is taken from the <b>template</b> option. If that is not provided either, then it is set to the base name of the current directory.</p> </dd> 
<dt>help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>more-help</dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt>save-opts [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt>load-opts=<i>cfgfile</i>, <i>no-load-opts</i></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd> 
<dt>version [{<i>v|c|n</i>}]</dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>/dev/null</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.getdefsrc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>2 (EXIT_INVALID_INPUT)</dt> 
<dd>An input file was specified that is not a file</dd> 
<dt>3 (EXIT_NO_MEM)</dt> 
<dd>Insufficient memory for operation</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is documented more fully in the Getdefs section of the Add-On chapter in the <b>AutoGen</b> Info system documentation.</p> <h2>AUTHORS</h2>
<p>Bruce Korb</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1999-2018 Bruce Korb all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please send bug reports to: autogen-users@lists.sourceforge.net</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>getdefs</b> option definitions.</p>
