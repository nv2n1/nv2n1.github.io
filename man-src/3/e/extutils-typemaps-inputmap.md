---
title: "ExtUtils::Typemaps::InputMap(3)"
name: "extutils-typemaps-inputmap"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-inputmap/"
description: "ExtUtils::Typemaps::InputMap – Entry in the INPUT section of a typemap"
---

<p>ExtUtils::Typemaps::InputMap – Entry in the INPUT section of a typemap</p> <h2>SYNOPSIS</h2>
<pre><code>  use ExtUtils::Typemaps;
  ...
  my $input = $typemap-&gt;get_input_map('T_NV');
  my $code = $input-&gt;code();
  $input-&gt;code("...");</code></pre><h2>DESCRIPTION</h2>
<p>Refer to ExtUtils::Typemaps for details.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Requires &quot;xstype&quot; and &quot;code&quot; parameters.</p> <h3>code</h3>
<p>Returns or sets the INPUT mapping code for this entry.</p> <h3>xstype</h3>
<p>Returns the name of the XS type of the INPUT map.</p> <h3>cleaned_code</h3>
<p>Returns a cleaned-up copy of the code to which certain transformations have been applied to make it more ANSI compliant.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &quot;&lt;smueller@cpan.org&quot;&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009, 2010, 2011, 2012 Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
