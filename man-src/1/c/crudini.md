---

title: "crudini(1)"
name: "crudini"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crudini/"
description: "crudini – manipulate ini files"
---

<p>crudini – manipulate ini files</p> <h2>SYNOPSIS</h2>
<pre><code>crudini --set [OPTION]... config_file section [param] [value]
crudini --get [OPTION]... config_file [section] [param]
crudini --del [OPTION]... config_file section [param] [list value]
crudini --merge [OPTION]... config_file [section]</code></pre><h2>DESCRIPTION</h2>
<p>crudini - A utility for manipulating ini files</p>
<p>SECTION can be empty (&quot;&quot;) or &quot;DEFAULT&quot; in which case, params not in a section, i.e. global parameters are operated on. If 'DEFAULT' is used with <b>--set</b>, an explicit [DEFAULT] section is added.</p>
<p>Multiple <b>--set</b>|--del|--get operations for a config_file can be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--existing</b>[=<i>WHAT</i>]</dt> 
<dd>For <b>--set</b>, <b>--del</b> and <b>--merge</b>, fail if item is missing, where WHAT is 'file', 'section', or 'param', or if WHAT not specified; all specified items.</dd> 
<dt><b>--format</b>=<i>FMT</i></dt> 
<dd>For <b>--get</b>, select the output FMT. Formats are 'sh','ini','lines'</dd> 
<dt><b>--ini-options</b>=<i>OPT</i></dt> 
<dd>Set options for handling ini files. Options are: 'nospace': use format name=value not name = value 'space': ensure name = value format 'sectionspace': ensure one blank line between sections 'ignoreindent': ignore leading whitespace</dd> 
<dt><b>--inplace</b></dt> 
<dd>Lock and write files in place. This is not atomic but has less restrictions than the default replacement method.</dd> 
<dt><b>--list</b></dt> 
<dd>For <b>--set</b> and <b>--del</b>, update a list (set) of values</dd> 
<dt><b>--list-sep</b>=<i>STR</i></dt> 
<dd>Delimit list values with &quot;STR&quot; instead of &quot; ,&quot;. An empty STR means any whitespace is a delimiter.</dd> 
<dt><b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to FILE instead. '-' means stdout</dd> 
<dt><b>--verbose</b></dt> 
<dd>Indicate on stderr if changes were made</dd> 
<dt><b>--help</b></dt> 
<dd>Write this help to stdout</dd> 
<dt><b>--version</b></dt> 
<dd>Write version to stdout</dd>
</dl> <h2>EXAMPLES</h2>
<p># Add/Update a var</p>
<dl> 
 
<dd>crudini --set config_file section parameter value</dd>
</dl>
<p># Add/Update a var in the root or global area. # I.e. that's not under a [section].</p>
<dl> 
 
<dd>crudini --set config_file &quot;&quot; parameter value</dd>
</dl>
<p># Update an existing var</p>
<dl> 
 
<dd>crudini --set --existing config_file section parameter value</dd>
</dl>
<p># Add/Update/Delete multiple variables atomically</p>
<dl> 
 
<dd>crudini --set config_file section parameter1 value \</dd>
</dl>
<p>--set config_file section parameter2 value \</p>
<p>--del config_file section parameter3</p>
<p># Get multiple items from stdin</p>
<dl> 
 
<dd>env | crudini --get - '' USER --get - '' SHELL</dd>
</dl>
<p># Add/Append a value to a comma separated list # Note any whitespace around commas is ignored</p>
<dl> 
 
<dd>crudini --set --list config_file section parameter a_value</dd>
</dl>
<p># Add/Append a value to a whitespace separated list # Note multiline lists are supported (as newline is whitespace)</p>
<dl> 
 
<dd>crudini --set --list --list-sep= config_file section parameter a_value</dd>
</dl>
<p># Delete a var</p>
<dl> 
 
<dd>crudini --del config_file section parameter</dd>
</dl>
<p># Delete a section</p>
<dl> 
 
<dd>crudini --del config_file section</dd>
</dl>
<p># output a value</p>
<dl> 
 
<dd>crudini --get config_file section parameter</dd>
</dl>
<p># output a global value not in a section</p>
<dl> 
 
<dd>crudini --get config_file &quot;&quot; parameter</dd>
</dl>
<p># output a section</p>
<dl> 
 
<dd>crudini --get config_file section</dd>
</dl>
<p># output a section, parseable by shell</p>
<dl> 
 
<dd>eval &quot;$(crudini --get --format=sh config_file section)&quot;</dd>
</dl>
<p># update an ini file from shell variable(s)</p>
<dl> 
 
<dd>echo name=&quot;$name&quot; | crudini --merge config_file section</dd>
</dl>
<p># merge an ini file from another ini</p>
<dl> 
 
<dd>crudini --merge config_file &lt; another.ini</dd>
</dl>
<p># compare two ini files using standard UNIX text processing</p>
<dl> 
 
<dd>diff &lt;(crudini --get --format=lines file1.ini|sort) \</dd> 
 
<dd>&lt;(crudini --get --format=lines file2.ini|sort)</dd>
</dl>
<p># Rewrite ini file to use name=value format rather than name = value</p>
<dl> 
 
<dd>crudini --ini-options=nospace --set config_file &quot;&quot;</dd>
</dl>
<p># Add/Update a var, ensuring complete file in name=value format</p>
<dl> 
 
<dd>crudini --ini-options=nospace --set config_file section parameter value</dd>
</dl>
<p># Rewrite ini file to ensure a single blank line between sections, # and no leading or trailing blank lines</p>
<dl> 
 
<dd>crudini --ini-options=sectionspace --set config_file &quot;&quot;</dd>
</dl>
<p># Read indented ini file, like .gitconfig</p>
<dl> 
 
<dd>crudini --ini-options=ignoreindent --format=lines --get ~/.gitconfig</dd>
</dl>
