---
title: "xfbbC(8)"
name: "xfbbc"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfbbc/"
description: "xfbbC – Console for the fbb mailbox"
---

<p>xfbbC – Console for the fbb mailbox</p> <h2>SYNOPSIS</h2>
<pre><code>xfbbC [options]</code></pre><h2>DESCRIPTION</h2>
<p>This is the console client for the xfbbd BBS daemon.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h &lt;address&gt;</b></dt> 
<dd>Hostname address of the xfbbd server.</dd> 
<dt><b>-d &lt;file&gt;</b></dt> 
<dd>Download remote configuration file.</dd> 
<dt><b>-u &lt;file&gt;</b></dt> 
<dd>Upload configuration file.</dd> 
<dt><b>-l</b></dt> 
<dd>Display remote directory.</dd> 
<dt><b>-f</b></dt> 
<dd>Data filtering. Control characters are discarded.</dd> 
<dt><b>-p &lt;port&gt;</b></dt> 
<dd>IP port number (default 3286).</dd> 
<dt><b>-w &lt;password&gt;</b></dt> 
<dd>password of the callsign as defined in passwd.sys.</dd> 
<dt><b>-i &lt;callsign&gt;</b></dt> 
<dd>Callsign used for connection.</dd> 
<dt><b>-c</b></dt> 
<dd>Console connection.</dd> 
<dt><b>-m &lt;channel&gt;</b></dt> 
<dd>Displays a connected channel (0 = all channels).</dd> 
<dt><b>-r</b></dt> 
<dd>Don't use ncurses.</dd> 
<dt><b>-s &lt;svc_nb&gt;</b></dt> 
<dd>Request service number.  </dd>
</dl> <h2>REMARKS</h2>
<p>Environment variables used by xfbbC are:</p>
<dl> 
<dt>XFBBC_HOST : hostname (default localhost).</dt> 
 
<dt>XFBBC_PORT : socket port (default 3286).</dt> 
 
<dt>XFBBC_CALL : my callsign.</dt> 
 
<dt>XFBBC_PASS : password string of passwd.sys in xfbbd.</dt> 

</dl> <h2>USAGE WITH ax25d</h2>
<p>When <b>xfbbd</b> is reached through AX.25/NET-ROM/ROSE, <a href="/docs/linux/man/8-ax25d/">ax25d</a>(8) spawns one <b>xfbbC</b> process per incoming connection. In this context, remember:</p>
<ul> <li>ax25d.conf's <i>exec</i> and <i>argv[0]</i> are two separate fields, much like <a href="/docs/linux/man/8-inetd/">inetd</a>(8) uses (see <a href="/docs/linux/man/5-ax25d-conf/">ax25d.conf</a>(5)'s &quot;args...&quot; field description). The <i>exec</i> field only supplies the program to run; the very next word is used verbatim as <b>argv[0]</b>, so the executable name must be repeated there before any real option. Leaving it out silently shifts every option down by one: <b>xfbbC</b> never sees <b>-i</b> or <b>-w</b> at all (<a href="/docs/linux/man/3-getopt/">getopt</a>(3) stops at the first non-option word, here the callsign or password meant for <b>-i</b>/<b>-w</b>), and falls back to its built-in defaults (callsign &quot;nocall&quot;, the global default password) -- for the default rule this happens to work anyway, since the default password is what <b>xfbbC</b> sends by default too, which is why the bug can go unnoticed for a long time.</li> <li><b>-i %S</b> is required to pass the caller's own callsign; the callsign must not be given as a bare argument, it is only recognized after <b>-i</b>.</li> <li><b>-c</b> must not be used here: it selects the console (sysop) mode meant for a local interactive session, not for a normal incoming user/BBS connection.</li> <li>A callsign that has its own entry (and password) in passwd.sys needs a dedicated rule with <b>-w</b> placed <i>before</i> the generic/default rule, otherwise <b>xfbbC</b> still sends the global default password from passwd.sys and authentication fails for that particular callsign, while it still succeeds for any other callsign relying on the default password.</li>
</ul>
<p>Example <i>/etc/ax25/ax25d.conf</i> NET-ROM section for a BBS reachable as MYCALL-1, where MYCALL has its own password (MYPASS) in passwd.sys:</p>
<pre>  &lt;netbbs&gt;
  NOCALL   * * * * * *  L
  MYCALL   * * * * * *  - root  /usr/local/sbin/xfbbC xfbbC -i %S -w MYPASS
  default  * * * * * *  - root  /usr/local/sbin/xfbbC xfbbC -i %S
</pre><p>The same pattern applies to the equivalent AX.25 and ROSE sections.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Joop Stakenborg &lt;pa3aba@debian.org&gt;.</p>
