---
title: "knotd(8)"
name: "knotd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-knotd/"
description: "knotd – Knot DNS server daemon"
---

<p>knotd – Knot DNS server daemon</p> <h2>SYNOPSIS</h2>
<pre><code>knotd [config_option] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Knot DNS is a high-performance authoritative DNS server. The <i>knotd</i> program is the DNS server daemon.</p> <h3>Config options</h3> <dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Use a textual configuration file (default is <b>/usr/local/etc/knot/knot.conf</b>).</dd> 
<dt><b>-C</b>, <b>--confdb</b> <i>directory</i></dt> 
<dd>Use a binary configuration database directory (default is <b>/usr/local/var/lib/knot/confdb</b>). The default configuration database, if exists, has a preference to the default configuration file.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-m</b>, <b>--max-conf-size</b> <i>MiB</i></dt> 
<dd>Set maximum size of the configuration database (default is 500 MiB, maximum 10000 MiB).</dd> 
<dt><b>-s</b>, <b>--socket</b> <i>path</i></dt> 
<dd>Use a remote control UNIX socket path (default is <b>/usr/local/var/run/knot/knot.sock</b>).</dd> 
<dt><b>-d</b>, <b>--daemonize</b> [<i>directory</i>]</dt> 
<dd>Run the server as a daemon. New root directory may be specified (default is <b>/</b>).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable debug output.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h3>Signals</h3>
<p>The <i>knotd</i> process handles the following signals:</p> <ul> <li>SIGINT – Stop the process.</li> <li>SIGHUP – Reload the server configuration and reopen configured log files.</li> <li>SIGUSR1 – Reload all configured zones (not recommended with catalog zones).</li>
</ul><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-knot-conf/">knot.conf</a>(5)</b>, <b><a href="/docs/linux/man/8-knotc/">knotc</a>(8)</b>, <b>keymgr(8)</b>, <b>kjournalprint(8)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
