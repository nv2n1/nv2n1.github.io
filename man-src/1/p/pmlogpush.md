---
title: "pmlogpush(1)"
name: "pmlogpush"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmlogpush/"
description: "pmlogpush – push an archive to a remote pmproxy server"
---

<p><b>pmlogpush</b> - push an archive to a remote pmproxy server</p> <h2>SYNOPSIS</h2>
<pre><code>pmlogpush [-vV?] [-D debug] [-h host] [-p port] [-s unix] [-Z timezone] archive</code></pre><h2>DESCRIPTION</h2>
<p><b>pmlogpush</b> sends the contents of a Performance Co-Pilot (PCP) archive to a HTTP server (typically to a remote <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1) daemon) using the logger API subset within the <b>PMWEBAPI</b>(5). The <i>archive</i> must have been previously created using <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>This archive should be complete and finished (not actively being written to). Comparable functionality is available directly from <b>pmlogger</b> via the HTTP-prefixed archive name syntax, which pushes archives remotely while they are actively being written.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-h</b> <i>hostname</i>, <b>--host</b>=<i>hostname</i></dt> 
<dd>The <i>hostname</i> for the remote <b>pmproxy</b> server to receive the given PCP <i>archive</i>.</dd> 
<dt><b>-p</b> <i>port</i>, <b>--port</b>=<i>port</i></dt> 
<dd>Internet socket <i>port</i> number where the remote <b>pmproxy</b> server is listening, waiting to receive the given PCP <i>archive</i>. The default port is 44322.</dd> 
<dt><b>-s</b> <i>path</i>, <b>--unix</b>=<i>path</i></dt> 
<dd>Unix domain socket <i>path</i> where a local <b>pmproxy</b> server is listening (locally), waiting to receive the given PCP <i>archive</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the diagnostic information reported as <b>pmlogpush</b> runs.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_LOG_DIR/pmproxy/&lt;hostname&gt;</i></dt> 
<dd>Default directory for pushed PCP archives created (remotely) by the receving <b>pmproxy</b> server. The <i>hostname</i> is extracted from the given <i>archive</i>, as is the recording start time - together these properties are used to name the pushed archive on the receiving end (i.e. by the <b>pmproxy</b> server).</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning. The <i>http</i> debugging option is of particular interest for this utility.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/3-pmwebapi/">PMWEBAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
