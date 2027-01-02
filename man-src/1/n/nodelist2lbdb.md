---
title: "nodelist2lbdb(1)"
name: "nodelist2lbdb"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nodelist2lbdb/"
description: "nodelist2lbdb – convert Fido nodelist and pointlist to lbdb format"
---

<p>nodelist2lbdb – convert Fido nodelist and pointlist to lbdb format</p> <h2>SYNOPSIS</h2>
<pre><code>nodelist2lbdb nodelist.XXX [point24.XXX]</code></pre><h2>DESCRIPTION</h2>
<p>This little script reads in a Fido named <b>nodelist.</b><i>XXX</i> and optionally a Fido point list named <b>points24.</b><i>YYY</i> and generates a list with the lbdb format:</p>
<pre>    &lt;mailaddress&gt; TAB &lt;realname&gt; TAB &lt;comment&gt;</pre>
<p>This file is written to <i>$HOME/.lbdb/nodelist</i></p> <h2>FILES</h2>
<p><i>$HOME/.lbdb/nodelist</i> <br/> <i>/usr/libexec/lbdb/m_fido</i></p> <h2>SEE ALSO</h2>
<p><b>lbdbq</b>(1)</p> <h2>AUTHORS</h2>
<p><b>nodelist2lbdb</b> is written by Roland Rosenfeld &lt;roland@spinnaker.de&gt;.</p>
