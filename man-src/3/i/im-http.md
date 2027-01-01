---
title: "IM::Http(3)"
name: "im-http"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-http/"
description: "IM::Http – HTTP handler"
---

<p>IM::Http – HTTP handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Http;
 (rc, data) = http_process(spec, http_proxy, no_proxy)
     rc: 
         0: success
         -1: failure</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Http</i> module handles HTTP.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> my($rc, $data) = http_process($spec, httpproxy(), noproxy())
 if ($rc &lt; 0) {
     exit 1;
 }
 foreach (@$data) {
     print;
 }
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
