---
title: "ExtUtils::Typemaps::Type(3)"
name: "extutils-typemaps-type"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-type/"
description: "ExtUtils::Typemaps::Type – Entry in the TYPEMAP section of a typemap"
---

<p>ExtUtils::Typemaps::Type – Entry in the TYPEMAP section of a typemap</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps;
  ...
  my $type = $typemap-&gt;get_type_map('char*');
  my $input = $typemap-&gt;get_input_map($type-&gt;xstype);</code></pre><h2>DESCRIPTION</h2>
<p>Refer to ExtUtils::Typemaps for details. Object associates &quot;ctype&quot; with &quot;xstype&quot;, which is the index into the in- and output mapping tables.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Requires &quot;xstype&quot; and &quot;ctype&quot; parameters.</p>
<p>Optionally takes &quot;prototype&quot; parameter. Note however that the method to get/set the value is called &quot;proto&quot; rather than &lt;prototype&gt;.</p> <h3>proto</h3>
<p>Returns or sets the prototype.</p> <h3>xstype</h3>
<p>Returns the name of the XS type that this C type is associated to.</p> <h3>ctype</h3>
<p>Returns the name of the C type as it was set on construction.</p> <h3>tidy_ctype</h3>
<p>Returns the canonicalized name of the C type.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &quot;&lt;smueller@cpan.org&quot;&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, 2010, 2011, 2012 Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
