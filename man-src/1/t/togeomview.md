---
title: "togeomview(1)"
name: "togeomview"
section: "1"
letter: "t"
url: "/docs/linux/man/1-togeomview/"
description: "togeomview – send commands or OOGL objects to geomview"
---

<p>togeomview – send commands or OOGL objects to geomview</p> <h2>SYNOPSIS</h2>
<pre><code>togeomview [-c] [-g] [pipename [program args ...]]</code></pre><h2>DESCRIPTION</h2>
<p><b>togeomview</b> sends a stream of geomview commands, or OOGL-format geometric data, to a cooperating copy of geomview. If geomview is not running, it is automatically started. ('geomview' must be on the $PATH of the user running 'togeomview' in order for this to work.)</p>
<p>Typical usage is: <br/>
</p>
<pre><i>someprogram</i> | <b>togeomview</b>    (to send commands) or
<i>someprogram-generating-OOGL-data</i> | <b>togeomview -g</b>  (to send geometry) </pre><p><br/>
i.e. a program pipes geometric data into ``<b>togeomview</b>''; the data is displayed by a copy of geomview run with the <b>-M</b> option and a name matching the one given to <b>togeomview</b>.</p><p><b>Togeomview</b> uses a named pipe in the directory <b>/tmp/geomview</b> to communicate with geomview. If unspecified, the pipe's default name is &quot;OOGL&quot;. When sending geometry (<b>-g</b>), a geomview object with the same name as the pipe appears in geomview's object browser.</p>
<p>By default, when no suitable copy of geomview is running, <b>togeomview</b> invokes &quot;geomview&quot; with arguments specifying the appropriate named pipe. A different command may be specified as in:</p>
<p>togeomview OOGL gv -wpos 300x300 -c <i>my_startup_script</i></p>
<p>which communicates through a pipe named OOGL, and (if necessary) invokes the given gv command. The pipe name is <i>required</i> if a command is specified.</p>
<p>After togeomview has created it, the named pipe may be written as an ordinary file. For example, one could use</p>
<p><b>togeomview</b> <i>pipename</i> &lt; /dev/null</p>
<p>to invoke a listening copy of geomview, and then run a program which simply wrote to /tmp/geomview/<i>pipename</i>.</p> <h2>FILES</h2>
<p>/tmp/geomview</p> <h2>BUGS</h2>
<p>The pipe-based communications scheme imposes several restrictions.</p>
<p>If no copy of <b>geomview</b> is reading from the pipe, or if geomview gets far enough behind, a program writing data to ``<b>togeomview</b>'' will be forced to block after sending a few kilobytes.</p>
<p>Because of the buffering in the pipe, the sender may be substantially ahead of the geomview display.</p>
<p>If geomview exits, the sending program receives a write-on-broken-pipe (<b>SIGPIPE</b>) signal, which will kill it unless measures are taken to catch or ignore that signal.</p>
<p>Only one copy of geomview can read from a given pipe at a time. If a second copy attempts to read from it, both will probably fail. It's fine to have multiple copies of geomview reading from different pipes.</p>
<p>Note that <b>togeomview</b> will invoke geomview if no extant copy is listening to the relevant pipe; it can't connect to an existing copy of geomview started by other means.</p> <h2>SEE ALSO</h2>
<p>geomview(1), oogl(5)</p>
