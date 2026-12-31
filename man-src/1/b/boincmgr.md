---

title: "boincmgr(1)"
name: "boincmgr"
section: "1"
letter: "b"
url: "/docs/linux/man/1-boincmgr/"
description: "boincmgr – The graphical BOINC manager for the client."
---

<p>boincmgr – The graphical BOINC manager for the client.</p> <h2>SYNOPSIS</h2>
<pre><code>boincmgr
[--verbose] [-a] [-e client_dir] [-d data_dir] [-n hostname] [-g port] [-p passwd] [-b BOINC_ARGS] [-i] [-c] [-m]
boincmgr
[-h | --help]</code></pre><h2>DESCRIPTION</h2>
<p>The BOINC manager (<b>boincmgr</b>) is a graphical controlling and monitoring utility for the BOINC client (<b><a href="/docs/linux/man/1-boinc/">boinc</a></b>(1)). It communicates with a running client using port 31416 over TCP/IP. It can only connect to one client at a time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show all options.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Generate verbose log messages.</dd> 
<dt><b>-a</b>, <b>--autostart</b></dt> 
<dd>Tells the BOINC Manager that it was started by the operating system automatically. Use this if the Manager is started at login time.</dd> 
<dt><b>-e</b> <i>client_dir</i>, <b>--clientdir=</b><i>client_dir</i></dt> 
<dd>Directory containing the <i>locale</i> directory containing the Manager localisation files.</dd> 
<dt><b>-d</b> <i>data_dir</i>, <b>--datadir=</b><i>data_dir</i></dt> 
<dd>Directory containing the configuration files .</dd> 
<dt><b>-n</b> <i>hostname</i>, <b>--namehost=</b><i>hostname</i></dt> 
<dd>Hostname or IP address of client to which the manager should connect to.</dd> 
<dt><b>-g</b> <i>port</i>, <b>--gui_rpc_port=</b><i>port</i></dt> 
<dd>RPC port number used to communicate with the client. Has to be the same value as on the client (see <b><a href="/docs/linux/man/1-boinc/">boinc</a></b>(1)).</dd> 
<dt><b>-p</b> <i>passwd</i>, <b>--password=</b><i>passwd</i></dt> 
<dd>Use <i>passwd</i> as password for RPC authentication. If the current working directory contains a file <i>gui_rpc_auth.cfg</i>, <b>boincmgr</b> will read the password from this file.</dd> 
<dt><b>-b</b> <i>BOINC_ARGS</i>, <b>--boincargs=</b><i>BOINC_ARGS</i></dt> 
<dd>Startup the BOINC client with these optional arguments if necessary.</dd> 
<dt><b>-i</b>, <b>--insecure</b></dt> 
<dd>Disable BOINC security users and permissions.</dd> 
<dt><b>-c</b>, <b>--checkskins</b></dt> 
<dd>Set skin debugging mode to enable skin manager error messages.</dd> 
<dt><b>-m</b>, <b>--multiple</b></dt> 
<dd>Allow multiple instances of BOINC manager on this host.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-boinc/">boinc</a></b>(1), <b><a href="/docs/linux/man/1-boinccmd/">boinccmd</a></b>(1)</p>
<p> <br/> ⟨https://boinc.berkeley.edu/wiki/The_BOINC_Manager⟩</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007-2020 University of California.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.2 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts.</p>
