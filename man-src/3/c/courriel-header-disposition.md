---
title: "Courriel::Header::Disposition(3)"
name: "courriel-header-disposition"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-header-disposition/"
description: "Courriel::Header::Disposition – The content disposition for an email part"
---

<p>Courriel::Header::Disposition – The content disposition for an email part</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>    my $disp = $part-&gt;content_disposition();
    print $disp-&gt;is_inline();
    print $disp-&gt;is_attachment();
    print $disp-&gt;filename();
    my %attr = $disp-&gt;attributes();
    while ( my ( $k, $v ) = each %attr ) {
        print "$k =&gt; $v\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the contents of a &quot;Content-Disposition&quot; header attached to an email part. Such headers indicate whether or not a part should be considered an attachment or should be displayed to the user directly. This header may also include information about the attachment's filename, creation date, etc.</p>
<p>Here are some typical headers:</p>

<pre>  Content-Disposition: inline
  Content-Disposition: multipart/alternative; boundary=abcdefghijk
  Content-Disposition: attachment; filename=&quot;Filename.jpg&quot;
  Content-Disposition: attachment; filename=&quot;foo-bar.jpg&quot;;
    creation-date=&quot;Tue, 31 May 2011 09:41:13 -0700&quot;
</pre> <h2>API</h2>
<p>This class supports the following methods:</p> <h3>Courriel::Header::Disposition-&gt;new_from_value( ... )</h3>
<p>This takes two parameters, &quot;name&quot; and &quot;value&quot;. The &quot;name&quot; is optional, and defaults to &quot;Content-Disposition&quot;.</p>
<p>The &quot;value&quot; is parsed and split up into the disposition and attributes.</p> <h3>Courriel::Header::Disposition-&gt;new( ... )</h3>
<p>This method creates a new object. It accepts the following parameters:</p>
<ul> <li>name <p>This defaults to 'Content-Type'.</p> </li> <li>value <p>This is the full header value.</p> </li> <li>disposition <p>This should usually either be &quot;inline&quot; or &quot;attachment&quot;.</p> <p>In theory, the RFCs allow other values.</p> </li> <li>attributes <p>A hash reference of attributes from the header, such as a filename, creation date, size, etc. The keys are attribute names and the values can either be strings or Courriel::HeaderAttribute objects. Values which are strings will be inflated into objects by the constructor.</p> <p>This is optional, and can be an empty hash reference or omitted entirely.</p> </li>
</ul> <h3>$ct-&gt;<b>name()</b></h3>
<p>The header name, usually &quot;Content-Disposition&quot;.</p> <h3>$ct-&gt;<b>value()</b></h3>
<p>The raw header value.</p> <h3>$disp-&gt;<b>disposition()</b></h3>
<p>Returns the disposition value passed to the constructor.</p> <h3>$disp-&gt;<b>is_inline()</b></h3>
<p>Returns true if the disposition is not equal to &quot;attachment&quot;.</p> <h3>$disp-&gt;<b>is_attachment()</b></h3>
<p>Returns true if the disposition is equal to &quot;attachment&quot;.</p> <h3>$disp-&gt;<b>filename()</b></h3>
<p>Returns the filename found in the attributes, or &quot;undef&quot;.</p> <h3>$disp-&gt;<b>creation_datetime()</b>, $disp-&gt;<b>last_modified_datetime()</b>, $disp-&gt;<b>read_datetime()</b></h3>
<p>These methods look for a corresponding attribute (&quot;creation-date&quot;, etc.) and return a DateTime object representing that attribute's value, if it exists.</p> <h3>$disp-&gt;<b>attributes()</b></h3>
<p>Returns a hash (not a reference) of the attributes passed to the constructor.</p>
<p>Attributes are Courriel::HeaderAttribute objects.</p>
<p>The keys of the hash are all lower case, though the original casing is preserved in the &quot;name()&quot; returned by the Courriel::HeaderAttribute object.</p> <h3>$disp-&gt;attribute($key)</h3>
<p>Given a key, returns the named Courriel::HeaderAttribute object. Obviously, this value can be &quot;undef&quot; if the attribute doesn't exist. Name lookup is case-insensitive.</p> <h3>$disp-&gt;attribute_value($key)</h3>
<p>Given a key, returns the named attribute's value as a string. Obviously, this value can be &quot;undef&quot; if the attribute doesn't exist. Name lookup is case-insensitive.</p>
<p>The attribute is a Courriel::HeaderAttribute object.</p> <h3>$disp-&gt;<b>as_header_value()</b></h3>
<p>Returns the object as a string suitable for a header value (but not folded).</p> <h2>EXTENDS</h2>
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
