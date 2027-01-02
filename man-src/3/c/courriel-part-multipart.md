---
title: "Courriel::Part::Multipart(3)"
name: "courriel-part-multipart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-part-multipart/"
description: "Courriel::Part::Multipart – A part which contains other parts"
---

<p>Courriel::Part::Multipart – A part which contains other parts</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>  my $headers = $part-&gt;headers;
  my $ct = $part-&gt;content_type;
  for my $subpart ( $part-&gt;parts ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a multipart email part which contains other parts.</p> <h2>API</h2>
<p>This class provides the following methods:</p> <h3>Courriel::Part::Multipart-&gt;new( ... )</h3>
<p>This method creates a new part object. It accepts the following parameters:</p>
<ul> <li>parts <p>An array reference of part objects (either Single or Multipart). This is required, but could be empty.</p> </li> <li>content_type <p>A Courriel::Header::ContentType object. This defaults to one with a mime type of &quot;multipart/mixed&quot;.</p> </li> <li>boundary <p>The part boundary. If none is provided, a unique value will be generated.</p> </li> <li>preamble <p>Content that appears before the first part boundary. This will be seen by email clients that don't understand multipart messages.</p> </li> <li>epilogue <p>Content that appears after the final part boundary. The spec allows for this, but it's probably not very useful.</p> </li> <li>headers <p>A Courriel::Headers object containing headers for this part.</p> </li>
</ul> <h3>$part-&gt;<b>parts()</b></h3>
<p>Returns an array (not a reference) of the parts this part contains.</p> <h3>$part-&gt;<b>part_count()</b></h3>
<p>Returns the number of parts this part contains.</p> <h3>$part-&gt;<b>boundary()</b></h3>
<p>Returns the part boundary.</p> <h3>$part-&gt;<b>mime_type()</b></h3>
<p>Returns the mime type for this part.</p> <h3>$part-&gt;<b>content_type()</b></h3>
<p>Returns the Courriel::Header::ContentType object for this part.</p> <h3>$part-&gt;<b>headers()</b></h3>
<p>Returns the Courriel::Headers object for this part.</p> <h3>$part-&gt;<b>is_inline()</b>, $part-&gt;<b>is_attachment()</b></h3>
<p>These methods always return false, but exist for the sake of providing a consistent API between Single and Multipart part objects.</p> <h3>$part-&gt;<b>is_multipart()</b></h3>
<p>Returns true.</p> <h3>$part-&gt;<b>preamble()</b></h3>
<p>The preamble as passed to the constructor.</p> <h3>$part-&gt;<b>epilogue()</b></h3>
<p>The epilogue as passed to the constructor.</p> <h3>$part-&gt;<b>container()</b></h3>
<p>Returns the Courriel or Courriel::Part::Multipart object to which this part belongs, if any. This is set when the part is added to another object.</p> <h3>$part-&gt;stream_to( output =&gt; $output )</h3>
<p>This method will send the stringified part to the specified output. The output can be a subroutine reference, a filehandle, or an object with a &quot;print()&quot; method. The output may be sent as a single string, as a list of strings, or via multiple calls to the output.</p> <h3>$part-&gt;<b>as_string()</b></h3>
<p>Returns the part as a string, along with its headers. Lines will be terminated with &quot;\r\n&quot;.</p> <h2>ROLES</h2>
<p>This class does the &quot;Courriel::Role::Part&quot; and &quot;Courriel::Role::Streams&quot; roles.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Courriel/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Courriel can be found at &lt;https://github.com/houseabsolute/Courriel&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
