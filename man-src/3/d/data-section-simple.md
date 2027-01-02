---
title: "Data::Section::Simple(3)"
name: "data-section-simple"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-section-simple/"
description: "Data::Section::Simple – Read data from __DATA__"
---

<p>Data::Section::Simple – Read data from __DATA__</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Section::Simple qw(get_data_section);
  # Functional interface -- reads from caller package __DATA__
  my $all = get_data_section; # All data in hash reference
  my $foo = get_data_section('foo.html');
  # OO - allows reading from other packages
  my $reader = Data::Section::Simple-&gt;new($package);
  my $all = $reader-&gt;get_data_section;
  __DATA__
  @@ foo.html
  &lt;html&gt;
   &lt;body&gt;Hello&lt;/body&gt;
  &lt;/html&gt;
  @@ bar.tt
  [% IF true %]
    Foo
  [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>Data::Section::Simple is a simple module to extract data from &quot;__DATA__&quot; section of the file.</p> <h2>LIMITATIONS</h2>
<p>As the name suggests, this module is a simpler version of the excellent Data::Section. If you want more functionalities such as merging data sections or changing header patterns, use Data::Section instead.</p>
<p>This module does not implement caching (yet) which means in every &quot;get_data_section&quot; or &quot;get_data_section($name)&quot; this module seeks and re-reads the data section. If you want to avoid doing so for the better performance, you should implement caching in your own caller code.</p> <h2>BUGS</h2> <h3>__DATA__ appearing elsewhere</h3>
<p>If you data section has literal &quot;__DATA__&quot; in the data section, this module might be tricked by that. Although since its pattern match is greedy, &quot;__DATA__&quot; appearing <i>before</i> the actual data section (i.e. in the code) might be okay.</p>
<p>This is by design -- in theory you can &quot;tell&quot; the DATA handle before reading it, but then reloading the data section of the file (handy for developing inline templates with PSGI web applications) would fail because the pos would be changed.</p>
<p>If you don't like this design, again, use the superior Data::Section.</p> <h3>utf8 pragma</h3>
<p>If you enable utf8 pragma in the caller's package (or the package you're inspecting with the OO interface), the data retrieved via &quot;get_data_section&quot; is decoded, but otherwise undecoded. There's no reliable way for this module to programmatically know whether utf8 pragma is enabled or not: it's your responsibility to handle them correctly.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010- Tatsuhiko Miyagawa</p>
<p>The code to read DATA section is based on Mojo::Command get_all_data: Copyright 2008-2010 Sebastian Riedel</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Data::Section Inline::Files</p>
