---
title: "Courriel::HeaderAttribute(3)"
name: "courriel-headerattribute"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-headerattribute/"
description: "Courriel::HeaderAttribute – A single attribute belonging to a header"
---

<p>Courriel::HeaderAttribute – A single attribute belonging to a header</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>  my $ct = $headers-&gt;get('Content-Type');
  print $ct-&gt;get_attribute('charset')-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a single attribute belonging to a header. An attribute consists of a name and value, with optional charset and language information.</p> <h2>API</h2>
<p>This class supports the following methods:</p> <h2>Courriel::HeaderAttribute-&gt;new( ... )</h2>
<p>This method creates a new object. It accepts the following parameters:</p>
<ul> <li>name <p>The name of the attribute. This should be a non-empty string.</p> </li> <li>value <p>The value of the attribute. This can be empty.</p> </li> <li>charset <p>The charset for the value. If the value contains any non-ASCII data, this will always be &quot;UTF-8&quot;, otherwise the default is &quot;us-ascii&quot;.</p> </li> <li>language <p>The language for the attribute's value. It should be a valid ISO language code like &quot;en-us&quot; or &quot;zh&quot;. This is optional.</p> </li>
</ul> <h3>$attribute-&gt;<b>name()</b></h3>
<p>The attribute name as passed to the constructor.</p> <h3>$attribute-&gt;<b>value()</b></h3>
<p>The attribute value as passed to the constructor.</p> <h3>$attribute-&gt;<b>charset()</b></h3>
<p>The attribute's charset.</p> <h3>$attribute-&gt;<b>language()</b></h3>
<p>The attribute's language.</p> <h3>$attribute-&gt;<b>as_string()</b></h3>
<p>This returns the attribute in a form suitable for putting in an email. This may involve escaping, quoting, splitting up, and otherwise messing with the value.</p>
<p>If the value needs to be split across continuations, each name/value pair is returned separate by a space, but not folded across multiple lines.</p> <h3>$attribute-&gt;stream_to( output =&gt; $output )</h3>
<p>This method will send the stringified attribute to the specified output. The output can be a subroutine reference, a filehandle, or an object with a &quot;print()&quot; method. The output may be sent as a single string, as a list of strings, or via multiple calls to the output.</p> <h2>ROLES</h2>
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
