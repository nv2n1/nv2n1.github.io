---
title: "Cache::IOString(3)"
name: "cache-iostring"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-iostring/"
description: "Cache::IOString – wrapper for IO::String to use in Cache implementations"
---

<p>Cache::IOString – wrapper for IO::String to use in Cache implementations</p> <h2>DESCRIPTION</h2>
<p>This module implements a derived class of IO::String that handles access modes and allows callback on close. It is for use by Cache implementations and should not be used directly.</p> <h2>SEE ALSO</h2>
<p>Cache::Entry, Cache::File, Cache::RemovalStrategy</p> <h2>AUTHOR</h2>
<pre> Chris Leishman &lt;chris@leishman.org&gt;
 Based on work by DeWitt Clinton &lt;dewitt@unto.net&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (C) 2003-2006 Chris Leishman.  All Rights Reserved.
</pre>
<p>This module is distributed on an &quot;AS IS&quot; basis, WITHOUT WARRANTY OF ANY KIND, either expressed or implied. This program is free software; you can redistribute or modify it under the same terms as Perl itself.</p>
<p>$Id: IOString.pm,v 1.3 2006/01/31 15:23:58 caleishm Exp $</p>
