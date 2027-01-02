---
title: "Data::HAL::Link(3)"
name: "data-hal-link"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-hal-link/"
description: "Data::HAL::Link – Hypertext Application Language link"
---

<p>Data::HAL::Link – Hypertext Application Language link</p> <h2>VERSION</h2>
<p>This document describes Data::HAL::Link version 1.001</p> <h2>SYNOPSIS</h2>
<pre><code>    map { +{
        href =&gt; $_-&gt;href-&gt;uri-&gt;as_string,
        rel  =&gt; $_-&gt;relation-&gt;uri-&gt;as_string
    } } @{ $resource-&gt;links }</code></pre><h2>DESCRIPTION</h2>
<p>This section is completely quoted from the specification:</p>
<p>A Link Object represents a hyperlink from the containing resource to a URI.</p> <h2>INTERFACE</h2> <h3>Composition</h3>
<p>None.</p> <h3>Constructors</h3>
<p><i></i><i>&quot;new&quot;</i><i></i></p>
<p>When the &quot;deprecation&quot; attribute is set, the constructor logs a Log::Any warning:</p>
<p>&quot;The link (relation: &quot;%s&quot;, href: &quot;%s&quot;) is deprecated, see &lt;%s&gt;&quot;</p>
<p>You can consume it with a Log::Any::Adapter of your choice, e.g.</p>

<pre>    use Log::Any::Adapter 'Stderr';
</pre>
<p>Otherwise the constructor behaves like the default Moo constructor. Returns a &quot;Data::HAL::Link&quot; object.</p> <h3>Attributes</h3>
<p>Perl strings are coerced to the Data::HAL::URI type in the attributes &quot;relation&quot;, &quot;href&quot;, &quot;deprecation&quot;, &quot;profile&quot;.</p>
<p><i></i><i>&quot;relation&quot;</i><i></i></p>
<p>Type Data::HAL::URI, <b>required</b>, link relation &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-8.2&gt;</p>
<p><i></i><i>&quot;href&quot;</i><i></i></p>
<p>Type Data::HAL::URI, <b>required</b>, link target URI or URI template &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.1&gt;</p>
<p><i></i><i>&quot;templated&quot;</i><i></i></p>
<p>Type boolean, whether &quot;href&quot; is a URI template &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.2&gt;</p>
<p>Perl boolean values are coerced to the boolean type.</p>
<p><i></i><i>&quot;type&quot;</i><i></i></p>
<p>Type MIME::Type, media type of the &quot;href&quot; resource &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.3&gt;</p>
<p><i></i><i>&quot;deprecation&quot;</i><i></i></p>
<p>Type Data::HAL::URI, if existing indicates the link is deprecated &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.4&gt;</p>
<p>Setting the attribute triggers a log message in the constructor &quot;new&quot;.</p>
<p><i></i><i>&quot;name&quot;</i><i></i></p>
<p>Type &quot;Str&quot;, secondary key for selecting link objects which share the same relation type &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.5&gt;</p>
<p><i></i><i>&quot;profile&quot;</i><i></i></p>
<p>Type Data::HAL::URI, RFC 6906 profile of the target resource &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.6&gt;</p>
<p><i></i><i>&quot;title&quot;</i><i></i></p>
<p>Type &quot;Str&quot;, labels the link with a human-readable identifier &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.7&gt;</p>
<p><i></i><i>&quot;hreflang&quot;</i><i></i></p>
<p>Type &quot;Str&quot;, indicates the language of the target resource &lt;http://tools.ietf.org/html/draft-kelly-json-hal#section-5.8&gt;</p> <h3>Methods</h3>
<p><i></i><i>&quot;as_http_link_value&quot;</i><i></i></p>
<p>Returns the link as a RFC 5988 &quot;link-value&quot; &lt;http://tools.ietf.org/html/rfc5988#section-5&gt; string, e.g. &quot;&lt;/orders?page=2&gt;;rel=&quot;next&quot;&quot;.</p> <h3>Exports</h3>
<p>None.</p> <h2>DIAGNOSTICS</h2>
<p>See &quot;new&quot; constructor.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Requires no configuration files or environment variables.</p>
