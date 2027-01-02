---
title: "Courriel::Header(3)"
name: "courriel-header"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-header/"
description: "Courriel::Header – A single header's name and value"
---

<p>Courriel::Header – A single header's name and value</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>  my $subject = $headers-&gt;get('subject');
  print $subject-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a single header, which consists of a name and value.</p> <h2>API</h2>
<p>This class supports the following methods:</p> <h2>Courriel::Header-&gt;new( ... )</h2>
<p>This method requires two attributes, &quot;name&quot; and &quot;value&quot;. Both must be strings. The &quot;name&quot; cannot be empty, but the &quot;value&quot; can.</p> <h3>$header-&gt;<b>name()</b></h3>
<p>The header name as passed to the constructor.</p> <h3>$header-&gt;<b>value()</b></h3>
<p>The header value as passed to the constructor.</p> <h3>$header-&gt;as_string( charset =&gt; $charset )</h3>
<p>Returns the header name and value with any necessary MIME encoding and folding.</p>
<p>The &quot;charset&quot; parameter specifies what character set to use for MIME-encoding non-ASCII values. This defaults to &quot;utf8&quot;. The charset name must be one recognized by the Encode module.</p> <h3>$header-&gt;stream_to( output =&gt; $output, charset =&gt; ... )</h3>
<p>This method will send the stringified header to the specified output. The output can be a subroutine reference, a filehandle, or an object with a &quot;print()&quot; method. The output may be sent as a single string, as a list of strings, or via multiple calls to the output.</p>
<p>See the &quot;as_string()&quot; method for documentation on the &quot;charset&quot; parameter.</p> <h2>ROLES</h2>
<p>This class does the &quot;Courriel::Role::Streams&quot; role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
