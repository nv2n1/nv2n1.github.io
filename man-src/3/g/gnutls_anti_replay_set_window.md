---
title: "gnutls_anti_replay_set_window(3)"
name: "gnutls_anti_replay_set_window"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnutls_anti_replay_set_window/"
description: "gnutls_anti_replay_set_window – API function"
---

<p>gnutls_anti_replay_set_window – API function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gnutls/gnutls.h&gt;
void gnutls_anti_replay_set_window(gnutls_anti_replay_t anti_replay, unsigned int window);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>gnutls_anti_replay_t anti_replay</dt> 
<dd>is a <b>gnutls_anti_replay_t</b> type.</dd> 
<dt>unsigned int window</dt> 
<dd>is the time window recording ClientHello, in milliseconds</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the time window used for ClientHello recording. In order to protect against replay attacks, the server records ClientHello messages within this time period from the last update, and considers it a replay when a ClientHello outside of the period; if a ClientHello arrives within this period, the server checks the database and detects duplicates.</p>
<p>For the details of the algorithm, see RFC 8446, section 8.2.</p> <h2>SINCE</h2>
<p>3.6.5</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@gnutls.org&gt;. <br/> Home page: https://www.gnutls.org</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2023 Free Software Foundation, Inc., and others. <br/> Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnutls</b> is maintained as a Texinfo manual. If the /usr/share/doc/gnutls/ directory does not contain the HTML form visit</p>
<dl> 
<dt>https://www.gnutls.org/manual/</dt> 

</dl>
