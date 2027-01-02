---
title: "Cache::RemovalStrategy(3)"
name: "cache-removalstrategy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-removalstrategy/"
description: "Cache::RemovalStrategy – abstract Removal Strategy interface for a Cache"
---

<p>Cache::RemovalStrategy – abstract Removal Strategy interface for a Cache</p>  <h2>METHODS</h2>
<dl> 
<dt>$r-&gt;remove_size( $cache, $size )</dt> 
<dd>When invoked, removes entries from the cache that total at least $size in size.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: RemovalStrategy.pm,v 1.4 2006/01/31 15:23:58 caleishm Exp $</p>
