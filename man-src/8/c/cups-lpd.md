---
title: "cups-lpd(8)"
name: "cups-lpd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cups-lpd/"
description: "cups-lpd – receive print jobs and report printer status to lpd clients (deprecated)"
---

<p>cups-lpd – receive print jobs and report printer status to lpd clients (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>cups-lpd [ -h hostname[:port] ]
    [ -n ] [ -o option=value ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cups-lpd</b> is the CUPS Line Printer Daemon (&quot;LPD&quot;) mini-server that supports legacy client systems that use the LPD protocol. <b>cups-lpd</b> does not act as a standalone network daemon but instead operates using any of the Internet &quot;super-servers&quot; such as <b>inetd</b>(8), <b>launchd</b>(8), and <b>systemd</b>(8).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h </b><i>hostname</i>[<b>:</b><i>port</i>]</dt> 
<dd>Sets the CUPS server (and port) to use.</dd> 
<dt><b>-n</b></dt> 
<dd>Disables reverse address lookups; normally <b>cups-lpd</b> will try to discover the hostname of the client via a reverse DNS lookup.</dd> 
<dt><b>-o </b><i>name=value</i></dt> 
<dd>Inserts options for all print queues. Most often this is used to disable the &quot;l&quot; filter so that remote print jobs are filtered as needed for printing; the <b>inetd</b>(8) example below sets the &quot;document-format&quot; option to &quot;application/octet-stream&quot; which forces autodetection of the print file format.</dd>
</dl> <h2>CONFORMING TO</h2>
<p><b>cups-lpd</b> does not enforce the restricted source port number specified in RFC 1179, as using restricted ports does not prevent users from submitting print jobs. While this behavior is different than standard Berkeley LPD implementations, it should not affect normal client operations.</p>
<p>The output of the status requests follows RFC 2569, Mapping between LPD and IPP Protocols. Since many LPD implementations stray from this definition, remote status reporting to LPD clients may be unreliable.</p> <h2>ERRORS</h2>
<p>Errors are sent to the system log.</p> <h2>FILES</h2>
<pre><i>/etc/inetd.conf</i>
<i>/etc/xinetd.d/cups-lpd</i>
<i>/System/Library/LaunchDaemons/org.cups.cups-lpd.plist</i></pre> <h2>NOTES</h2>
<p>The <b>cups-lpd</b> program is deprecated and will no longer be supported in a future feature release of CUPS.</p> <h3>PERFORMANCE</h3>
<p><b>cups-lpd</b> performs well with small numbers of clients and printers. However, since a new process is created for each connection and since each process must query the printing system before each job submission, it does not scale to larger configurations. We highly recommend that large configurations use the native IPP support provided by CUPS instead.</p> <h3>SECURITY</h3>
<p><b>cups-lpd</b> currently does not perform any access control based on the settings in <i>cupsd.conf(5)</i> or in the <i>hosts.allow(5)</i> or <i>hosts.deny(5)</i> files used by TCP wrappers. Therefore, running <b>cups-lpd</b> on your server will allow any computer on your network (and perhaps the entire Internet) to print to your server.</p>
<p>While <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8) has built-in access control support, you should use the TCP wrappers package with <b>inetd</b>(8) to limit access to only those computers that should be able to print through your server.</p>
<p><b>cups-lpd</b> is not enabled by the standard CUPS distribution. Please consult with your operating system vendor to determine whether it is enabled by default on your system.</p> <h2>EXAMPLE</h2>
<p>If you are using <b>inetd</b>(8), add the following line to the <i>inetd.conf</i> file to enable the <b>cups-lpd</b> mini-server:</p>
<pre>    printer stream tcp nowait lp /usr/lib/cups/daemon/cups-lpd cups-lpd \
        -o document-format=application/octet-stream
</pre>
<p>CUPS includes configuration files for <b>launchd</b>(8), <b>systemd</b>(8), and <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8). Simply enable the <b>cups-lpd</b> service using the corresponding control program.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b><a href="/docs/linux/man/8-cupsd/">cupsd</a></b>(8), <b>inetd</b>(8), <b>launchd</b>(8), <b><a href="/docs/linux/man/8-xinetd/">xinetd</a></b>(8), CUPS Online Help (http://localhost:631/help), RFC 2569</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
