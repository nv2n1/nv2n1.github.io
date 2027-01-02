---
title: "wml::fmt::pod(3)"
name: "wml-fmt-pod"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wml-fmt-pod/"
description: "wml::fmt::pod – Plain Old Document (POD) Format"
---

<p>wml::fmt::pod – Plain Old Document (POD) Format</p> <h2>SYNOPSIS</h2>
<pre><code> #use wml::fmt::pod
 &lt;: print &amp;wml_fmt_pod({ FILE =&gt; $file, ... }); :&gt;
 &lt;pod [keepindex] [keephr] [nonetscape] [notypo] [eperlfilter=func]&gt;
 =head1 ...
 ...
 =head2 ...
 ...
 &lt;/pod&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The usage is simple: Just surround all POD source text with the <b>pod</b> container tag and then just write POD format inside it as you would do when writing plain POD documents. The corresponding HTML code is created via Perl's &quot;pod2html&quot; filter.</p>
<p><b>ATTENTION! There are a lot of pod2html versions around from the various Perl</b> <b>versions. I really recommend you the pod2html from Perl 5.004!</b></p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>REQUIRES</h2>
<pre> Internal: P1, P2, P3
 External: pod2html (PATH)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1), http://www.perl.com/perl/</p>
