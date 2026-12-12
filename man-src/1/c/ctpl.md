---

title: "ctpl(1)"
name: "ctpl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctpl/"
description: "ctpl – CTPL command-line template parsing tool"
---

<p> <code>ctpl</code> &#8211; CTPL command-line template parsing tool </p>
<h2>SYNOPSIS</h2>
<p> <code>ctpl</code> [<i>OPTION</i>]&#8230; <i>INPUTFILE</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> <code>ctpl</code> parses one or more <i>INPUTFILE</i> template against the provided environment and outputs the result. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> Prints the command line options. </dd>
<dt><code>-o</code>, <code>--output</code>=<i>FILE</i></dt>
<dd> Write output to <i>FILE</i>. If not provided, defaults to stdout. </dd>
<dt><code>-e</code>, <code>--env-file</code>=<i>ENVFILE</i></dt>
<dd> Add environment from <i>ENVFILE</i>. This option may appear more than once. </dd>
<dt><code>-c</code>, <code>--env-chunk</code>=<i>CHUNK</i></dt>
<dd> Add environment chunk <i>CHUNK</i>. This option may appear more than once. </dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> Be verbose. </dd>
<dt><code>--version</code></dt>
<dd> Print the version information and exit. </dd>
<dt><code>--encoding</code>=<i>ENCODING</i></dt>
<dd> Specify the encoding of the input and output files. The default encoding is the system&#8217;s one. </dd>
</dl>
<h2>TEMPLATE AND ENVIRONMENT DESCRIPTION SYNTAX</h2>
<p> For the documentation about the syntax of templates and environment descriptions, see the CTPL library&#8217;s documentation. </p>
<h2>REPORTING BUGS</h2>
<p> Report CTPL bugs to ban [at] herbesfolles.org<br/>
 CTPL home page: &lt;<a rel="nofollow" href="http://ctpl.tuxfamily.org">http://ctpl.tuxfamily.org</a>&gt; </p>
<h2>AUTHOR</h2>
<p> Colomban Wendling (ban [at] herbesfolles.org) </p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2010 Colomban Wendling. License GPLv3+: GNU GPL version 3 or later &lt;<a rel="nofollow" href="http://gnu.org/licenses/gpl.html">http://gnu.org/licenses/gpl.html</a>&gt;.<br/>
 This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. </p>
