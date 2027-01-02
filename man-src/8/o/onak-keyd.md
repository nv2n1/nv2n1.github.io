---
title: "onak-keyd(8)"
name: "onak-keyd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-onak-keyd/"
description: "onak-keyd – Backend key serving daemon for the onak PGP keyserver"
---

<p>onak-keyd – Backend key serving daemon for the onak PGP keyserver</p> <h2>SYNOPSIS</h2>
<pre><code>onak-keyd [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>keyd is a backend daemon for the onak PGP keyserver. It listens on a Unix socket for connections from the various CGI and mail front ends and handles talking to the backend database. It is intended to be of use in high load keyservers to reduce the time spent in connecting and disconnecting from the key database.</p>
<p>keyd is currently fairly alpha code; it is only recommended that you use it if you know what you are doing.</p> <h3>Options</h3>
<dl> 
<dt><b>-c </b><i>FILE</i></dt> 
<dd>Use <i>FILE</i> as the config file instead of the default.</dd> 
<dt><b>-f</b></dt> 
<dd>Run in the foreground rather than forking and daemonising.</dd> 
<dt><b>-h</b></dt> 
<dd>Display help text.</dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/onak.ini</i>	default configuration file</pre> <h2>NOTES</h2>
<p>This man page could probably do with some more details.</p> <h2>SEE ALSO</h2>
<p><b>onak</b>(1)</p> <h2>AUTHOR</h2>
<p>onak was written by Jonathan McDowell &lt;noodles@earth.li&gt;. It can be found at https://www.earth.li/projectpurple/progs/onak.html</p>
