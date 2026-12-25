---
title: "cupsd(8)"
name: "cupsd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cupsd/"
description: "cupsd – cups scheduler"
---

<p>cupsd – cups scheduler</p> <h2>SYNOPSIS</h2>
<pre><code>cupsd [ -c cupsd.conf ] [ -f ] [
    -F ] [ -h ] [ -l ] [ -s cups-files.conf ]
    [ -t ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cupsd</b> is the scheduler for CUPS. It implements a printing system based upon the Internet Printing Protocol, version 2.1, and supports most of the requirements for IPP Everywhere. If no options are specified on the command-line then the default configuration file <i>/etc/cups/cupsd.conf</i> will be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b><i> cupsd.conf</i></dt> 
<dd>Uses the named cupsd.conf configuration file.</dd> 
<dt><b>-f</b></dt> 
<dd>Run <b>cupsd</b> in the foreground; the default is to run in the background as a &quot;daemon&quot;.</dd> 
<dt><b>-F</b></dt> 
<dd>Run <b>cupsd</b> in the foreground but detach the process from the controlling terminal and current directory. This is useful for running <b>cupsd</b> from <b><a href="/docs/linux/man/8-init/">init</a></b>(8).</dd> 
<dt><b>-h</b></dt> 
<dd>Shows the program usage.</dd> 
<dt><b>-l</b></dt> 
<dd>This option is passed to <b>cupsd</b> when it is run from <b>launchd</b>(8) or <b>systemd</b>(8).</dd> 
<dt><b>-s</b><i> cups-files.conf</i></dt> 
<dd>Uses the named cups-files.conf configuration file.</dd> 
<dt><b>-t</b></dt> 
<dd>Test the configuration file for syntax errors.</dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/cups/classes.conf</i>
<i>/etc/cups/cups-files.conf</i>
<i>/etc/cups/cupsd.conf</i>
<i>/usr/share/cups/mime/mime.convs</i>
<i>/usr/share/cups/mime/mime.types</i>
<i>/etc/cups/printers.conf</i>
<i>/etc/cups/subscriptions.conf</i></pre> <h2>CONFORMING TO</h2>
<p><b>cupsd</b> implements all of the required IPP/2.1 attributes and operations. It also implements several CUPS-specific administrative operations.</p> <h2>EXAMPLES</h2>
<p>Run <b>cupsd</b> in the background with the default configuration file:</p>
<pre>    cupsd
</pre>
<p>Test a configuration file called <i>test.conf</i>:</p>
<pre>    cupsd -t -c test.conf
</pre>
<p>Run <b>cupsd</b> in the foreground with a test configuration file called <i>test.conf</i>:</p>
<pre>    cupsd -f -c test.conf
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-backend/">backend</a></b>(7), <b>classes.conf</b>(5), <b><a href="/docs/linux/man/1-cups/">cups</a></b>(1), <b>cups-files.conf</b>(5), <b><a href="/docs/linux/man/8-cups-lpd/">cups-lpd</a></b>(8), <b>cupsd.conf</b>(5), <b><a href="/docs/linux/man/8-cupsd-helper/">cupsd-helper</a></b>(8), <b><a href="/docs/linux/man/8-cupsd-logs/">cupsd-logs</a></b>(8), <b><a href="/docs/linux/man/7-filter/">filter</a></b>(7), <b>launchd</b>(8), <b>mime.convs</b>(5), <b>mime.types</b>(5), <b>printers.conf</b>(5), <b>systemd</b>(8), CUPS Online Help (http://localhost:631/help)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
