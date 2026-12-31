---
title: "nbdtab(5)"
name: "nbdtab"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nbdtab/"
description: "/etc/nbdtab – configuration file for nbd-client"
---

<p>/etc/nbdtab – configuration file for nbd-client</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/nbdtab</code></pre><h2>DESCRIPTION</h2>
<p>This file allows to configure predefined connections for nbd-client. It may contain multiple definitions, one per line, each of which contains four space-separated fields.</p>
<p>To connect a device specified in the nbdtab file, run <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) with the short name of that device as the sole argument. It will then look up the required information in <i>nbdtab</i>, and make the connection.</p>
<p>Fields are separated from one another by any number of space or tab characters; records are separated from one another by newline characters. The file may also contain any number of comments, which start with a '#' character and continue until the end of the line or the end of the file, whichever is first.</p> <h3>FIELDS</h3>
<p>The file contains the following fields:</p>
<dl> 
<dt>1.</dt> 
<dd>The short name of the device file. That is, it should contain the name of the device without the leading <i>/dev/</i> part; e.g., it could say <i>nbd0</i>.</dd> 
<dt>2.</dt> 
<dd>The hostname (in case of a TCP socket) or filename (in case of a unix domain socket) on which the server is listening.</dd> 
<dt>3.</dt> 
<dd>The name of the export as exported by <b>nbd-server</b>.</dd> 
<dt>4.</dt> 
<dd>Any extra options. This field is optional (no pun intended), and need not appear in a file if no options are necessary. The options recognized by <b><a href="/docs/linux/man/8-nbd-client/">nbd-client</a></b>(8) are specified below, in the section &quot;Options&quot;. Any unknown options in this field will produce a warning by <b>nbd-client</b>, unless they are prepended by an underscore ('_') character; the underscore is specifically reserved for local use, or for distribution customization.</dd>
</dl> <h3>OPTIONS</h3>
<p>Every command-line <b>nbd-client</b> option which allows to configure specific options for a particular device node has a corresponding option in the <i>nbdtab</i> file, and vice versa; where this isn't the case, that is a bug.</p>
<p>Individual options in this field should be separated from one another by the comma character.</p>
<dl> 
<dt><b>bs=</b><i>block size</i><b></b></dt> 
<dd>The block size for this export. If this option is not used, the kernel's default will be used instead. <p>Corresponds to the <b>-b</b> option on the command line.</p> </dd> 
<dt><b>cacertfile=</b><i>certificate file</i><b></b></dt> 
<dd>The CA certificate file for TLS. Corresponds to the <b>-A</b> option on the command line.</dd> 
<dt><b>certfile=</b><i>certificate file</i><b></b></dt> 
<dd>The certificate file for TLS. Corresponds to the <b>-F</b> option on the command line.</dd> 
<dt><b>conns=</b><i>number</i><b></b></dt> 
<dd>The number of connections to use for this device. Corresponds to the <b>-C</b> option on the command line; see <a href="/docs/linux/man/8-nbd-client/">nbd-client</a>(8) for more details on that option.</dd> 
<dt><b>keyfile=</b><i>key file</i><b></b></dt> 
<dd>The private key file for TLS. Corresponds to the <b>-K</b> option on the command line.</dd> 
<dt><b>no_optgo</b></dt> 
<dd>Disable the use of NBD_OPT_GO in the conversation. Corresponds to the <b>-g</b> option on the command line.</dd> 
<dt><b>persist</b></dt> 
<dd>Persist the connection, using the semantics of the <b>-p</b> command-line option.</dd> 
<dt><b>port=</b><i>port number</i><b></b></dt> 
<dd>The port on which to communicate with the <b>nbd-server</b>. Defaults to the IANA-assigned port for NBD, 10809.</dd> 
<dt><b>priority=</b><i>GnuTLS priority string</i><b> </b></dt> 
<dd>The GnuTLS priority string to use. <p>Corresponds to the <b>-y</b> option on the command line.</p> </dd> 
<dt><b>swap</b></dt> 
<dd>Optimize for swap; <b>-s</b>.</dd> 
<dt><b>timeout=</b><i>timeout</i><b></b></dt> 
<dd>The timeout. If this option is not specified, no timeout is configured. <p>Corresponds to the <b>-t</b> option on the command line.</p> </dd> 
<dt><b>tlshostname=</b><i>TLS hostname</i><b></b></dt> 
<dd>The hostname for TLS purposes; <b>-H</b></dd> 
<dt><b>unix</b></dt> 
<dd>Use a Unix Domain socket to connect to the server; <b>-u</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nbd-server (1), nbd-client (8), nbd-trdump (8)</p> <h2>AUTHOR</h2>
<p>The NBD kernel module and the NBD tools were originally written by Pavel Machek (pavel@ucw.cz)</p>
<p>The Linux kernel module is now maintained by Paul Clements (Paul.Clements@steeleye.com), while the userland tools are maintained by Wouter Verhelst (&lt;wouter@debian.org&gt;)</p>
<p>On The Hurd there is a regular translator available to perform the client side of the protocol, and the use of <b>nbd-client</b> is not required. Please see the relevant documentation for more information.</p>
<p>This manual page was written by Wouter Verhelst (&lt;wouter@debian.org&gt;). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, version 2, as published by the Free Software Foundation.</p> <h2>EXAMPLES</h2>
<p>A simple <i>nbdtab</i> file could look like this:</p>

<pre># swap space, called &quot;swapexport&quot; on the server
# optimize for swap, and try to reconnect upon disconnect.
nbd0 nbdserver.example.com swapexport swap,persist
# other export, called &quot;data&quot; on the server. No options for this one.
nbd1 nbdserver.example.com data</pre>
