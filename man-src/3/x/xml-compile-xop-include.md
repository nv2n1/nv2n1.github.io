---
title: "XML::Compile::XOP::Include(3)"
name: "xml-compile-xop-include"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-xop-include/"
description: "XML::Compile::XOP::Include – Represents one XOP node."
---

<p>XML::Compile::XOP::Include – Represents one XOP node.</p> <h2>SYNOPSIS</h2>
<pre><code>  # See also SYNOPSIS of XML::Compile::XOP
  my $xop       = XML::Compile::XOP-&gt;new;
  my $xop_image = $xop-&gt;bytes($binary_image);
  my $answer    = $call-&gt;(image =&gt; $xop_image);</code></pre><h2>DESCRIPTION</h2>
<p>Represents one data-set which will be represented as separate (binary) object during transport. This can only be used on data fields which are base64Binary.</p>
<p>YOU SHOULD NOT instantiate this kind of objects directly, but use the XML::Compile::XOP method to create them.</p>
<p>The object is overloaded to produce the contained data when a scalar is required, for instance when you call functions like &quot;length&quot;. This means that, hopefully, the end-user does not see much of a difference between data which is transported inline or packaged separately.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>XML::Compile::XOP::Include-&gt;<b>fromMime</b>($object)</dt> 
<dd>Collect the data from a HTTP::Message object.</dd> 
<dt>XML::Compile::XOP::Include-&gt;<b>new</b>(%options)</dt> 
<dd>You have to specify either a &quot;file&quot; or &quot;byte&quot; source. Otherwise, the constructor will return &quot;undef&quot;.  <pre> -Option--Default
  bytes   undef
  cid     &lt;required&gt;
  file    undef
  type    &lt;required&gt;
  xmime   &lt;required&gt;
  xop     &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>bytes =&gt; STRING|SCALAR</dt> 
<dd>Take the data from a STRING of reference.</dd> 
<dt>cid =&gt; STRING</dt> 
<dd>The Content-ID of the binary attachment.</dd> 
<dt>file =&gt; FILENAME|FILEHANDLE</dt> 
<dd>Take the data from the specified file.</dd> 
<dt>type =&gt; MIMETYPE</dt> 
<dd>The MIME-Type of the data.</dd> 
<dt>xmime =&gt; VERSION</dt> 
 
<dt>xop =&gt; VERSION</dt> 

</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>cid</b>()</dt> 
<dd>Returns the Content-ID.</dd> 
<dt>$obj-&gt;<b>content</b>( [$byref] )</dt> 
<dd>Returns the content, when $byref (boolean) is true, then the value is returned by reference.</dd> 
<dt>$obj-&gt;<b>contentCharset</b>()</dt> 
<dd>Returns the character set, as provided by the Content-Type header.</dd> 
<dt>$obj-&gt;<b>contentType</b>()</dt> 
<dd>Returns the media type included in the Content-Type header.</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Returns the content as string in Perl internal encoding.</dd>
</dl> <h3>Processing</h3>
<dl> 
<dt>$obj-&gt;<b>mimePart</b>( [$headers] )</dt> 
<dd>Produce the message part which contains a normal mime representation of a binary file. You may provide an initial $headers (HTTP::Headers) object, or an ARRAY of headers to instantiate such an object.</dd> 
<dt>$obj-&gt;<b>write</b>($filename|$fh)</dt> 
<dd>Write the content to the specified FILE.</dd> 
<dt>$obj-&gt;<b>xmlNode</b>($document, $path, $tag)</dt> 
<dd>The $document will be used to construct the node from. The $path is an indicator for the location of the node within the data structure (used in error messages). The $tag is the prefixed name for the node to be created. <p>Returned is an XML node to be included in the output tree.</p> </dd>
</dl> <h2>OVERLOAD</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b></dt> 
<dd>This object stringifies to its binary content.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile-SOAP distribution version 3.28, built on August 01, 2022. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2022 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
