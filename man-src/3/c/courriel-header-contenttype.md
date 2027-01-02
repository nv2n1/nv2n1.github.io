---
title: "Courriel::Header::ContentType(3)"
name: "courriel-header-contenttype"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-header-contenttype/"
description: "Courriel::Header::ContentType – The content type for an email part"
---

<p>Courriel::Header::ContentType – The content type for an email part</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ct = $part-&gt;content_type();
    print $ct-&gt;mime_type();
    print $ct-&gt;charset();
    my %attr = $ct-&gt;attributes();
    while ( my ( $k, $v ) = each %attr ) {
        print "$k =&gt; $v\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the contents of a &quot;Content-Type&quot; header attached to an email part. Such headers always include a mime type, and may also include additional information such as a charset or other attributes.</p>
<p>Here are some typical headers:</p>

<pre>  Content-Type: text/plain; charset=utf-8
  Content-Type: multipart/alternative; boundary=abcdefghijk
  Content-Type: image/jpeg; name=&quot;Filename.jpg&quot;
</pre> <h2>API</h2>
<p>This class supports the following methods:</p> <h3>Courriel::Header::ContentType-&gt;new_from_value( ... )</h3>
<p>This takes two parameters, &quot;name&quot; and &quot;value&quot;. The &quot;name&quot; is optional, and defaults to &quot;Content-Type&quot;.</p>
<p>The &quot;value&quot; is parsed and split up into the mime type and attributes.</p> <h3>Courriel::Header::ContentType-&gt;new( ... )</h3>
<p>This method creates a new object. It accepts the following parameters:</p>
<ul> <li>name <p>This defaults to 'Content-Type'.</p> </li> <li>value <p>This is the full header value.</p> </li> <li>mime_type <p>A string like &quot;text/plain&quot; or &quot;multipart/alternative&quot;. This is required.</p> </li> <li>attributes <p>A hash reference of attributes from the header, such as a boundary, charset, etc. The keys are attribute names and the values can either be strings or Courriel::HeaderAttribute objects. Values which are strings will be inflated into objects by the constructor.</p> <p>This is optional, and can be an empty hash reference or omitted entirely.</p> </li>
</ul> <h3>$ct-&gt;<b>name()</b></h3>
<p>The header name, usually &quot;Content-Type&quot;.</p> <h3>$ct-&gt;<b>value()</b></h3>
<p>The raw header value.</p> <h3>$ct-&gt;<b>mime_type()</b></h3>
<p>Returns the mime type value passed to the constructor. However, this value will be in all lower-case, regardless of the original casing passed to the constructor.</p> <h3>$ct-&gt;<b>charset()</b></h3>
<p>Returns the charset for the content type, which will be the value found in the &quot;attributes&quot;, if one exists.</p> <h3>$ct-&gt;<b>attributes()</b></h3>
<p>Returns a hash (not a reference) of the attributes passed to the constructor.</p>
<p>Attributes are Courriel::HeaderAttribute objects.</p>
<p>The keys of the hash are all lower case, though the original casing is preserved in the &quot;name()&quot; returned by the Courriel::HeaderAttribute object.</p> <h3>$ct-&gt;<b>is_binary()</b></h3>
<p>Returns true unless the attachment looks like text data. Currently, this means that is has a charset defined and the charset is not &quot;binary&quot;.</p> <h3>$ct-&gt;attribute($key)</h3>
<p>Given a key, returns the named Courriel::HeaderAttribute object. Obviously, this value can be &quot;undef&quot; if the attribute doesn't exist. Name lookup is case-insensitive.</p> <h3>$ct-&gt;attribute_value($key)</h3>
<p>Given a key, returns the named attribute's value as a string. Obviously, this value can be &quot;undef&quot; if the attribute doesn't exist. Name lookup is case-insensitive.</p>
<p>The attribute is a Courriel::HeaderAttribute object.</p> <h3>$ct-&gt;<b>as_header_value()</b></h3>
<p>Returns the object as a string suitable for a header value (but not folded). Note that this uses the original casing of the mime type as passed to the constructor.</p> <h2>EXTENDS</h2>
<p>This class extends Courriel::Header.</p> <h2>ROLES</h2>
<p>This class does the &quot;Courriel::Role::HeaderWithAttributes&quot; role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
