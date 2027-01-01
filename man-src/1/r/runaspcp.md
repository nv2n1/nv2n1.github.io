---
title: "runaspcp(1)"
name: "runaspcp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runaspcp/"
description: "runaspcp – execute a shell command as the user ``pcp''"
---

<p><b>runaspcp</b> - execute a shell command as the user ``pcp''</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/runaspcp [-D debug] [-s shell] command</code></pre><h2>DESCRIPTION</h2>
<p><b>runaspcp</b> runs the single argument <i>command</i> as the user <b>$PCP_USER</b> and group <b>$PCP_GROUP</b> (both from <i>/etc/pcp.conf</i>).</p>
<p>The <i>command</i> is run by <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1) by default, else <i>shell</i> from the <b>-s</b> (or <b>--shell)</b> command line argument.</p>
<p>Normally <b>runaspcp</b> is used from the PCP ``init'' scripts that are launched as ``root'' but need to downgrade their privileges when running some PCP daemons as the ``pcp'' user.</p>
<p>The <b>-?</b>, <b>--help</b> option displays a usage message.</p> <h2>DIAGNOSTICS</h2>
<p>The exit status is 1 if <b>runaspcp</b> cannot change user or group, or cannot execute the shell, else the exit status of <i>command</i>.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>runaspcp</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>verbose diagnostics</td> </tr>
</table>
