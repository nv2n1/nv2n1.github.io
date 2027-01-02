---
title: "getopt_long(1)"
name: "getopt_long"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getopt_long/"
description: "getopts – libbash library for command line parameters parsing"
---

<p><code>getopts</code> – libbash library for command line parameters parsing</p> <h2>SYNOPSIS</h2>
<pre><code>$retval getopt_long ⟨Instructions⟩ ⟨Parameters⟩</code></pre><h2>DESCRIPTION</h2>
<p>This is a documentation for <i>libbash</i> getopts library, that implements <i>getopt_long</i> function for <a href="/docs/linux/man/1-bash/">bash</a>(1). For documentation of bash getopts function, please see <a href="/docs/linux/man/1-getopts/">getopts</a>(1) ( <a href="/docs/linux/man/1-getopts/">getopts</a>(1posix) on some systems).</p><p>Here is a table for reference:</p>
<dl> 
<dt><a href="/docs/linux/man/1-getopts/">getopts</a>(1)</dt> 
<dd>(or 1posix on some systems) implemented by <i>bash</i></dd> 
<dt>getopts(3)</dt> 
<dd>implemented by <i>libbash</i>.</dd> 
<dt><a href="/docs/linux/man/1-getopt/">getopt</a>(1)</dt> 
<dd>implemented by getopt utils (part of util-linux)</dd> 
<dt>getopt_long(1)</dt> 
<dd>implemented by <i>libbash</i> and installed to section 1 instead of 3 to prevent collision with C man pages.</dd> 
<dt><a href="/docs/linux/man/3-getopt/">getopt</a>(3)</dt> 
<dd>implemented by GNU C library.</dd> 
<dt><a href="/docs/linux/man/3-getopt_long/">getopt_long</a>(3)</dt> 
<dd>implemented by GNU C library.</dd>
</dl><p>I have also seen separate getopt utility which part of util-linux package.</p><p>The <i>getopt_long</i> function parses the command line arguments. It uses <var>Instructions</var> as the rules for parsing the <var>Parameters</var>.</p> <h3>The Instructions</h3>
<p>A string that specifies rules for parameters parsing. The instructions string is built of a group of independent instructions, separated by a white space. Each instruction must have the following structure:</p>
<p><b>-&lt;SingleLetter&gt;|--&lt;MultiLetter&gt;-&gt;&lt;VariableName&gt;[:]</b></p>
<p>This structure contains three parts:</p>
<dl> 
<dt><b>-&lt;SingleLetter&gt;</b></dt> 
<dd>This is the parameter single-letter sign. For example <code>-h</code>.</dd> 
<dt><b>--&lt;MultiLetter&gt;</b></dt> 
<dd>This is the parameter's corresponding multi-letter sign. For example <code>--help</code>.</dd> 
<dt><b>&lt;VariableName&gt;[:]</b></dt> 
<dd>This is the name of the variable that will contain the parameter value. For example: <b>HELP</b>. <p>The Variable name can represent one of two variables types:</p> <dl> 
<dt><b>Flag variable</b> <code>(not followed by</code> ‘<code>:</code>’)</dt> 
<dd>In this case, it will hold the value 1 if ‘<code>on</code>’ (i.e. was specified on command line) and will not be defined if ‘<code>off</code>’.</dd> 
<dt><b>Value variable</b> <code>(followed by</code> ‘<code>:</code>’)</dt> 
<dd>In this case, the value it will hold is the string that was given as the next parameter in the <var>Parameters</var> string (Separated by white-space or ‘<code>=</code>’ ). If input contains more then one instance of the considered command line option, an array of the given parameters will be set as the value of the variable.</dd> </dl> </dd>
</dl> <h3>The Parameters</h3>
<p>The <var>Parameters</var> are simply the parameters you wish to parse.</p> <h2>RETURN VALUE</h2>
<p>This function returns a string that contains a set of variables definitions. In order to define the variables, this string should be given as a parameter to <i>eval</i> function. This value is returned in the variable <var>$retval</var>.</p> <h2>EXAMPLES</h2>
<p>Parse command line parameters looking for the flags <code>-h</code> | <code>--help</code> and <code>-v</code> | <code>--version</code> and for the value <code>-p</code> | <code>--path</code> :</p> <pre>getopt_long '-h|--help-&gt;HELP
              -v|--version-&gt;VERSION
              -p|--path-&gt;PATH:' $*
eval $retval</pre> <p>In this example, for the parameters <b>--help --path=/usr/</b> the variables that will be created are:</p> <pre>HELP=1
PATH=/usr/</pre> <p>for the parameters <b>--help --path=/usr --path=/bin</b> the variables that will be created are:</p> <pre>HELP=1
PATH=(/usr /bin)</pre> <h2>BUGS</h2> <p>Values must not contain the string `__getopts__'. This string will be parsed as a single white-space.</p>
<p>A value should not start with an already defined multi-letter sign. If such a value exists, it will be treated as the equivalent singe-letter sign. This bug only accures when using a single-letter sign, or a multi-letter sign that are not followed by a `='.</p>
<p>For example: If we have a script named `foo', and we parse the parameters `-d|--dir:' and `-f|--file:', then</p> <pre>foo -d --file</pre>
<p>and</p>
<pre>foo --dir --file</pre>
<p>will not work</p>
<pre>foo --dir=--file</pre>
<p>will work.</p> <h2>AUTHORS</h2>
<p>Hai Zaar ⟨haizaar@haizaar.com⟩ <br/> Gil Ran ⟨gil@ran4.net⟩</p> <h2>SEE ALSO</h2>
<p>ldbash(1), getopt_long(1), <a href="/docs/linux/man/1-getopts/">getopts</a>(1), <a href="/docs/linux/man/1-getopt/">getopt</a>(1), libbash(1), <a href="/docs/linux/man/3-getopt/">getopt</a>(3), <a href="/docs/linux/man/3-getopt_long/">getopt_long</a>(3)</p>
