---
title: "Data::HAL(3)"
name: "data-hal"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-hal/"
description: "Data::HAL – Hypertext Application Language resource"
---

<p>Data::HAL – Hypertext Application Language resource</p> <h2>VERSION</h2>
<p>This document describes Data::HAL version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::HAL qw();
    use Data::HAL::Link qw();
    {
        my $hal = Data::HAL-&gt;from_json($json_str);
        my $resource_member_data_href = $hal-&gt;resource;
        my $links_aref = $hal-&gt;links;
        my $embedded_resources_aref = $hal-&gt;embedded;
    }
    {
        my $hal = Data::HAL-&gt;new(
            resource =&gt; {foo =&gt; 23, bar =&gt; 42},
            links    =&gt; [Data::HAL::Link-&gt;new(relation =&gt; 'self', href =&gt; '/')],
        );
        my $json_str = $hal-&gt;as_json;
        # {
        #    "_links" : {
        #       "self" : {
        #          "href" : "/"
        #       }
        #    },
        #    "bar" : 42,
        #    "foo" : 23
        # }
        my @headers = $hal-&gt;http_headers;
        # (
        #     'Content-Type' =&gt; 'application/hal+json',
        #     'Link' =&gt; '&lt;/&gt;;rel="self"'
        # )
    }</code></pre><h2>DESCRIPTION</h2>
<p>HAL is a format you can use in your hypermedia API.</p> <h3>Introduction</h3>
<p>This section is completely quoted from the specification:</p>
<p>There is an emergence of non-HTML HTTP applications (&quot;Web APIs&quot;) which use hyperlinks to direct clients around their resources.</p>
<p>The JSON Hypertext Application Language (HAL) is a standard which establishes conventions for expressing hypermedia controls, such as links, with JSON.</p>
<p>HAL is a generic media type with which Web APIs can be developed and exposed as series of links. Clients of these APIs can select links by their link relation type and traverse them in order to progress through the application.</p>
<p>HAL's conventions result in a uniform interface for serving and consuming hypermedia, enabling the creation of general-purpose libraries that can be re-used on any API utilising HAL.</p>
<p>The primary design goals of HAL are generality and simplicity. HAL can be applied to many different domains, and imposes the minimal amount of structure necessary to cover the key requirements of a hypermedia Web API.</p> <h3>Conformance</h3>
<p>The author claims to conform with &lt;http://tools.ietf.org/html/draft-kelly-json-hal-06&gt;, published 2013-10-03.</p> <h2>INTERFACE</h2> <h3>Composition</h3>
<p>None.</p> <h3>Constructors</h3>
<p><i></i><i>&quot;from_json&quot;</i><i></i></p>

<pre>    Data::HAL-&gt;from_json($json_str)
</pre>
<p>Takes a HAL+JSON document as string and returns a &quot;Data::HAL&quot; object.</p>
<p><i></i><i>&quot;new&quot;</i><i></i></p>

<pre>    Data::HAL-&gt;new(
        resource =&gt; {foo =&gt; 23, bar =&gt; 42},
        links    =&gt; [Data::HAL::Link-&gt;new(relation =&gt; 'self', href =&gt; '/')]
    )
</pre>
<p>Default Moo constructor, returns a &quot;Data::HAL&quot; object.</p> <h3>Attributes</h3>
<p><i></i><i>&quot;embedded&quot;</i><i></i></p>
<p>Type &quot;ArrayRef[Data::HAL]&quot;, embedded resource objects &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-4.1.2&gt;</p>
<p><i></i><i>&quot;links&quot;</i><i></i></p>
<p>Type &quot;ArrayRef[Data::HAL::Link]&quot;, link objects &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-4.1.1&gt;</p>
<p><i></i><i>&quot;resource&quot;</i><i></i></p>
<p>Type &quot;HashRef&quot;, member data representing the current state of the resource &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-4&gt;</p>
<p><i></i><i>&quot;relation&quot;</i><i></i></p>
<p>Type Data::HAL::URI, identifier of the semantics of a link &lt;http://tools.ietf.org/html/rfc5988#section-4&gt;</p>
<p>Perl strings are coerced to the Data::HAL::URI type.</p>
<p>A stand-alone HAL+JSON document, when deserialised, will not have this attribute set in the root resource since nothing is linking to the document.</p> <h3>Methods</h3>
<p><i></i><i>&quot;TO_JSON&quot;</i><i></i></p>
<p>Serialisation hook for the JSON (or compatible) module.</p>
<p>This method is not intended to be called directly from your code. Instead call &quot;as_json&quot; or &quot;JSON::to_json $hal, { convert_blessed =&gt; 1 }&quot; or similar.</p>
<p><i></i><i>&quot;as_json&quot;</i><i></i></p>
<p>Returns the resource object serialised as a HAL+JSON document string.</p>
<p><i></i><i>&quot;http_headers&quot;</i><i></i></p>
<p>Returns a list of pairs of HTTP message headers. The keys are field name strings and the values are field content strings. <b>Warning</b>: since field names can repeat, assigning this list to a hash loses information.</p>
<p>The list is suitable as input for e.g. the &quot;headers&quot; accessor in HTTP::Headers or the &quot;headers&quot; attribute in Plack::Response.</p>
<p>&quot;Content-Type&quot;</p>
<p>The value is &quot;application/hal+json&quot;, perhaps with a &quot;profile&quot; parameter.</p>
<p>&quot;Link&quot;</p>
<p>See &quot;as_http_link_value&quot; in Data::HAL::Link.</p> <h3>Exports</h3>
<p>None.</p> <h2>DIAGNOSTICS</h2> <h3>&quot;not a JSON object&quot;</h3>
<p>The &quot;from_json&quot; constructor throws this exception of type &quot;failure::Data::HAL::InvalidJSON&quot; when the JSON input is a malformed HAL+JSON document.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See meta file in the source distribution.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests to &quot;bug-data-hal@rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-HAL&gt;.</p> <h3>tight coupling to JSON</h3>
<p>It is currently difficult to exert control over the specifics of (de)serialisation, perhaps put the (de)serialisers into attributes?</p> <h3>error type is an attribute, not a class name</h3>
<p>It is not worth it to design an error class hierarchy for a single error.</p> <h3>Data::HAL::URI::NamespaceMap is undocumented</h3>
<p>It is used only internally.</p> <h2>TO DO</h2>
<dl> 
<dt>make everything cache-friendly</dt> 
 
<dt>non-standard accessors for link objects</dt> 
 
<dt>support X8.3. cache pattern</dt> 
 
<dt>support HAL XML</dt> 

</dl> <h2>SEE ALSO</h2>
<p>AtomPub &lt;http://enwp.org/AtomPub&gt;, the more mature, featureful hypermedia protocol</p> <h2>AUTHOR</h2>
<p>Lars DXXXXXX &quot;&lt;daxim@cpan.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright X 2013-2019 Lars DXXXXXX &quot;&lt;daxim@cpan.org&gt;&quot;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl 5.18.0.</p> <h3>Disclaimer of warranty</h3>
<p>This library is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
