---
title: "JSON::Hyper(3)"
name: "json-hyper"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-hyper/"
description: "JSON::Hyper – extract links from JSON via a schema"
---

<p>JSON::Hyper – extract links from JSON via a schema</p> <h2>SYNOPSIS</h2>
<pre><code> my $hyper = JSON::Hyper-&gt;new($hyperschema);
 my $json  = from_json( ... );
 my @links = $hyper-&gt;find_links($json-&gt;[1]-&gt;{some}-&gt;{object});
 foreach my $link (@links)
 {
   printf("&lt;%s&gt; (%s)", $link-&gt;{href}, $link-&gt;{rel});
 }</code></pre><h2>DESCRIPTION</h2>
<p>The JSON Hyper Schema proposal defines hypertext navigation through data structures represented by JSON.</p> <h3>Constructor</h3>
<dl> 
<dt>new($hyperschema)</dt> 
<dd>Given a JSON (or equivalent Perl nested hashref/arrayref structure) Hyper Schema, returns a Perl object capable of interpreting that schema. <p>If the schema is omitted, defaults to the JSON Referencing hyper schema (described at &lt;http://json-schema.org/json-ref&gt;)</p> </dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;schema&quot;</dt> 
<dd>Returns the original schema as a hashref/arrayref structure.</dd> 
<dt>&quot;ua&quot;</dt> 
<dd>Get/set the LWP::UserAgent instance used to retrieve things.</dd> 
<dt>&quot;find_links($object, $base)&quot;</dt> 
<dd>Given a JSON object (or equivalent Perl nested hashref/arrayref structure) and optionally a base URL for interpreting relative URI references, returns a list of links found on object node. Does not operate recursively. <p>Each link is a JSON::Hyper::Link object.</p> </dd> 
<dt>get($uri)</dt> 
<dd>Performs an HTTP request for the given URI and returns a list of Perl nested hashref/arrayref structures corresponding to the JSON response. The URI may contain a fragment identifier, which will be interpreted according to the schema's fragment resolution method. Fragment resolution methods supported include:</dd>
</dl> <ul> <li>slash-delimited (default)</li> <li>dot-delimited</li> <li>jsonpath</li>
</ul> <p>For example, assuming the hyper schema specifies slash-delimited fragments, the following:</p>

<pre> my $hyper    = JSON::Hyper-&gt;new($hyperschema);
 my ($result) = $hyper-&gt;get('http://example.com/data.json#foo/bar/0');
</pre>
<p>Is roughly equivalent to:</p>

<pre> use JSON;
 use LWP::UserAgent;
 my $ua       = LWP::UserAgent-&gt;new;
 my $response = $ua-&gt;get('http://example.com/data.json');
 my $object   = from_json($response-&gt;decoded_content);
 my $result   = $object-&gt;{foo}{bar}[0];
</pre>
<p>Note, if called multiple times on the same URL will return not just equivalent objects, but the same object.</p>
<p>So, why does this method return a list of results instead of just a single result? In most cases, there will be either 0 or 1 items on the list; however, JSONPath allows a path to match multiple nodes, so there will occasionally be more than one result. (In scalar context, this method just returns the first result anyway.)</p> <dl> 
<dt>&quot;resolve_fragment($object, $fragment)&quot;</dt> 
<dd>Used by &quot;get&quot; to resolve the fragment part of a URL against an object.</dd> 
<dt>&quot;process_includes($object, $base, $recurse)&quot;</dt> 
<dd>Given an JSON object (or equivalent Perl nested hashref/arrayref structure) and optional base URL, crawls the object finding rel=&quot;full&quot; links, dereferences them using &quot;get&quot; and replaces the appropriate nodes with the retrieved content. $recurse is a boolean. <p>This has the effect of rel=&quot;full&quot; behaving like inclusion does in various programming languages.</p> <p>This modifies the given object rather than creating a new object.</p> </dd>
</dl> <h3>Utilities</h3>
<dl> 
<dt>JSON::Hyper::json_ref()</dt> 
<dd>Returns the JSON referencing hyperschema as a hashref.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>JSON::Hyper::Link.</p>
<p>Related modules: JSON::T, JSON::Path, JSON::GRDDL, JSON::Schema.</p>
<p>&lt;http://tools.ietf.org/html/draft-zyp-json-schema&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2010-2012 Toby Inkster.</p>
<p>This module is tri-licensed. It is available under the X11 (a.k.a. MIT) licence; you can also redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>a.k.a. &quot;The MIT Licence&quot;</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
