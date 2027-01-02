---
title: "HTTP::Link::Parser(3)"
name: "http-link-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-link-parser/"
description: "HTTP::Link::Parser – parse HTTP Link headers"
---

<p>HTTP::Link::Parser – parse HTTP Link headers</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Link::Parser ':standard';
  use LWP::UserAgent;
  
  my $ua = LWP::UserAgent-&gt;new;
  my $response = $ua-&gt;get("http://example.com/foo");
  
  # Parse link headers into an RDF::Trine::Model.
  my $model = parse_links_into_model($response);
  # Find data about &lt;http://example.com/foo&gt;.
  my $iterator = $model-&gt;get_statements(
    RDF::Trine::Node::Resource-&gt;new('http://example.com/foo'),
    undef,
    undef);
  while ($statement = $iterator-&gt;next)
  {
     # Skip data where the value is not a resource (i.e. link)
     next unless $statement-&gt;object-&gt;is_resource;
     printf("Link to &lt;%s&gt; with rel=\"%s\".\n",
        $statement-&gt;object-&gt;uri,
        $statement-&gt;predicate-&gt;uri);
  }</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Link::Parser parses HTTP &quot;Link&quot; headers found in an HTTP::Response object. Headers should conform to the format described in RFC 5988.</p> <h3>Functions</h3>
<p>To export all functions:</p>

<pre>  use HTTP::Link::Parser ':all';
</pre>
<dl> 
<dt>&quot;parse_links_into_model($response, [$existing_model])&quot;</dt> 
<dd>Takes an HTTP::Response object (or in fact, any HTTP::Message object) and returns an RDF::Trine::Model containing link data extracted from the response. Dublin Core is used to encode 'hreflang', 'title' and 'type' link parameters. <p>$existing_model is an RDF::Trine::Model to add data to. If omitted, a new, empty model is created.</p> </dd> 
<dt>parse_links_to_rdfjson($response)</dt> 
<dd>Returns a hashref with a structure inspired by the RDF/JSON specification. This can be thought of as a shortcut for:  <pre>  parse_links_into_model($response)-&gt;as_hashref
    </pre> <p>But it's faster as no intermediate model is built.</p> </dd> 
<dt>relationship_uri($short)</dt> 
<dd>This function is not exported by default. <p>It may be used to convert short strings identifying relationships, such as &quot;next&quot; and &quot;prev&quot;, into longer URIs identifying the same relationships, such as &quot;http://www.iana.org/assignments/relation/next&quot; and &quot;http://www.iana.org/assignments/relation/prev&quot;.</p> <p>If passed a string which is a URI already, simply returns it as-is.</p> </dd>
</dl> <h3>Internal Functions</h3>
<p>These are really just internal implementations, but you can use them if you like.</p>
<dl> 
<dt>parse_links_to_list($response)</dt> 
<dd>This function is not exported by default. <p>Returns an arrayref of hashrefs. Each hashref contains keys corresponding to the link parameters of the link, and a key called 'URI' corresponding to the target of the link.</p> <p>The 'rel' and 'rev' keys are arrayrefs containing lists of relationships. If the Link used the short form of a registered relationship, then the short form is present on this list. Short forms can be converted to long forms (URIs) using the &quot;relationship_uri&quot; function.</p> <p>The structure returned by this function should not be considered stable.</p> </dd> 
<dt>&quot;parse_single_link($link, $base, [$default_lang])&quot;</dt> 
<dd>This function is not exported by default. <p>This parses a single Link header (minus the &quot;Link:&quot; bit itself) into a hashref structure. A base URI must be included in case the link contains relative URIs. A default language can be provided for the 'title' parameter.</p> <p>The structure returned by this function should not be considered stable.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.ietf.org/rfc/rfc5988.txt&gt;.</p>
<p>RDF::Trine, HTTP::Response, XRD::Parser, HTTP::LRDD.</p>
<p>&lt;http://n2.talis.com/wiki/RDF_JSON_Specification&gt;.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2009-2011, 2014 by Toby Inkster</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
