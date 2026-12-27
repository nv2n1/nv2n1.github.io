---
title: "pid(3)"
name: "pid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pid/"
description: "pid – Retrieve process identifiers"
---

<p>pid – Retrieve process identifiers</p> <h2>SYNOPSIS</h2>
<p>pid ?fileId?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>If the <i>fileId</i> argument is given then it should normally refer to a process pipeline created with the <b>open</b> command. In this case the <b>pid</b> command will return a list whose elements are the process identifiers of all the processes in the pipeline, in order. The list will be empty if <i>fileId</i> refers to an open file that is not a process pipeline. If no <i>fileId</i> argument is given then <b>pid</b> returns the process identifier of the current process. All process identifiers are returned as decimal strings.</p> <h2>EXAMPLE</h2>
<p>Print process information about the processes in a pipeline using the SysV <b>ps</b> program before reading the output of that pipeline:</p>
 <pre>set pipeline [open &quot;| zcat somefile.gz | grep foobar | sort -u&quot;]
# Print process information
exec ps -fp [<b>pid</b> $pipeline] &gt;@stdout
# Print a separator and then the output of the pipeline
puts [string repeat - 70]
puts [read $pipeline]
close $pipeline</pre>  <h2>SEE ALSO</h2>
<p>exec(3tcl), open(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>file, pipeline, process identifier</p>
