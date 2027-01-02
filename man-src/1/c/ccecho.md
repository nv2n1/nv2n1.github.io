---
title: "ccecho(1)"
name: "ccecho"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccecho/"
description: "ccecho – ccecho (conditional color echo) lets you use colored output for STDOUT while using regular output for log files, pipes and scripts"
---

<p>ccecho – ccecho (conditional color echo) lets you use colored output for STDOUT while using regular output for log files, pipes and scripts</p> <h2>SYNOPSIS</h2>
<pre><code>ccecho LEVEL MESSAGE</code></pre><h2>DESCRIPTION</h2>
<p>Prints a colored message string to STDOUT or STDERR using bash color codes. The color and the output channel depend on the LEVEL keyword. When the SHELL environment variable COLOR is set to either &quot;0&quot; or &quot;no&quot; no color output is generated.</p>
<p>The main purpose of this script is to provide an easy method to generate colored output when the output should go to STDOUT, and regular output (using echo -e) for log files, pipes and scripts (by exporting COLOR=0).</p> <h2>PARAMETERS</h2>
<p>ccecho takes two parameters, both are mandatory:</p> <h3>LEVEL</h3>
<p>Determines which color is used. Must be used as the first parameter. Is ignored, when the ebvironment variable COLOR is set to &quot;0&quot; or &quot;no&quot;.</p>
 <pre>error   -&gt;  bold red, STDERR
info    -&gt;  purple, STDOUT
normal  -&gt;  no color, STDOUT
result  -&gt;  green, STDOUT
warn    -&gt;  red, STDERR</pre> <h3>MESSAGE</h3>
<p>The message to be printed. Needs to be quoted using double quotes. You may use sequences supported by echo (1) such as \n to insert a newline and \t to insert a tab.</p> <h2>ENVIRONMENT</h2>
<p><b>COLOR</b></p>
<p>When set to &quot;0&quot; or &quot;no&quot;, ccecho will act as plain echo -e doing no colored output.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-echo/">echo</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>Frank Sundermeyer</b> &lt;fsundermeyer@opensuse.org&gt;</p>
<p>Developer</p>
