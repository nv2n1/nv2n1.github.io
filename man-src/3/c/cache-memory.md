---
title: "Cache::Memory(3)"
name: "cache-memory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-memory/"
description: "Cache::Memory – Memory based implementation of the Cache interface"
---

<p>Cache::Memory – Memory based implementation of the Cache interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::Memory;
  my $cache = Cache::Memory-&gt;new( namespace =&gt; 'MyNamespace',
                                  default_expires =&gt; '600 sec' );</code></pre><p>See Cache for the usage synopsis.</p><h2>DESCRIPTION</h2>
<p>The Cache::Memory class implements the Cache interface. This cache stores data on a per-process basis. This is the fastest of the cache implementations, but is memory intensive and data can not be shared between processes. It also does not persist after the process dies. However data will remain in the cache until cleared or it expires. The data will be shared between instances of the cache object, a cache object going out of scope will not destroy the data.</p> <h2>CONSTRUCTOR</h2>
<pre>  my $cache = Cache::Memory-&gt;new( %options )
</pre>
<p>The constructor takes cache properties as named arguments, for example:</p>

<pre>  my $cache = Cache::Memory-&gt;new( namespace =&gt; 'MyNamespace',
                                  default_expires =&gt; '600 sec' );
</pre>
<p>See 'PROPERTIES' below and in the Cache documentation for a list of all available properties that can be set.</p> <h2>METHODS</h2>
<p>See 'Cache' for the API documentation.</p> <h2>PROPERTIES</h2>
<p>Cache::Memory adds the property 'namespace', which allows you to specify a different caching store area to use from the default. All methods will work ONLY on the namespace specified.</p>

<pre> my $ns = $c-&gt;namespace();
 $c-&gt;set_namespace( $namespace );
</pre>
<p>For additional properties, see the 'Cache' documentation.</p> <h2>SEE ALSO</h2>
<p>Cache</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Memory.pm,v 1.9 2006/01/31 15:23:58 caleishm Exp $</p>
