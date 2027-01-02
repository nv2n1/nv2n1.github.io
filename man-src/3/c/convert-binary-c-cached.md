---
title: "Convert::Binary::C::Cached(3)"
name: "convert-binary-c-cached"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-binary-c-cached/"
description: "Convert::Binary::C::Cached – Caching for Convert::Binary::C"
---

<p>Convert::Binary::C::Cached – Caching for Convert::Binary::C</p> <h2>SYNOPSIS</h2>
<pre><code>  use Convert::Binary::C::Cached;
  use Data::Dumper;
  
  #------------------------
  # Create a cached object
  #------------------------
  $c = Convert::Binary::C::Cached-&gt;new(
         Cache   =&gt; '/tmp/cache.c',
         Include =&gt; [
           '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include',
           '/usr/lib/gcc/x86_64-pc-linux-gnu/10.2.0/include-fixed',
           '/usr/include',
         ],
       );
  
  #----------------------------------------------------
  # Parse 'time.h' and dump the definition of timespec
  #----------------------------------------------------
  $c-&gt;parse_file('time.h');
  
  print Dumper($c-&gt;struct('timespec'));</code></pre><h2>DESCRIPTION</h2>
<p>Convert::Binary::C::Cached simply adds caching capability to Convert::Binary::C. You can use it in just the same way that you would use Convert::Binary::C. The interface is exactly the same.</p>
<p>To use the caching capability, you must pass the &quot;Cache&quot; option to the constructor. If you don't pass it, you will receive an ordinary Convert::Binary::C object. The argument to the &quot;Cache&quot; option is the file that is used for caching this object.</p>
<p>The caching algorithm automatically detects when the cache file cannot be used and the original code has to be parsed. In that case, the cache file is updated. An update of the cache file can be triggered by one or more of the following factors:</p>
<ul> <li>The cache file doesn't exist, which is obvious.</li> <li>The cache file is corrupt, i.e. cannot be parsed.</li> <li>The object's configuration has changed.</li> <li>The embedded code for a &quot;parse&quot; method call has changed.</li> <li>At least one of the files that the object depends on does not exist or has a different size or a different modification or change timestamp.</li>
</ul> <h2>LIMITATIONS</h2>
<p>You cannot call &quot;parse&quot; or &quot;parse_file&quot; more that once when using a Convert::Binary::C::Cached object. This isn't a big problem, as you usually don't call them multiple times.</p>
<p>If a dependency file changes, but the change affects neither the size nor the timestamps of that file, the caching algorithm cannot detect that an update is required.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2024 Marcus Holland-Moritz. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Convert::Binary::C.</p>
