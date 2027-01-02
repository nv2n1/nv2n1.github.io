---
title: "JSON::Hyper::Link(3)"
name: "json-hyper-link"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-hyper-link/"
description: "JSON::Hyper::Link – represents a link found in a JSON document"
---

<p>JSON::Hyper::Link – represents a link found in a JSON document</p> <h2>DESCRIPTION</h2>
<p>This is a tiny object representng a hyperlink found in a JSON document. You totally have my permission to treat it as a hashref if you want. Encapsulation, ensmapulation!</p> <h3>Constructor</h3>
<p>Generally speaking you don't want to construct these. They're constructed by JSON::Hyper's &quot;find_links&quot; method and I can't think of any conceivable reason why you'd want to construct one yourself. Nevertheless...</p>
<dl> 
<dt>new(\%attrs)</dt> 
 
<dt>new($uri)</dt> 
<dd>Constructor takes a hashref of attributes, or a single URI as a string.</dd>
</dl> <h3>Attributes</h3>
<p>These attributes are hash keys for the constructor, and also exist as methods that can be called on the object to retrieve the value.</p>
<dl> 
<dt>&quot;href&quot;</dt> 
<dd>The URL linked to.</dd> 
<dt>&quot;rel&quot;</dt> 
<dd>The relationship between the URL has with the document that linked to it.</dd> 
<dt>&quot;targetSchema&quot;</dt> 
<dd>A JSON schema (see JSON::Schema) that the URL linked to supposedly conforms to. <p>A method &quot;target_schema&quot; is also available if you're alergic to camelCase, but &quot;targetSchema&quot; is the only attribute recognised by the constructor.</p> </dd> 
<dt>&quot;method&quot;</dt> 
<dd>The HTTP method recommended for interacting with the URL. If undef, then 'GET' is usually a good bet.</dd> 
<dt>&quot;enctype&quot;</dt> 
<dd>If POSTing data to this URL, the recommended Content-Type header.</dd> 
<dt>&quot;schema&quot;</dt> 
 
<dt>&quot;properties&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Related modules: JSON::Hyper.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2010-2012 Toby Inkster.</p>
<p>This module is tri-licensed. It is available under the X11 (a.k.a. MIT) licence; you can also redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>a.k.a. &quot;The MIT Licence&quot;</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
