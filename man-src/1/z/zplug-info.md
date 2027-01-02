---
title: "zplug-info(1)"
name: "zplug-info"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zplug-info/"
description: "zplug-info – Show the information such as the source URL and tag values for the given package"
---

<p>zplug-info – Show the information such as the source URL and tag values for the given package</p> <h2>SYNOPSIS</h2>
<pre><code>zplug info "username/reponame"
The word ´package´ refers to the string in the format: "username/reponame".</code></pre><h2>DESCRIPTION</h2>
<p>List the all tags of that package and show more details.</p> <h2>OPTIONS</h2>
<p><b>(None)</b></p>
<p>no options</p> <h2>EXAMPLES</h2>
<p>Show the information:</p>
 <pre>$ zplug info b4b4r07/enhancd
==&gt; ~/enhancd &lt;git@github.com:b4b4r07/enhancd.git&gt;
 - - -
 - use:&quot;init.sh&quot;
 - as:&quot;plugin&quot;
 - at:&quot;master&quot;
 - ignore:&quot;&quot;
 - lazy:&quot;no&quot;
 - commit:&quot;&quot;
 - dir:&quot;/Users/b4b4r07/enhancd&quot;
 - of:&quot;&quot;
 - rename-to:&quot;&quot;
 - from:&quot;local&quot;
 - do:&quot;&quot;
 - hook-load:&quot;&quot;
 - file:&quot;&quot;
 - name:&quot;~/enhancd&quot;
 - defer:&quot;0&quot;
 - if:&quot;&quot;
 - depth:&quot;0&quot;
 - frozen:&quot;no&quot;
 - on:&quot;&quot;
 - hook-build:&quot;&quot;</pre> <h2>SEE ALSO</h2>
<p><b>zplug(1)</b></p> <h2>FURTHER DOCUMENTATION</h2>
<p>See the references in official wiki page to get started using zplug. The wiki may perhaps be overwhelming for first-time users.</p> <h2>AUTHORS</h2>
<p>zplug was originally written by Masaki Ishiyama (a.k.a @b4b4r07). Many people have contributed to it.</p> <h2>COPYING</h2>
<p>Copyright (C) 2015-2016 Masaki Ishiyama</p>
<p>MIT License</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the zplug issues</p>
