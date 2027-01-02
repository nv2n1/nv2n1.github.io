---
title: "Catalyst::Action::DeserializeMultiPart(3)"
name: "catalyst-action-deserializemultipart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-action-deserializemultipart/"
description: "Catalyst::Action::DeserializeMultiPart – Deserialize Data in a Multipart Request"
---

<p>Catalyst::Action::DeserializeMultiPart – Deserialize Data in a Multipart Request</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo::Controller::Bar;
    __PACKAGE__-&gt;config(
        # see Catalyst::Action::Deserialize for standard config
    );
    sub begin :ActionClass('DeserializeMultiPart') DeserializePart('REST') {}</code></pre><h2>DESCRIPTION</h2>
<p>This action will deserialize multipart HTTP POST, PUT, OPTIONS and DELETE requests. It is a simple extension of Catalyst::Action::Deserialize with the exception that rather than using the entire request body (which may contain multiple sections), it will look for a single part in the request body named according to the &quot;DeserializePart&quot; attribute on that action (defaulting to &quot;REST&quot;). If a part is found under that name, it then proceeds to deserialize the request as normal based on the content-type of that individual part. If no such part is found, the request would be processed as if no data was sent.</p>
<p>This module's code will only come into play if the following conditions are met:</p>
<ul> <li>The &quot;Content-type&quot; of the request is &quot;multipart/*&quot;</li> <li>The request body (as returned by &quot;$c-&quot;request-&gt;body&gt; is not defined</li> <li>There is a part of the request body (as returned by &quot;$c-&quot;request-&gt;upload($DeserializePart)&gt;) available</li>
</ul> <h2>CONFIGURING HTTP::Body</h2>
<p>By default, HTTP::Body parses &quot;multipart/*&quot; requests as an HTTP::Body::OctetStream. HTTP::Body::OctetStream does not separate out the individual parts of the request body. In order to make use of the individual parts, HTTP::Body must be told which content types to map to HTTP::Body::MultiPart. This module makes the assumption that you would like to have all &quot;multipart/mixed&quot; requests parsed by HTTP::Body::MultiPart module. This is done by a package variable inside HTTP::Body: $HTTP::Body::Types (a HASH ref).</p>
<p><b>WARNING:</b> As this module modifies the behaviour of HTTP::Body globally, adding it to an application can have unintended consequences as multipart bodies will be parsed differently from before.</p>
<p>Feel free to add other content-types to this hash if needed or if you would prefer that &quot;multipart/mixed&quot; NOT be added to this hash, simply delete it after loading this module.</p>

<pre>    # in your controller
    use Catalyst::Action::DeserializeMultiPart;
    delete $HTTP::Body::Types-&gt;{'multipart/mixed'};
    $HTTP::Body::Types-&gt;{'multipart/my-crazy-content-type'} = 'HTTP::Body::MultiPart';
</pre> <h2>SEE ALSO</h2>
<p>This is a simple sub-class of Catalyst::Action::Deserialize.</p> <h2>AUTHORS</h2>
<p>See Catalyst::Action::REST for authors.</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
