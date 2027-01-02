---
title: "Courriel::Part::Single(3)"
name: "courriel-part-single"
section: "3"
letter: "c"
url: "/docs/linux/man/3-courriel-part-single/"
description: "Courriel::Part::Single – A part which does not contain other parts, only content"
---

<p>Courriel::Part::Single – A part which does not contain other parts, only content</p> <h2>VERSION</h2>
<p>version 0.49</p> <h2>SYNOPSIS</h2>
<pre><code>  my $headers = $part-&gt;headers;
  my $ct = $part-&gt;content_type;
  my $content = $part-&gt;content;
  print ${$content};</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a single part that does not contain other parts, just content.</p> <h2>API</h2>
<p>This class provides the following methods:</p> <h3>Courriel::Part::Single-&gt;new( ... )</h3>
<p>This method creates a new part object. It accepts the following parameters:</p>
<ul> <li>content <p>This can either be a string or a reference to a scalar. It should be a character string, <i>not</i> a byte string.</p> <p>If you pass a reference, then the scalar underlying the reference may be modified, so don't pass in something you don't want modified.</p> </li> <li>encoded_content <p>This can either be a string or a reference to a scalar.</p> <p>If you pass a reference, then the scalar underlying the reference may be modified, so don't pass in something you don't want modified.</p> </li> <li>content_type <p>A Courriel::Header::ContentType object. This will default to one with the mime type &quot;text/plain&quot;.</p> </li> <li>disposition <p>A Courriel::Header::Disposition object representing this part's content disposition. This will default to &quot;inline&quot; with no other attributes.</p> </li> <li>encoding <p>The Content-Transfer-Encoding for this part. This defaults to the value found in the part's headers, or &quot;8bit&quot; if no header is found.</p> </li> <li>headers <p>A Courriel::Headers object containing headers for this part.</p> </li>
</ul>
<p>You must pass a &quot;content&quot; or &quot;encoded_content&quot; value when creating a new part, but there's really no point in passing both.</p>
<p>It is strongly recommended that you pass a &quot;content&quot; parameter and letting this module do the encoding for you internally.</p> <h3>$part-&gt;<b>content()</b></h3>
<p>This returns returns the decoded content for the part. It will be in Perl's native utf-8 encoding, decoded from whatever character set the content is in.</p> <h3>$part-&gt;<b>encoded_content()</b></h3>
<p>This returns returns the encoded content for the part.</p> <h3>$part-&gt;<b>mime_type()</b></h3>
<p>Returns the mime type for this part.</p> <h3>$part-&gt;<b>has_charset()</b></h3>
<p>Return true if the part has a charset defined. Binary attachments will usually not have this defined.</p> <h3>$part-&gt;<b>charset()</b></h3>
<p>Returns the charset for this part.</p> <h3>$part-&gt;<b>is_inline()</b>, $part-&gt;<b>is_attachment()</b></h3>
<p>These methods return boolean values based on the part's content disposition.</p> <h3>$part-&gt;<b>filename()</b></h3>
<p>Returns the filename from the part's content disposition, if any.</p> <h3>$part-&gt;<b>content_type()</b></h3>
<p>Returns the Courriel::Header::ContentType object for this part.</p> <h3>$part-&gt;<b>disposition()</b></h3>
<p>Returns the Courriel::Header::Disposition object for this part.</p> <h3>$part-&gt;<b>encoding()</b></h3>
<p>Returns the encoding for the part.</p> <h3>$part-&gt;<b>headers()</b></h3>
<p>Returns the Courriel::Headers object for this part.</p> <h3>$part-&gt;<b>is_multipart()</b></h3>
<p>Returns false.</p> <h3>$part-&gt;<b>container()</b></h3>
<p>Returns the Courriel or Courriel::Part::Multipart object to which this part belongs, if any. This is set when the part is added to another object.</p> <h3>$part-&gt;<b>content_ref()</b></h3>
<p>This returns returns a reference to a scalar containing the decoded content for the part.</p> <h3>$part-&gt;<b>encoded_content_ref()</b></h3>
<p>This returns returns a reference to a scalar containing the encoded content for the part, without any decoding.</p> <h3>$part-&gt;<b>as_string()</b></h3>
<p>Returns the part as a string, along with its headers. Lines will be terminated with &quot;\r\n&quot;.</p> <h3>$part-&gt;stream_to( output =&gt; $output )</h3>
<p>This method will send the stringified part to the specified output. The output can be a subroutine reference, a filehandle, or an object with a &quot;print()&quot; method. The output may be sent as a single string, as a list of strings, or via multiple calls to the output.</p> <h2>ROLES</h2>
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
