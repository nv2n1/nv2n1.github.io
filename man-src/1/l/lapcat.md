---
title: "lapcat(1)"
name: "lapcat"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lapcat/"
description: "lapcat – Location Aware Proxy Chooser And Tunneler"
---

<p>lapcat – Location Aware Proxy Chooser And Tunneler</p>

 <h2>SYNOPSIS</h2>
<pre><code>lapcat [options] &lt;host&gt; &lt;port&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>lapcat</b> is a netcat-like tool which opens up a TCP/IP connection to a particular host, on a particular port.</p>
<p>How the connection is established depends on a set of rules which may vary depending on host, active network connection and availability.</p>

 <h2>OPTIONS</h2><p> -v Enable debug output.</p>
<p> <br/> -v -v Enable even more debug output.</p>

 <h2>MODES</h2>
<p>Lapcat operates in one of 4 different modes: netcat mode, HTTP Proxy mode, dedicated mode and one-off mode. Each are described below.</p>
<p>In netcat mode, lapcat will connect to the remote host and relay data back and forth to the standard input and output. This is similar to using the telnet or netcat tools.</p>
 <h2>AUTHOR</h2>
<p>Written by Bjarni R. Einarsson &lt;http://bre.klaki.net/&gt; for The Beanstalks Project ehf. and PageKite &lt;https://pagekite.net/&gt;.</p>

 <h2>CONFIGURATION</h2>
<p>FIXME: Write this!</p>
 <h2>SEE ALSO</h2>
<p>pagekite(1), &lt;http://pagekite.org/&gt;, &lt;http://pagekite.net/&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Bjarni R. Einarsson and The Beanstalks Project ehf.</p>
<p>License: AGPLv3+, GNU Affero GPL version 3 or later &lt;http://gnu.org/licenses/agpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
