---
title: "HTTP::Body::XFormsMultipart(3)"
name: "http-body-xformsmultipart"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-body-xformsmultipart/"
description: "HTTP::Body::XFormsMultipart – HTTP Body XForms multipart/related submission Parser"
---

<p>HTTP::Body::XFormsMultipart – HTTP Body XForms multipart/related submission Parser</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Body::XForms;</code></pre><h2>DESCRIPTION</h2>
<p>HTTP Body XForms submission Parser. Inherits HTTP::Body::MultiPart.</p>
<p>This body type is used to parse XForms submission. In this case, the XML part that contains the model is indicated by the start attribute in the content-type. The XML content is stored unparsed on the parameter XForms:Model.</p> <h2>METHODS</h2>
<dl> 
<dt>init</dt> 
<dd>This function is overridden to detect the start part of the multipart/related post.</dd> 
<dt>start</dt> 
<dd>Defines the start part of the multipart/related body.</dd> 
<dt>handler</dt> 
<dd>This function is overridden to differ the start part, which should be set as the XForms:Model param if its content type is application/xml.</dd>
</dl> <h2>SUPPORT</h2>
<p>See HTTP::Body</p> <h2>AUTHOR</h2>
<p>Daniel Ruoso &quot;daniel@ruoso.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software . You can redistribute it and/or modify it under the same terms as perl itself.</p>
