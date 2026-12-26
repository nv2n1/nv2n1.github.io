---
title: "tinyproxy(8)"
name: "tinyproxy"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tinyproxy/"
description: "tinyproxy – A light-weight HTTP proxy daemon"
---

<p>tinyproxy – A light-weight HTTP proxy daemon</p> <h2>SYNOPSIS</h2>
<pre><code>tinyproxy [-vdch]</code></pre><h2>DESCRIPTION</h2>
<p><b>tinyproxy</b> is a light-weight HTTP proxy daemon designed to consume a minimum amount of system resources. It listens on a given TCP port and handles HTTP proxy requests. Designed from the ground up to be fast and yet small, it is an ideal solution for use cases such as embedded deployments where a full featured HTTP proxy is required, but the system resources for a larger proxy are unavailable.</p> <h2>OPTIONS</h2>
<p><b>tinyproxy</b> accepts the following options:</p>
<dl> 
<dt><b>-c &lt;config-file</b>&gt;</dt> 
<dd>Use an alternate configuration file.</dd> 
<dt><b>-d</b></dt> 
<dd>Don't daemonize and stay in the foreground. Useful for debugging purposes.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a short help screen of command line arguments and exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>SIGNALS</h2>
<p>In addition to command-line options, there are also several signals that can be sent to <b>tinyproxy</b> while it is running to generate debugging information and to force certain events.</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Force Tinyproxy to do a garbage collection on the current connections linked list. This is usually done automatically after a certain number of connections have been handled. (Daemon mode only)</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>Force reload of config file and filter list. This is handy to update the configuration if Tinyproxy is running in foreground without dropping active connections.</dd>
</dl> <h2>TEMPLATE FILES</h2>
<p>There are two occasions when Tinyproxy delivers HTML pages to the client on it's own right:</p>
<ul> <li>When an error occurred, a corresponding error page is returned.</li> <li>When a request for the stathost is made, a page summarizing the connection statistics is returned. (See STATHOST below.)</li>
</ul>
<p>The layout of both error pages and the statistics page can be controlled via configurable HTML template files that are plain HTML files that additionally understand a few template variables.</p> <h2>TEMPLATE VARIABLES</h2>
<p>There are several standard HTML variables that are available in every template file:</p>
<dl> 
<dt><b>request</b></dt> 
<dd>The full HTTP request line.</dd> 
<dt><b>cause</b></dt> 
<dd>The abbreviated cause of the error condition.</dd> 
<dt><b>clientip</b></dt> 
<dd>The IP address of the client making the request.</dd> 
<dt><b>clienthost</b></dt> 
<dd>The hostname of the client making the request.</dd> 
<dt><b>version</b></dt> 
<dd>The version of Tinyproxy.</dd> 
<dt><b>package</b></dt> 
<dd>The package name. Presently, resolves to 'tinyproxy'.</dd> 
<dt><b>date</b></dt> 
<dd>The current date/time in HTTP format.</dd>
</dl>
<p>In addition, almost all templates support:</p>
<dl> 
<dt><b>detail</b></dt> 
<dd>A detailed, plain English explanation of the error and possible causes.</dd>
</dl>
<p>When Tinyproxy finds a variable name enclosed in braces, e.g. &quot;{request}&quot;, then this is replaced by the value of the corresponding variable before delivery of the page.</p> <h2>STATHOST</h2>
<p>Tinyproxy returns a HTML page with connection statistics when it receives a HTTP request for a certain host -- the stathost. The stathost name defaults to `tinyproxy.stats` and can be changed at runtime to any name or IP address with the configuration variable `StatHost`.</p>
<p>The stat file template can be changed at runtime through the configuration variable `StatFile`.</p> <h2>FILES</h2>
<p><i>/etc/tinyproxy/tinyproxy.conf</i></p>
<p><i>/run/tinyproxy/tinyproxy.pid</i></p>
<p><i>/var/log/tinyproxy/tinyproxy.log</i></p> <h2>BUGS</h2>
<p>To report bugs in Tinyproxy, please visit &lt;https://tinyproxy.github.io/&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-tinyproxy-conf/">tinyproxy.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>This manpage was written by the Tinyproxy project team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2020 the Tinyproxy authors.</p>
<p>This program is distributed under the terms of the GNU General Public License version 2 or above. See the COPYING file for additional information.</p>
