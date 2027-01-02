---
title: "wml::imp::generic(3)"
name: "wml-imp-generic"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-imp-generic/"
description: "wml::imp::generic – Generic Import Of External Resources"
---

<p>wml::imp::generic – Generic Import Of External Resources</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::imp::generic
 &lt;import src="url" [format="..."]&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This tag imports an external resource via URL or filename. The &quot;&lt;import&gt;&quot; tag gets replaced by the contents of the external resource formatted via the &quot;verbatim&quot;, &quot;pod&quot;, &quot;sdf&quot; or &quot;text&quot; formatting filters.</p>
<p>Remote retrival only works if at least one of the following programs can be found:</p>

<pre>   - Perl function: LWP::Simple::get()
   - Program: lynx
   - Program: wget
   - Program: fetch
</pre> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: LWP::Simple::get (P5M) | lynx (PATH) | wget (PATH) | fetch (PATH)
</pre> <h2>SEE ALSO</h2>
<p><b>LWP::Simple</b>(3), <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1), <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1), <b>fetch</b>(1)</p>
