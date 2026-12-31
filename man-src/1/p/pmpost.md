---

title: "pmpost(1)"
name: "pmpost"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmpost/"
description: "pmpost – append messages to the Performance Co-Pilot notice board"
---

<p><b>pmpost</b> - append messages to the Performance Co-Pilot notice board</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmpost [-D debug] message</code></pre><h2>DESCRIPTION</h2>
<p><b>pmpost</b> will append the text <i>message</i> to the end of the Performance Co-Pilot (PCP) notice board file (<b>$PCP_LOG_DIR/NOTICES</b>) in an atomic manner that guards against corruption of the notice board file by concurrent invocations of <b>pmpost</b>.</p>
<p>The PCP notice board is intended to be a persistent store and clearing house for important messages relating to the operation of the PCP and the notification of performance alerts from <b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1) when other notification options are either unavailable or unsuitable.</p>
<p>Before being written, messages are prefixed by the current time, and when the current day is different to the last time the notice board file was written, <b>pmpost</b> will prepend the message with the full date.</p>
<p>If the notice board file does not exist, <b>pmpost</b> will create it. <b>pmpost</b> would usually run from long-running PCP daemons executing under the (typically unprivileged) <b>$PCP_USER</b> and <b>$PCP_GROUP</b> accounts. The file should be owned and writable by the <b>$PCP_USER</b> user, and readable by others.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_LOG_DIR/NOTICES</i></dt> 
<dd>the PCP notice board file</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>The file <b>/etc/pcp.conf</b> contains the local values for PCP_ variables.</p> <h2>UNIX SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-logger/">logger</a></b>(1).</p> <h2>WINDOWS SEE ALSO</h2>
<p><b>pcp-eventlog</b>(1).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmie/">pmie</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
