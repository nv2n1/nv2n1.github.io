---
title: "Cache::Null(3)"
name: "cache-null"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-null/"
description: "Cache::Null – Null implementation of the Cache interface"
---

<p>Cache::Null – Null implementation of the Cache interface</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::Null;
  my $cache = Cache::Null-&gt;new();</code></pre><p>See Cache for the usage synopsis.</p><h2>DESCRIPTION</h2>
<p>The Cache::Null class implements the Cache interface, but does not actually persist data. This is useful when developing and debugging a system and you wish to easily turn off caching. As a result, all calls return results indicating that there is no data stored.</p> <h2>CONSTRUCTOR</h2>
<pre>  my $cache = Cache::Null-&gt;new( %options )
</pre>
<p>The constructor takes cache properties as named arguments, for example:</p>

<pre>  my $cache = Cache::Null-&gt;new( default_expires =&gt; '600 sec' );
</pre>
<p>See 'PROPERTIES' below and in the Cache documentation for a list of all available properties that can be set. However it should be noted that all the existing properties, such as default_expires, have no effect in a Null cache.</p> <h2>METHODS</h2>
<p>See 'Cache' for the API documentation.</p> <h2>SEE ALSO</h2>
<p>Cache</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Null.pm,v 1.4 2006/01/31 15:23:58 caleishm Exp $</p>
