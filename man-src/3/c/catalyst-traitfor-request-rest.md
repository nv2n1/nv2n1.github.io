---
title: "Catalyst::TraitFor::Request::REST(3)"
name: "catalyst-traitfor-request-rest"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-traitfor-request-rest/"
description: "Catalyst::TraitFor::Request::REST – A role to apply to Catalyst::Request giving it REST methods and attributes."
---

<p>Catalyst::TraitFor::Request::REST – A role to apply to Catalyst::Request giving it REST methods and attributes.</p> <h2>SYNOPSIS</h2>
<pre><code>     if ( $c-&gt;request-&gt;accepts('application/json') ) {
         ...
     }
     my $types = $c-&gt;request-&gt;accepted_content_types();</code></pre><h2>DESCRIPTION</h2>
<p>This is a Moose::Role applied to Catalyst::Request that adds a few methods to the request object to facilitate writing REST-y code. Currently, these methods are all related to the content types accepted by the client and the content type sent in the request.</p> <h2>METHODS</h2>
<dl> 
<dt>data</dt> 
<dd>If the request went through the Deserializer action, this method will return the deserialized data structure.</dd> 
<dt>accepted_content_types</dt> 
<dd>Returns an array reference of content types accepted by the client. <p>The list of types is created by looking at the following sources:</p> </dd>
</dl> <ul> <li>Content-type header <p>If this exists, this will always be the first type in the list.</p> </li> <li>content-type parameter <p>If the request is a GET request and there is a &quot;content-type&quot; parameter in the query string, this will come before any types in the Accept header.</p> </li> <li>Accept header <p>This will be parsed and the types found will be ordered by the relative quality specified for each type.</p> </li>
</ul> <p>If a type appears in more than one of these places, it is ordered based on where it is first found.</p> <dl> 
<dt>preferred_content_type</dt> 
<dd>This returns the first content type found. It is shorthand for:  <pre>  $request-&gt;accepted_content_types-&gt;[0]
    </pre> </dd> 
<dt>accepts($type)</dt> 
<dd>Given a content type, this returns true if the type is accepted. <p>Note that this does not do any wildcard expansion of types.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>See Catalyst::Action::REST for authors.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
