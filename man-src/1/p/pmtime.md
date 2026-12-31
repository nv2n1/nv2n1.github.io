---

title: "pmtime(1)"
name: "pmtime"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmtime/"
description: "pmtime – time control server for Performance Co-Pilot"
---

<p><b>pmtime</b> - time control server for Performance Co-Pilot</p> <h2>SYNOPSIS</h2>
<pre><code>pmtime [-D debug] [-V?] [-p port]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmtime</b> is a graphical user interface for performance monitoring applications using the PCP infrastructure and requiring interactive time control.</p>
<p><b>pmtime</b> is not normally invoked directly by users. Rather, it is more typical for it to be started by client applications (e.g. <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>pmstat</b>(1) or <b>pmval</b>(1)).</p>
<p>There are two modes of interacting with a <b>pmtime</b> process - live host mode, and historical archive mode. In archive mode the window presents time controls suitable for manipulating the archive position, allowing full VCR control to move forwards and backwards in time at configurable rates and intervals. In live mode the <b>pmtime</b> window contains the simpler time controls suitable for live monitoring.</p>
<p>Note that the <b>pmtime</b> window is only made visible when explicitly requested. Multiple client applications can be connected to a single <b>pmtime</b> server - when the final client application exits, <b>pmtime</b> will also exit.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-p</b> <i>port</i>, <b>--guiport</b>=<i>port</i></dt> 
<dd><i>port</i> is the port number which <b>pmtime</b> will use for communication with its clients (monitoring applications).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>When a port number is not explicitly requested on the command line via the <b>-p</b> option, the environment variable <i>PMTIME_PORT</i> can be set to specify the port number from which available-port probing will commence when <b>pmtime</b> is searching for a port number to use.</p>
<p>The default starting port number is <b>43334</b>.</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmtime</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>enable internal diagnostics that report all <b>pmtime</b> events, e.g. setting timezone, state changes, interval changes, timescale changes, etc.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b>pmstat</b>(1) and <b>pmval</b>(1).</p>
