---

title: "callgrind_control(1)"
name: "callgrind_control"
section: "1"
letter: "c"
url: "/docs/linux/man/1-callgrind_control/"
description: "callgrind_control – observe and control programs being run by Callgrind"
---

<p> callgrind_control &#8211; observe and control programs being run by Callgrind </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>callgrind_control</code> [<i>options</i>] [<i>pid|program-name</i>&#8230;]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>callgrind_control</code></p>
<dd>controls programs being run by the Valgrind tool Callgrind. When a <code>pid/program name</code> argument is not specified, all applications currently being run by Callgrind on this system will be used for actions given by the specified option(s). The default action is to give some brief information about the applications being run by Callgrind.</dd>
<h2>OPTIONS</h2>
<p> <code>-h --help</code></p>
<dl>
<dd> Show a short description, usage, and summary of options.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Show version of callgrind_control.</dd></dl>
<p> <code>-l --long</code></p>
<dl>
<dd> Show also the working directory, in addition to the brief information given by default.</dd></dl>
<p> <code>-s --stat</code></p>
<dl>
<dd> Show statistics information about active Callgrind runs.</dd></dl>
<p> <code>-b --back</code></p>
<dl>
<dd> Show stack/back traces of each thread in active Callgrind runs. For each active function in the stack trace, also the number of invocations since program start (or last dump) is shown. This option can be combined with -e to show inclusive cost of active functions.</dd></dl>
<p> <code>-e [A,B,&#8230;] </code> (default: all)</p>
<dl>
<dd> Show the current per-thread, exclusive cost values of event counters. If no explicit event names are given, figures for all event types which are collected in the given Callgrind run are shown. Otherwise, only figures for event types A, B, &#8230; are shown. If this option is combined with -b, inclusive cost for the functions of each active stack frame is provided, too.</dd></dl>
<p> <code>--dump[=&lt;desc&gt;] </code> (default: no description)</p>
<dl>
<dd> Request the dumping of profile information. Optionally, a description can be specified which is written into the dump as part of the information giving the reason which triggered the dump action. This can be used to distinguish multiple dumps.</dd></dl>
<p> <code>-z --zero</code></p>
<dl>
<dd> Zero all event counters.</dd></dl>
<p> <code>-k --kill</code></p>
<dl>
<dd> Force a Callgrind run to be terminated.</dd></dl>
<p> <code>--instr=&lt;on|off&gt;</code></p>
<dl>
<dd> Switch instrumentation mode on or off. If a Callgrind run has instrumentation disabled, no simulation is done and no events are counted. This is useful to skip uninteresting program parts, as there is much less slowdown (same as with the Valgrind tool &quot;none&quot;). See also the Callgrind option <code>--instr-atstart</code>.</dd></dl>
<p> <code>--vgdb-prefix=&lt;prefix&gt;</code></p>
<dl>
<dd> Specify the vgdb prefix to use by callgrind_control. callgrind_control internally uses vgdb to find and control the active Callgrind runs. If the <code>--vgdb-prefix</code> option was used for launching valgrind, then the same option must be given to callgrind_control.</dd></dl>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or <a rel="nofollow" href="http://www.valgrind.org/docs/manual/index.html.">http://www.valgrind.org/docs/manual/index.html.</a></p>
<h2>AUTHOR</h2>
<p> Josef Weidendorfer &lt;Josef.Weidendorfer [at] gmx.de&gt;. </p>
