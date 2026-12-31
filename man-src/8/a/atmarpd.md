---
title: "atmarpd(8)"
name: "atmarpd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmarpd/"
description: "atmarpd – ATMARP demon"
---

<p>atmarpd – ATMARP demon</p> <h2>SYNOPSIS</h2>
<pre><code>atmarpd [-b] [-d] [-D directory] [-l logfile] [-m] [-n]
atmarpd -V</code></pre><h2>DESCRIPTION</h2>
<p><b>atmarpd</b> implements the ATMARP protocol as specified in RFC1577 and RFC1755. Address resolution requests are sent from the kernel (using a comparably simple protocol) to the ATMARP demon, which then performs the dialog with the network.</p>
<p><b>atmarpd</b> can operate as an ATMARP client and as an ATMARP server. If also supports the concurrent use of several IP over ATM interfaces.</p>
<p><b>atmarpd</b> is configured from the command line using the <b>atmarp</b> program. Unless debugging is enabled, the ATMARP table is written after every change to the file <b>/var/run/atmarpd.table</b> (or to a file with the same name in a different directory, if the <b>-D</b> option is used).</p>
<p>Note that <b>atmarpd</b> disables support for SVCs if signaling is not available at start time, i.e. if <b>atmsigd</b> is not running.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Run in background (i.e. in a forked child process) after initializing.</dd> 
<dt><b>-d</b></dt> 
<dd>Enables (lots of) debugging output. By default, <b>atmarpd</b> is comparably quiet.</dd> 
<dt><b>-D </b><i>dump_dir</i><b></b></dt> 
<dd>Changes the directory where <b>atmarpd</b> writes its table (<b>atmarpd.table</b>). By default, <b>/var/run</b> is used.</dd> 
<dt><b>-l </b><i>logfile</i><b></b></dt> 
<dd>Write diagnostic messages to the specified file instead of to standard error. The special name <b>syslog</b> is used to send diagnostics to the system logger.</dd> 
<dt><b>-m</b></dt> 
<dd>Enables merging of incoming calls if the address is known. An incoming connection on which no InARP reply has been received yet, but which originates from an ATM address for which an ATMARP entry already exists, is automatically added to that entry. This assumes that there is a 1:1 mapping between IP addresses and ATMARP addresses. By default, this assumption is not made, which frequently results in the setup of duplicate connections. Note that RFC1577 requires that an ATMARP server sends an InARP request on an incoming connection. Merging may therefore violate RFC1577 in this case.</dd> 
<dt><b>-n</b></dt> 
<dd>Prints addresses in numeric format only, i.e. no address to name translation is attempted.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number of <b>atmarpd</b> on standard output and exits.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/run/atmarpd.table</b></dt> 
<dd>ATMARP table</dd> 
<dt><b>/proc/atm/arp</b></dt> 
<dd>table of currently active IP over ATM VCs</dd>
</dl> <h2>BUGS</h2>
<p><b>atmarpd</b> removes ATMARP entries from the kernel table while refreshing them.</p> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;werner.almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmarp/">atmarp</a>(8), <a href="/docs/linux/man/8-atmsigd/">atmsigd</a>(8)</p>
