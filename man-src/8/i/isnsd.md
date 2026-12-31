---
title: "isnsd(8)"
name: "isnsd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-isnsd/"
description: "isnsd – iSNS server daemon"
---

<p>isnsd – iSNS server daemon</p> <h2>SYNOPSIS</h2>
<pre><code>isnsd [-f] [-4] [-6] [-c filename] [-d debug-facility] [--dump-db] [--init]</code></pre><h2>DESCRIPTION</h2>
<p><b>Isnsd</b> implements the iSNS protocol as defined in RFC 4171. iSNS is a discovery protocol for iSCSI and iFCP.</p> <h2>OPTIONS</h2>
<p>By default, <b>isnsd</b> will take most of its settings from the configuration file <b>/etc/isns/isnsd.conf</b>, with the exception of the following options:</p>
<dl> 
<dt><b>--config</b><i> filename, </i><b>-c</b><i> filename</i></dt> 
<dd>This option overrides the default configuration file.</dd> 
<dt><b>--foreground</b>,<b>-f</b></dt> 
<dd>By default, <b>isnsd</b> will put itself into the background. By specifying this option, you can tell it to run in the foreground. Any error messages or debug output will be printed to the console rather than being sent to syslog.</dd> 
<dt><b>-4</b></dt> 
<dd>tells <b>isnsd</b> to create an IPv4 socket only. Normally, it defaults to IPv6 (which will accept both IPv4 and IPv6 connections).</dd> 
<dt><b>-6</b></dt> 
<dd>tells <b>isnsd</b> explicitly to create an IPv6 socket only. Since it defaults to IPv6 anyway, this is really a no-op.</dd> 
<dt><b>--debug</b><i> facility, </i><b>-d</b><i> facility</i></dt> 
<dd>enables debugging. Valid facilities are</dd>
</dl>

<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>socket</b></td> <td>network send/receive</td> </tr> <tr> <td style="border-right-style: solid;"><b>auth</b></td> <td>authentication and security related information</td> </tr> <tr> <td style="border-right-style: solid;"><b>message</b></td> <td>iSNS protocol layer</td> </tr> <tr> <td style="border-right-style: solid;"><b>state</b></td> <td>database state</td> </tr> <tr> <td style="border-right-style: solid;"><b>scn</b></td> <td>SCN (state change notification) messages</td> </tr> <tr> <td style="border-right-style: solid;"><b>esi</b></td> <td>ESI (entity status inquiry) messages</td> </tr> <tr> <td style="border-right-style: solid;"><b>all</b></td> <td>all of the above</td> </tr>
</table>
<dl> 
<dt><b>--dump-db</b></dt> 
<dd>This is a helper function that will read the database from the file system, and display it in human readable form. When using this option, <b>isnsd</b> will not open any sockets, and terminate immediately after display the database.</dd>
<dd>This option is intended to be used by the administrator when suspecting that the database contains bad/inconsistent information.</dd></dl>
<dl> 
<dt><b>--init</b></dt> 
<dd>This option will create the server's authentication key, and the required DSA parameters. The private key is stored in the file specified by the <b>AuthKey</b> option (usually <b>/etc/isns/auth_key</b>). The public portion of the key is written to same directory, with the suffix <b>.pub</b> appended to the key file name.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RFC 4171, <b><a href="/docs/linux/man/8-isnsadm/">isnsadm</a></b>(8), <b><a href="/docs/linux/man/8-isnsdd/">isnsdd</a></b>(8), <b><a href="/docs/linux/man/5-isns_config/">isns_config</a></b>(5).</p> <h2>AUTHORS</h2>
<p>Olaf Kirch &lt;olaf.kirch@oracle.com&gt;</p>
