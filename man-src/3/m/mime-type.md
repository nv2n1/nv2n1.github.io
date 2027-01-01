---
title: "MIME::Type(3)"
name: "mime-type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-type/"
description: "MIME::Type – description of one MIME type"
---

<p>MIME::Type – description of one MIME type</p> <h2>SYNOPSIS</h2>
<pre><code>  use MIME::Types;
  my $mimetypes = MIME::Types-&gt;new;
  my MIME::Type $plaintext = $mimetypes-&gt;type('text/plain');
  print $plaintext-&gt;mediaType;   # text
  print $plaintext-&gt;subType;     # plain
  my @ext = $plaintext-&gt;extensions;
  print "@ext"                   # txt asc c cc h hh cpp
  print $plaintext-&gt;encoding     # 8bit
  if($plaintext-&gt;isBinary)       # false
  if($plaintext-&gt;isText)         # true
  if($plaintext-&gt;equals('text/plain') {...}
  if($plaintext eq 'text/plain') # same
  print MIME::Type-&gt;simplified('x-appl/x-zip') #  'appl/zip'</code></pre><h2>DESCRIPTION</h2>
<p>MIME types are used in MIME entities, for instance as part of e-mail and HTTP traffic. Sometimes real knowledge about a mime-type is need. Objects of &quot;MIME::Type&quot; store the information on one such type.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>The stringification (use of the object in a place where a string is required) will result in the type name, the same as <b>type()</b> returns. <p>» example: use of stringification</p>  <pre>  my $mime = MIME::Type-&gt;new('text/html');
  print &quot;$mime\n&quot;;   # explicit stringification
  print $mime;       # implicit stringification
    </pre> </dd> 
<dt>overload: <b>==</b> numerical comparison</dt> 
<dd>Compare whether the <b>type()</b> of the objects is the same.</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>When a MIME::Type object is compared to either a string or another MIME::Type, the <b>equals()</b> method is called. Comparison is smart, which means that it extends common string comparison with some features which are defined in the related RFCs.</dd>
</dl> <h2>METHODS</h2> <h3>Initiation</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create (<i>instantiate</i>) a new MIME::Type object which manages one mime type.  <pre> -Option    --Default
  charset     undef
  encoding    &lt;depends on type&gt;
  extensions  []
  simplified  &lt;derived from type&gt;
  system      undef
  type        &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; $charset</dt> 
<dd>Specify the default charset for this type.</dd> 
<dt>encoding =&gt; '7bit'|'8bit'|'base64'|'quoted-printable'</dt> 
<dd>How must this data be encoded to be transported safely. The default depends on the type: mimes with as main type &quot;text/&quot; will default to &quot;quoted-printable&quot; and all other to &quot;base64&quot;.</dd> 
<dt>extensions =&gt; REF-ARRAY</dt> 
<dd>An array of extensions which are using this mime.</dd> 
<dt>simplified =&gt; STRING</dt> 
<dd>The mime types main- and sub-label can both start with &quot;x-&quot;, to indicate that is a non-registered name. Of course, after registration this flag can disappear which adds to the confusion. The simplified string has the &quot;x-&quot; thingies removed and are translated to lower-case.</dd> 
<dt>system =&gt; REGEX</dt> 
<dd>Regular expression which defines for which systems this rule is valid. The REGEX is matched on $^O.</dd> 
<dt>type =&gt; STRING</dt> 
<dd>The type which is defined here. It consists of a <i>type</i> and a <i>sub-type</i>, both case-insensitive. This module will return lower-case, but accept upper-case.</dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>[2.28] RFC6657 prescribes that IANA registrations for text category types explicitly state their default character-set. MIME-Types contains a manually produced list of these defaults. <p>This method may also return &quot;_REQUIRED&quot;, when there is no default, or &quot;_FRAMED&quot; when the charset is determined by the content.</p> </dd> 
<dt>$obj-&gt;<b>encoding</b>()</dt> 
<dd>Returns the type of encoding which is required to transport data of this type safely.</dd> 
<dt>$obj-&gt;<b>extensions</b>()</dt> 
<dd>Returns a list of extensions which are known to be used for this mime type.</dd> 
<dt>$any-&gt;<b>simplified</b>( [$string] )</dt> 
<dd>Returns the simplified mime type for this object or the specified STRING. Mime type names can get officially registered. Until then, they have to carry an &quot;x-&quot; preamble to indicate that. Of course, after recognition, the &quot;x-&quot; can disappear. In many cases, we prefer the simplified version of the type. <p>» example: results of <b>simplified()</b></p>  <pre>  my $mime = MIME::Type-&gt;new(type =&gt; 'x-appl/x-zip');
  print $mime-&gt;simplified;                     # 'appl/zip'
  print $mime-&gt;simplified('text/PLAIN');       # 'text/plain'
  print MIME::Type-&gt;simplified('x-xyz/x-abc'); # 'xyz/abc'
    </pre> </dd> 
<dt>$obj-&gt;<b>system</b>()</dt> 
<dd>Returns the regular expression which can be used to determine whether this type is active on the system where you are working on.</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Returns the long type of this object, for instance 'text/plain'</dd>
</dl> <h3>Knowledge</h3>
<dl> 
<dt>$obj-&gt;<b>defaultCharset</b>()</dt> 
<dd>[2.29] As per RFC6657, all &quot;text/*&quot; types must either specify a default charset in its IANA registration, or require the charset parameter. Non-text types may require a charset as well. <p>It is hard to extract this information from the IANA registration files automagically, so is manually maintained.</p> <p>» example: default charset use</p>  <pre>   $charset //= $type-&gt;defaultCharset // 'utf-8';
    </pre> </dd> 
<dt>$obj-&gt;<b>equals</b>($string|$mime)</dt> 
<dd>Compare this mime-type object with a type as $string or other $mime type object. In case of a $string, simplification will take place.</dd> 
<dt>$obj-&gt;<b>isAscii</b>()</dt> 
<dd>Old name for <b>isText()</b>.</dd> 
<dt>$obj-&gt;<b>isBinary</b>()</dt> 
<dd>Returns &quot;true&quot; when the type is not known to be text. See <b>isText()</b>.</dd> 
<dt>$obj-&gt;<b>isExperimental</b>()</dt> 
<dd>[2.00] Return &quot;true&quot; when the type is defined for experimental use; the subtype starts with &quot;x.&quot;</dd> 
<dt>$obj-&gt;<b>isPersonal</b>()</dt> 
<dd>[2.00] Return &quot;true&quot; when the type is defined by a person for private use; the subtype starts with &quot;prs.&quot;</dd> 
<dt>$obj-&gt;<b>isRegistered</b>()</dt> 
<dd>Mime-types which are not registered by IANA nor defined in RFCs shall start with an &quot;x-&quot;. This counts for as well the media-type as the sub-type. In case either one of the types starts with &quot;x-&quot; this method will return &quot;false&quot;.</dd> 
<dt>$obj-&gt;<b>isSignature</b>()</dt> 
<dd>Returns &quot;true&quot; when the type is in the list of known signatures.</dd> 
<dt>$obj-&gt;<b>isText</b>()</dt> 
<dd>[2.05] All types which may have the charset attribute, are text. However, there is currently no record of attributes in this module... so we guess.</dd> 
<dt>$obj-&gt;<b>isVendor</b>()</dt> 
<dd>[2.00] Return &quot;true&quot; when the type is defined by a vendor; the subtype starts with &quot;vnd.&quot;</dd> 
<dt>$obj-&gt;<b>mediaType</b>()</dt> 
<dd>The media type of the simplified mime. For 'text/plain' it will return 'text'. <p>For historical reasons, the 'mainType' method still can be used to retrieve the same value. However, that method is deprecated.</p> </dd> 
<dt>$obj-&gt;<b>subType</b>()</dt> 
<dd>The sub type of the simplified mime. For 'text/plain' it will return 'plain'.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Type parameter is obligatory.</dt> 
<dd>When a MIME::Type object is created, the type itself must be specified with the &quot;type&quot; option flag. Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of MIME-Types version 2.30, built on December 08, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 1999-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
