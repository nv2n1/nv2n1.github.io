---
title: "LWP::MediaTypes(3)"
name: "lwp-mediatypes"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-mediatypes/"
description: "LWP::MediaTypes – guess media type for a file or a URL"
---

<p>LWP::MediaTypes – guess media type for a file or a URL</p> <h2>SYNOPSIS</h2>
<pre><code> use LWP::MediaTypes qw(guess_media_type);
 $type = guess_media_type("/tmp/foo.gif");</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functions for handling media (also known as MIME) types and encodings. The mapping from file extensions to media types is defined by the <i>media.types</i> file. If the <i>~/.media.types</i> file exists it is used instead. For backwards compatibility we will also look for <i>~/.mime.types</i>.</p>
<p>The following functions are exported by default:</p>
<dl> 
<dt>guess_media_type( $filename )</dt> 
 
<dt>guess_media_type( $uri )</dt> 
 
<dt>guess_media_type( $filename_or_object, $header_to_modify )</dt> 
<dd>This function tries to guess media type and encoding for a file or objects that support the a &quot;path&quot; or &quot;filename&quot; method, eg, URI or File::Temp objects. When an object does not support either method, it will be stringified to determine the filename. It returns the content type, which is a string like &quot;text/html&quot;. In array context it also returns any content encodings applied (in the order used to encode the file). You can pass a URI object reference, instead of the file name. <p>If the type can not be deduced from looking at the file name, then <b>guess_media_type()</b> will let the &quot;-T&quot; Perl operator take a look. If this works (and &quot;-T&quot; returns a TRUE value) then we return <i>text/plain</i> as the type, otherwise we return <i>application/octet-stream</i> as the type.</p> <p>The optional second argument should be a reference to a HTTP::Headers object or any object that implements the $obj-&gt;header method in a similar way. When it is present the values of the 'Content-Type' and 'Content-Encoding' will be set for this header.</p> </dd> 
<dt>media_suffix( $type, ... )</dt> 
<dd>This function will return all suffixes that can be used to denote the specified media type(s). Wildcard types can be used. In a scalar context it will return the first suffix found. Examples:  <pre>  @suffixes = media_suffix('image/*', 'audio/basic');
  $suffix = media_suffix('text/html');
    </pre> </dd>
</dl>
<p>The following functions are only exported by explicit request:</p>
<dl> 
<dt>add_type( $type, @exts )</dt> 
<dd>Associate a list of file extensions with the given media type. Example:  <pre>    add_type(&quot;x-world/x-vrml&quot; =&gt; qw(wrl vrml));
    </pre> </dd> 
<dt>add_encoding( $type, @ext )</dt> 
<dd>Associate a list of file extensions with an encoding type. Example:  <pre> add_encoding(&quot;x-gzip&quot; =&gt; &quot;gz&quot;);
    </pre> </dd> 
<dt>read_media_types( @files )</dt> 
<dd>Parse media types files and add the type mappings found there. Example:  <pre>    read_media_types(&quot;conf/mime.types&quot;);
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 1995-1999 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
