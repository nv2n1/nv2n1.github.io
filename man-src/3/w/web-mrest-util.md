---
title: "Web::MREST::Util(3)"
name: "web-mrest-util"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-mrest-util/"
description: "Web::MREST::Util – Miscellaneous utilities"
---

<p>Web::MREST::Util – Miscellaneous utilities</p> <h2>SYNOPSIS</h2>
<pre><code>Miscellaneous utilities</code></pre><h2>EXPORTS</h2>
<p>This module provides the following exports:</p>
<dl> 
<dt>$JSON (singleton)</dt> 
 
<dt>&quot;pod_to_html&quot; (function)</dt> 
 
<dt>&quot;pod_to_text&quot; (function)</dt> 

</dl> <h2>FUNCTIONS</h2> <h3>pod_to_html</h3>
<p>Every Web::MREST resource definition includes a 'documentation' property containing a POD string. Our 'docu/html' resource converts this POD string into HTML with a little help from this routine.</p> <h3>pod_to_text</h3>
<p>Convert POD string into text</p>
