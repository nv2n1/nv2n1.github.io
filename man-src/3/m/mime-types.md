---
title: "MIME::Types(3)"
name: "mime-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-types/"
description: "MIME::Types – Definition of MIME types"
---

<p>MIME::Types – Definition of MIME types</p> <h2>INHERITANCE</h2>
<pre> MIME::Types
   is an Exporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use MIME::Types;
  my $mt    = MIME::Types-&gt;new(...);    # MIME::Types object
  my $type  = $mt-&gt;type('text/plain');  # MIME::Type  object
  my $type  = $mt-&gt;mimeTypeOf('gif');
  my $type  = $mt-&gt;mimeTypeOf('picture.jpg');
  my @types = $mt-&gt;httpAccept('text/html, application/json;q=0.1')</code></pre><h2>DESCRIPTION</h2>
<p>&quot;MIME Type&quot; is the old name for &quot;Media Type&quot;. This module dates from 1999, and name changes are painful, so we stuck with the original name.</p>
<p>Media types are used in many applications (for instance as part of e-mail and HTTP traffic) to indicate the type of content which is transmitted. or expected. Read RFC6838 &lt;https://www.rfc-editor.org/rfc/rfc6838&gt; (registrations) and RFC9694 &lt;https://www.rfc-editor.org/rfc/rfc9694&gt; (top-levels) for the specification.</p>
<p>Sometimes detailed knowledge about a mime-type is need, however this module only knows about the file-name extensions which relate to some filetype. It can also be used to produce the right format: types which are not registered at IANA need to use 'x-' prefixes.</p>
<p>This object administers a huge list of known mime-types, combined from various sources. For instance, it contains <b>all IANA</b> types and the knowledge of Apache. Probably the most complete table on the net!</p> <h3>MIME::Types and daemons (fork)</h3>
<p>If your program uses fork (usually for a daemon), then you want to have the type table initialized before you start forking. So, first call</p>

<pre>  my $mt = MIME::Types-&gt;new;
</pre>
<p>Later, each time you create this object (you may, of course, also reuse the object you create here) you will get access to <b>the same global table</b> of types.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new &quot;MIME::Types&quot; object which manages the data. In the current implementation, it does not matter whether you create this object often within your program, but in the future this may change.  <pre> -Option         --Default
  db_file          &lt;installed source&gt;
  only_complete    &lt;C&lt;false&gt;&gt;
  only_iana        &lt;C&lt;false&gt;&gt;
  skip_extensions  &lt;C&lt;false&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>db_file =&gt; FILENAME</dt> 
<dd>The location of the database which contains the type information. Only the first instantiation of this object will have this parameter obeyed. <p>[2.10] This parameter can be globally overruled via the &quot;PERL_MIME_TYPE_DB&quot; environment variable, which may be needed in case of PAR or other tricky installations. For PAR, you probably set this environment variable to &quot;inc/lib/MIME/types.db&quot;</p> </dd> 
<dt>only_complete =&gt; BOOLEAN</dt> 
<dd>Only include complete MIME type definitions: requires at least one known extension. This will reduce the number of entries --and with that the amount of memory consumed-- considerably. <p>In your program you have to decide: the first time that you call the creator (&quot;new&quot;) determines whether you get the full or the partial information.</p> </dd> 
<dt>only_iana =&gt; BOOLEAN</dt> 
<dd>Only load the types which are currently known by IANA.</dd> 
<dt>skip_extensions =&gt; BOOLEAN</dt> 
<dd>Do not load the table to map extensions to types, which is quite large.</dd>
</dl>  <h3>Knowledge</h3>
<dl> 
<dt>$obj-&gt;<b>addType</b>($type, ...)</dt> 
<dd>Add one or more TYPEs to the set of known types. Each TYPE is a &quot;MIME::Type&quot; which must be experimental: either the main-type or the sub-type must start with &quot;x-&quot;. <p>Please inform the maintainer of this module when registered types are missing. Before version MIME::Types version 1.14, a warning was produced when an unknown IANA type was added. This has been removed, because some people need that to get their application to work locally... broken applications...</p> </dd> 
<dt>$obj-&gt;<b>extensions</b>()</dt> 
<dd>Returns a list of all defined extensions.</dd> 
<dt>$obj-&gt;<b>listTypes</b>()</dt> 
<dd>Returns a list of all defined mime-types by name only. This will <b>not</b> instantiate MIME::Type objects. See <b>types()</b></dd> 
<dt>$obj-&gt;<b>mimeTypeOf</b>($filename)</dt> 
<dd>Returns the &quot;MIME::Type&quot; object which belongs to the FILENAME (or simply its filename extension) or &quot;undef&quot; if the file type is unknown. The extension is used and considered case-insensitive. <p>In some cases, more than one type is known for a certain filename extension. In that case, the preferred one is taken (for an unclear definition of preference)</p> <p>» example: use of <b>mimeTypeOf()</b></p>  <pre>  my $types = MIME::Types-&gt;new;
  my $mime = $types-&gt;mimeTypeOf('gif');
  my $mime = $types-&gt;mimeTypeOf('picture.jpg');
  print $mime-&gt;isBinary;
    </pre> </dd> 
<dt>$obj-&gt;<b>type</b>($string)</dt> 
<dd>Returns the &quot;MIME::Type&quot; which describes the type related to STRING. [2.00] Only one type will be returned. <p>[before 2.00] One type may be described more than once. Different extensions may be in use for this type, and different operating systems may cause more than one &quot;MIME::Type&quot; object to be defined. In scalar context, only the first is returned.</p> </dd> 
<dt>$obj-&gt;<b>types</b>()</dt> 
<dd>Returns a list of all defined mime-types. For reasons of backwards compatibility, this will instantiate MIME::Type objects, which will be returned. See <b>listTypes()</b>.</dd>
</dl> <h3>HTTP support</h3>
<dl> 
<dt>$obj-&gt;<b>httpAccept</b>($header)</dt> 
<dd>[2.07] Decompose a typical HTTP-Accept header, and sort it based on the included priority information. Returned is a sorted list of type names, where the highest priority type is first. The list may contain '*/*' (accept any) or a '*' as subtype. <p>Ill-formated typenames are ignored. On equal qualities, the order is kept. See RFC2616 section 14.1</p> <p>» example:</p>  <pre>  my @types = $types-&gt;httpAccept('text/html, application/json;q=0.9');
    </pre> </dd> 
<dt>$obj-&gt;<b>httpAcceptBest</b>($accept|\@types, @have)</dt> 
<dd>[2.07] The $accept string is processed via <b>httpAccept()</b> to order the types on preference. You may also provide a list of ordered @types which may have been the result of that method, called earlier. <p>As second parameter, you pass a LIST of types you @have to offer. Those need to be MIME::Type objects. The preferred type will get selected. When none of these are accepted by the client, this will return &quot;undef&quot;. It should result in a 406 server response.</p> <p>» example:</p>  <pre>  my $accept = $req-&gt;header('Accept');
  my @have   = map $mt-&gt;type($_), qw[text/plain text/html];
  my @ext    = $mt-&gt;httpAcceptBest($accept, @have);
    </pre> </dd> 
<dt>$obj-&gt;<b>httpAcceptSelect</b>($accept|\@types, @filenames|\@filenames)</dt> 
<dd>[2.07] Like <b>httpAcceptBest()</b>, but now we do not return a pair with mime-type and filename, not just the type. If $accept is &quot;undef&quot;, the first filename is returned. <p>» example:</p>  <pre>  use HTTP::Status ':constants';
  use File::Glob   'bsd_glob';    # understands blanks in filename
  my @filenames   = bsd_glob &quot;$imagedir/$fnbase.*;
  my $accept      = $req-&gt;header('Accept');
  my ($fn, $mime) = $mt-&gt;httpAcceptSelect($accept, @filenames);
  my $code        = defined $mime ? HTTP_NOT_ACCEPTABLE : HTTP_OK;
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>The next functions are provided for backward compatibility with MIME::Types versions [0.06] and below. This code originates from Jeff Okamoto <i>okamoto@corp.hp.com</i> and others.</p>
<dl> 
<dt><b>by_mediatype</b>(TYPE)</dt> 
<dd>This function takes a media type and returns a list or anonymous array of anonymous three-element arrays whose values are the file name suffix used to identify it, the media type, and a content encoding. <p>&quot;TYPE&quot; can be a full type name (contains '/', and will be matched in full), a partial type (which is used as regular expression) or a real regular expression.</p> </dd> 
<dt><b>by_suffix</b>(FILENAME|SUFFIX)</dt> 
<dd>Like &quot;mimeTypeOf&quot;, but does not return an &quot;MIME::Type&quot; object. If the file +type is unknown, both the returned media type and encoding are empty strings. <p>» example: use of function <b>by_suffix()</b></p>  <pre>  use MIME::Types 'by_suffix';
  my ($mediatype, $encoding) = by_suffix('image.gif');
  my $refdata = by_suffix('image.gif');
  my ($mediatype, $encoding) = @$refdata;
    </pre> </dd> 
<dt><b>import_mime_types</b>()</dt> 
<dd>This method has been removed: mime-types are only useful if understood by many parties. Therefore, the IANA assigns names which can be used. In the table kept by this &quot;MIME::Types&quot; module all these names, plus the most often used temporary names are kept. When names seem to be missing, please contact the maintainer for inclusion.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of MIME-Types version 2.30, built on December 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 1999-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
