---
title: "mkxmltype(1)"
name: "mkxmltype"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkxmltype/"
description: "mkxmltype – Make XML analysis using XML::DT"
---

<p>mkxmltype – Make XML analysis using XML::DT</p> <h2>SYNOPSIS</h2>
<pre><code>  mkxmltype &lt;xmlfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command tries to infer DTD and Camlila-like types for a specific XML file;</p> <h2>Options</h2>
<pre> -latin1             input file encoding is forced to be latin1
 -html               uses html (libxml2) parser
 -show_att           Show attribute values
 -expand_att_id
 -lines=20000        just reads the first 20000 lines of the XML file
 -t
 -class              '&lt;div class=&quot;a&quot; id=&quot;b&quot;&gt;'... is treated as 'div+a+b'
 -shell              Enter interactive shell mode
</pre> <h2>SEE ALSO</h2>
<p><b>XML::DT</b>(1), <b>mkdtskel</b>(1), mkdtdskel and <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
