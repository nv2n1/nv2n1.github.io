---

title: "papi_command_line(1)"
name: "papi_command_line"
section: "1"
letter: "p"
url: "/docs/linux/man/1-papi_command_line/"
description: "papi_command_line – executes PAPI preset or native events from the command line."
---

<p>papi_command_line – executes PAPI preset or native events from the command line.</p> <h2>Synopsis</h2>
<pre><code>papi_command_line &lt; event &gt; &lt; event &gt; ...</code></pre><h2>Description</h2>
<p>papi_command_line is a PAPI utility program that adds named events from the command line to a PAPI EventSet and does some work with that EventSet. This serves as a handy way to see if events can be counted together, and if they give reasonable results for known work.</p> <h2>Options</h2>
<ul> <li>-u Display output values as unsigned integers</li> <li>-x Display output values as hexadecimal</li> <li>-h Display help information about this utility.</li>
</ul> <h2>Bugs</h2>
<p>There are no known bugs in this utility. If you find a bug, it should be reported to the PAPI Mailing List at ptools-perfapi@icl.utk.edu.</p>
