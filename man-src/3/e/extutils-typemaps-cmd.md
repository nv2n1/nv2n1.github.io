---
title: "ExtUtils::Typemaps::Cmd(3)"
name: "extutils-typemaps-cmd"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-typemaps-cmd/"
description: "ExtUtils::Typemaps::Cmd – Quick commands for handling typemaps"
---

<p>ExtUtils::Typemaps::Cmd – Quick commands for handling typemaps</p> <h2>SYNOPSIS</h2>
<p>From XS:</p><pre><code>  INCLUDE_COMMAND: $^X -MExtUtils::Typemaps::Cmd \
                   -e "print embeddable_typemap(q{Excommunicated})"</code></pre><p>Loads "ExtUtils::Typemaps::Excommunicated", instantiates an object, and dumps it as an embeddable typemap for use directly in your XS file.</p><h2>DESCRIPTION</h2>
<p>This is a helper module for ExtUtils::Typemaps for quick one-liners, specifically for inclusion of shared typemaps that live on CPAN into an XS file (see SYNOPSIS).</p>
<p>For this reason, the following functions are exported by default:</p> <h2>EXPORTED FUNCTIONS</h2> <h3>embeddable_typemap</h3>
<p>Given a list of identifiers, &quot;embeddable_typemap&quot; tries to load typemaps from a file of the given name(s), or from a module that is an &quot;ExtUtils::Typemaps&quot; subclass.</p>
<p>Returns a string representation of the merged typemaps that can be included verbatim into XS. Example:</p>

<pre>  print embeddable_typemap(
    &quot;Excommunicated&quot;, &quot;ExtUtils::Typemaps::Basic&quot;, &quot;./typemap&quot;
  );
</pre>
<p>This will try to load a module &quot;ExtUtils::Typemaps::Excommunicated&quot; and use it as an &quot;ExtUtils::Typemaps&quot; subclass. If that fails, it'll try loading &quot;Excommunicated&quot; as a module, if that fails, it'll try to read a file called <i>Excommunicated</i>. It'll work similarly for the second argument, but the third will be loaded as a file first.</p>
<p>After loading all typemap files or modules, it will merge them in the specified order and dump the result as an embeddable typemap.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::Typemaps</p>
<p>perlxs</p> <h2>AUTHOR</h2>
<p>Steffen Mueller &quot;&lt;smueller@cpan.org&quot;&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012 Steffen Mueller</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
