---
title: "Cache::Tester(3)"
name: "cache-tester"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-tester/"
description: "Cache::Tester – test utility for Cache implementations"
---

<p>Cache::Tester – test utility for Cache implementations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Cache::Tester;
  BEGIN { plan tests =&gt; 2 + $CACHE_TESTS }
  use_ok('Cache::Memory');
  my $cache = Cache::Memory-&gt;new();
  ok($cache, 'Cache created');
  run_cache_tests($cache);</code></pre><h2>DESCRIPTION</h2>
<p>This module is used to run tests against an instance of a Cache implementation to ensure that it operates as required by the Cache specification.</p> <h2>SEE ALSO</h2>
<p>Cache</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: Tester.pm,v 1.8 2006/01/31 15:23:58 caleishm Exp $</p>
