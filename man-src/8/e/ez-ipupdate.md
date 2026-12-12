---
title: "ez-ipupdate(8)"
name: "ez-ipupdate"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ez-ipupdate/"
description: "ez-ipupdate – dynamic DNS client"
---

<p>ez-ipupdate &#8211; dynamic DNS client</p>
<h2>Synopsis</h2>
<p><code>ez-ipupdate</code> [<i>options</i>]</p>
<h2>Description</h2>
<p>This manual page documents briefly the <code>ez-ipupdate</code> dynamic DNS client. </p>
<h2>Options</h2>
<p><code>ez-ipupdate</code> follows the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;).</p>
<dl>
<dt><code>-a</code>, <code>--address</code> &lt;ip address&gt;</dt>
<dd>string to send as your ip address</dd>
<dt><code>-b</code>, <code>--cache-file</code> &lt;file&gt;</dt>
<dd>file to use for caching the ipaddress</dd>
<dt><code>-c</code>, <code>--config-file</code> &lt;file&gt;</dt>
<dd>configuration file, almost all arguments can be given with: &lt;name&gt;[=&lt;value&gt;] to see a list of possible config commands try &quot;echo help | ez-ipupdate <code>-c</code> -&quot;</dd>
<dt><code>-d</code>, <code>--daemon</code></dt>
<dd>run as a daemon periodicly updating if necessary</dd>
<dt><code>-e</code>, <code>--execute</code> &lt;command&gt;</dt>
<dd>shell command to execute after a successful update</dd>
<dt><code>-f</code>, <code>--foreground</code></dt>
<dd>when running as a daemon run in the foreground</dd>
<dt><code>-F</code>, <code>--pid-file</code> &lt;file&gt;</dt>
<dd>use &lt;file&gt; as a pid file</dd>
<dt><code>-g</code>, <code>--request-uri</code> &lt;uri&gt;</dt>
<dd>URI to send updates to</dd>
<dt><code>-h</code>, <code>--host</code> &lt;host&gt;</dt>
<dd>string to send as host parameter</dd>
<dt><code>-i</code>, <code>--interface</code> &lt;iface&gt;</dt>
<dd>which interface to use</dd>
<dt><code>-L</code>, <code>--cloak_title</code> &lt;host&gt;</dt>
<dd>some stupid thing for DHS only</dd>
<dt><code>-m</code>, <code>--mx</code> &lt;mail exchange&gt;</dt>
<dd>string to send as your mail exchange</dd>
<dt> <code>-M</code>, <code>--max-interval</code> &lt;# of sec&gt; max time in between updates</dt>
<dt><code>-N</code>, <code>--notify-email</code> &lt;email&gt;</dt>
<dd>address to send mail to if bad things happen</dd>
<dt><code>-o</code>, <code>--offline</code></dt>
<dd>set to off line mode</dd>
<dt><code>-p</code>, <code>--resolv-period</code> &lt;sec&gt;</dt>
<dd>period to check IP if it can&#8217;t be resolved</dd>
<dt><code>-P</code>, <code>--period</code> &lt;# of sec&gt;</dt>
<dd>period to check IP in daemon mode (default: 1800 seconds)</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd>be quiet</dd>
<dt><code>-r</code>, <code>--retrys</code> &lt;num&gt;</dt>
<dd>number of trys (default: 1)</dd>
<dt><code>-R</code>, <code>--run-as-user</code> &lt;user&gt;</dt>
<dd>change to &lt;user&gt; for running, be ware that this can cause problems with handeling SIGHUP properly if that user can&#8217;t read the config file. also it can&#8217;t write it&#8217;s pid file to a root directory</dd>
<dt><code>-Q</code>, <code>--run-as-euser</code> &lt;user&gt;</dt>
<dd>change to effective &lt;user&gt; for running, this is NOT secure but it does solve the problems with run-as-user and config files and pid files.</dd>
<dt><code>-s</code>, <code>--server</code> &lt;server[:port]&gt;</dt>
<dd>the server to connect to</dd>
<dt><code>-S</code>, <code>--service-type</code> &lt;server&gt;</dt>
<dd>the type of service that you are using try one of: null ezip pgpow dhs dyndns dyndns-static dyndns-custom ods tzo easydns easydns-partner gnudip justlinux dyns hn zoneedit heipv6tb</dd>
<dt><code>-t</code>, <code>--timeout</code> &lt;sec.millisec&gt;</dt>
<dd>the amount of time to wait on I/O</dd>
<dt><code>-T</code>, <code>--connection-type</code> &lt;num&gt;</dt>
<dd>number sent to TZO as your connection type (default: 1)</dd>
<dt><code>-U</code>, <code>--url</code> &lt;url&gt;</dt>
<dd>string to send as the url parameter</dd>
<dt><code>-u</code>, <code>--user</code> &lt;user[:passwd]&gt;</dt>
<dd>user ID and password, if either is left blank they will be prompted for</dd>
<dt><code>-w</code>, <code>--wildcard</code></dt>
<dd>set your domain to have a wildcard alias</dd>
<dt><code>-z</code>, <code>--partner</code> &lt;partner&gt;</dt>
<dd>specify easyDNS partner (for easydns-partner services)</dd>
<dt><code>--help</code></dt>
<dd>display this help and exit</dd>
<dt><code>--version</code></dt>
<dd>output version information and exit</dd>
<dt><code>--credits</code></dt>
<dd>print the credits and exit</dd>
<dt><code>--signalhelp</code></dt>
<dd>print help about signals
</dd></dl>
<h2>Author</h2>
<p>This manual page was written by Sam Hocevar &lt;sam [at] zoy.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
