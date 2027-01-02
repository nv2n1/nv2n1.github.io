---
title: "XML::Compile::Schema::Specs(3)"
name: "xml-compile-schema-specs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-compile-schema-specs/"
description: "XML::Compile::Schema::Specs – Predefined Schema Information"
---

<p>XML::Compile::Schema::Specs – Predefined Schema Information</p> <h2>SYNOPSIS</h2>
<pre><code> # not for end-users
 use XML::Compile::Schema::Specs;</code></pre><h2>DESCRIPTION</h2>
<p>This package defines the various schema-specifications.</p> <h2>METHODS</h2>
<dl> 
<dt>XML::Compile::Schema::Specs-&gt;<b>builtInType</b>( &lt;$node|undef&gt;, $expanded | &lt;$uri,$local&gt;, %options )</dt> 
<dd>Provide an $expanded (full) type name or an namespace $uri and a $local node name. Returned is a HASH with process information or &quot;undef&quot; if not found.  <pre> -Option         --Default
  json_friendly    &lt;false&gt;
  sloppy_floats    &lt;false&gt;
  sloppy_integers  &lt;false&gt;
    </pre> </dd>
</dl> <dl> 
<dt>json_friendly =&gt; BOOLEAN</dt> 
<dd>The READER is slightly different, to produce output which can be passed on to JSON serializers without need for conversion. Implies &quot;sloppy_floats&quot;.</dd> 
<dt>sloppy_floats =&gt; BOOLEAN</dt> 
<dd>The float types of XML are all quite big, and support NaN, INF, and -INF. Perl's normal floats do not, and therefore Math::BigFloat is used. This, however, is slow. When true, your application will crash on any value which is not understood by Perl's default float... but run much faster.</dd> 
<dt>sloppy_integers =&gt; BOOLEAN</dt> 
<dd>the &lt;integer&gt; types must accept huge integers, which require &quot;Math::BigInt&quot; objects to process. But often, Perl's normal signed 32bit integers suffice... which is good for performance, but not standard compliant.</dd>
</dl> 
<dl> 
<dt>XML::Compile::Schema::Specs-&gt;<b>predefinedSchema</b>($uri)</dt> 
<dd>Return a HASH which contains the schema information for the specified $uri (or undef if it doesn't exist).</dd> 
<dt>XML::Compile::Schema::Specs-&gt;<b>predefinedSchemas</b>()</dt> 
<dd>Returns the uri of all predefined schemas.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of XML-Compile distribution version 1.64, built on October 21, 2024. Website: <i>http://perl.overmeer.net/xml-compile/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2006-2024 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
