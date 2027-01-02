---
title: "HTTP::Body::XForms(3)"
name: "http-body-xforms"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-body-xforms/"
description: "HTTP::Body::XForms – HTTP Body XForms Parser"
---

<p>HTTP::Body::XForms – HTTP Body XForms Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Body::XForms;</code></pre><h2>DESCRIPTION</h2>
<p>HTTP Body XForms Parser. This module parses single part XForms submissions, which are identifiable by the content-type application/xml. The XML is stored unparsed on the parameter XForms:Model.</p> <h2>METHODS</h2>
<dl> 
<dt>spin</dt> 
<dd>This method is overwrited to set the param XForms:Model with the buffer content.</dd>
</dl> <h2>SUPPORT</h2>
<p>See HTTP::Body</p> <h2>AUTHOR</h2>
<p>Daniel Ruoso, &quot;daniel@ruoso.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software . You can redistribute it and/or modify it under the same terms as perl itself.</p>
