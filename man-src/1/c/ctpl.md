---

title: "ctpl(1)"
name: "ctpl"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctpl/"
description: "ctpl – CTPL command-line template parsing tool"
---

<p><b>ctpl</b> - CTPL command-line template parsing tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>ctpl [OPTION]... INPUTFILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>ctpl</b> parses one or more <i>INPUTFILE</i> template against the provided environment and outputs the result.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the command line options.  </dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>Write output to <i>FILE</i>. If not provided, defaults to stdout.  </dd> 
<dt><b>-e</b>, <b>--env-file</b>=<i>ENVFILE</i></dt> 
<dd>Add environment from <i>ENVFILE</i>. This option may appear more than once.  </dd> 
<dt><b>-c</b>, <b>--env-chunk</b>=<i>CHUNK</i></dt> 
<dd>Add environment chunk <i>CHUNK</i>. This option may appear more than once.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version information and exit.  </dd> 
<dt><b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>Specify the encoding of the input and output files. The default encoding is the system's one.  </dd>
</dl> <h2>TEMPLATE AND ENVIRONMENT DESCRIPTION SYNTAX</h2>
<p>For the documentation about the syntax of templates and environment descriptions, see the CTPL library's documentation.</p>
 <h2>REPORTING BUGS</h2>
<p>Report CTPL bugs to ban@herbesfolles.org <br/> CTPL home page: &lt;http://ctpl.tuxfamily.org&gt;</p>
 <h2>AUTHOR</h2>
<p>Colomban Wendling (ban@herbesfolles.org)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Colomban Wendling. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
