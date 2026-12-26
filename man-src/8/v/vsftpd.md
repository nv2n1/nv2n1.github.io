---
title: "vsftpd(8)"
name: "vsftpd"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vsftpd/"
description: "vsftpd – Very Secure FTP Daemon"
---

<p><code>vsftpd</code> – Very Secure FTP Daemon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>vsftpd</code></td> <td>[<var>configuration file and / or options</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>vsftpd</code> is the Very Secure File Transfer Protocol Daemon. The server can be launched via a “super-server” such as inetd(8) or <a href="/docs/linux/man/8-xinetd/">xinetd</a>(8). Alternatively, vsftpd can be launched in standalone mode, in which case vsftpd itself will listen on the network. This latter mode is easier to use, and recommended. It is activated by setting listen=YES in /etc/vsftpd.conf. Direct execution of the <code>vsftpd</code> binary will then launch the FTP service ready for immediate client connections.</p> <h2>OPTIONS</h2>
<p>An optional configuration file or files may be given on the command line. These files must be owned as root if running as root. Any command line option not starting with a &quot;-&quot; character is treated as a config file that will be loaded. Note that config files are loaded in the strict order that they are encountered on the command line. If no config files are specified, the default configuration file of /etc/vsftpd.conf will be loaded, after all other command line options are processed.</p>
<p>Supported options are:</p>
<dl> 
<dt><code>-v</code></dt> 
<dd>Print the version information and exit, even if other options are encountered.</dd> 
<dt><code>-ooption=value</code></dt> 
<dd>Set a single option, value pair as per the format in the config file. Multiple -o options are supported, and they are applied in strict order relative to their appearance on the command line, including intermingling with loading of config files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>vsftpd -olisten=NO /etc/vsftpd.conf -oftpd_banner=blah</p>
<p>That example overrides vsftpd's built-in default for the &quot;listen&quot; option to be NO, but then loads /etc/vsftpd.conf which may override that setting. Finally, the &quot;ftpd_banner&quot; setting is set to &quot;blah&quot;, which overrides any default vsftpd setting and any identical setting that was in the config file.</p> <h2>FILES</h2>
<p>/etc/vsftpd.conf</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-vsftpd-conf/">vsftpd.conf</a>(5)</p>
