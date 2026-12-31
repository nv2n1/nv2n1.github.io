---

title: "pmsignal(1)"
name: "pmsignal"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmsignal/"
description: "pmsignal – send a signal to one or more processes"
---

<p><b>pmsignal</b> - send a signal to one or more processes</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_BINADM_DIR/pmsignal [-alnp] [-s signal] [PID ...|name ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmsignal</b> provides a cross-platform event signalling mechanism for use with tools from the Performance Co-Pilot toolkit. It can be used to send a named <i>signal</i> (only HUP, USR1, TERM, and KILL are accepted) to one or more processes.</p>
<p>The processes are specified directly using PIDs or as program names (with either the <b>-a</b> or <b>-p</b> options). In the <b>all</b> case, the set of all running processes is searched for a <b><a href="/docs/linux/man/1-basename/">basename</a></b>(1) match on <i>name</i>. In the <b>program</b> case, process identifiers are extracted from files in the $PCP_RUN_DIR directory where file names are matched on <i>name</i>.pid.</p>
<p>The <b>-n</b> option reports the list of process identifiers that would have been signalled, but no signals are actually sent.</p>
<p>If a <i>signal</i> is not specified, then the TERM signal will be sent. The list of supported signals is reported when using the <b>-l</b> option.</p>
<p>On Linux and UNIX platforms, <i>pmsignal</i> is a simple wrapper around the <i><a href="/docs/linux/man/1-kill/">kill</a></i>(1) command. On Windows, the is no direct equivalent to this mechanism, and so an alternate mechanism has been implemented - this is only honoured by PCP tools, however, not all Windows utilities.</p> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Send signal to all named processes.</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>List supported signals.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>List processes that would be affected.</dd> 
<dt><b>-p</b>, <b>--program</b></dt> 
<dd>Extract programs from PCP runtime PID files.</dd> 
<dt><b>-s</b> <i>signal</i>, <b>--signal</b>=<i>signal</i></dt> 
<dd>Specify the signal to send, one of: HUP, USR1, TERM, KILL.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-basename/">basename</a></b>(1), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
