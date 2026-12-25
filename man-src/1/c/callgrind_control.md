---

title: "callgrind_control(1)"
name: "callgrind_control"
section: "1"
letter: "c"
url: "/docs/linux/man/1-callgrind_control/"
description: "callgrind_control – observe and control programs being run by Callgrind"
---

<p>callgrind_control – observe and control programs being run by Callgrind</p> <h2>SYNOPSIS</h2>
<pre><code>callgrind_control [options]
    [pid|program-name...]</code></pre><h2>DESCRIPTION</h2>
<p><b>callgrind_control</b> controls programs being run by the Valgrind tool Callgrind. When a <b>pid/program name</b> argument is not specified, all applications currently being run by Callgrind on this system will be used for actions given by the specified option(s). The default action is to give some brief information about the applications being run by Callgrind.</p> <h2>OPTIONS</h2>
<p><b>-h --help</b></p>
<p>Show a short description, usage, and summary of options.</p>
<p><b>--version</b></p>
<p>Show version of callgrind_control.</p>
<p><b>-l --long</b></p>
<p>Show also the working directory, in addition to the brief information given by default.</p>
<p><b>-s --stat</b></p>
<p>Show statistics information about active Callgrind runs.</p>
<p><b>-b --back</b></p>
<p>Show stack/back traces of each thread in active Callgrind runs. For each active function in the stack trace, also the number of invocations since program start (or last dump) is shown. This option can be combined with -e to show inclusive cost of active functions.</p>
<p><b>-e [A,B,...] </b> (default: all)</p>
<p>Show the current per-thread, exclusive cost values of event counters. If no explicit event names are given, figures for all event types which are collected in the given Callgrind run are shown. Otherwise, only figures for event types A, B, ... are shown. If this option is combined with -b, inclusive cost for the functions of each active stack frame is provided, too.</p>
<p><b>--dump[=&lt;desc&gt;] </b> (default: no description)</p>
<p>Request the dumping of profile information. Optionally, a description can be specified which is written into the dump as part of the information giving the reason which triggered the dump action. This can be used to distinguish multiple dumps.</p>
<p><b>-z --zero</b></p>
<p>Zero all event counters.</p>
<p><b>-k --kill</b></p>
<p>Force a Callgrind run to be terminated.</p>
<p><b>--instr=&lt;on|off&gt;</b></p>
<p>Switch instrumentation mode on or off. If a Callgrind run has instrumentation disabled, no simulation is done and no events are counted. This is useful to skip uninteresting program parts, as there is much less slowdown (same as with the Valgrind tool &quot;none&quot;). See also the Callgrind option <b>--instr-atstart</b>.</p>
<p><b>--vgdb-prefix=&lt;prefix&gt;</b></p>
<p>Specify the vgdb prefix to use by callgrind_control. callgrind_control internally uses vgdb to find and control the active Callgrind runs. If the <b>--vgdb-prefix</b> option was used for launching valgrind, then the same option must be given to callgrind_control.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Josef Weidendorfer &lt;Josef.Weidendorfer@gmx.de&gt;.</p>
