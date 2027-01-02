---
title: "mpd-dump-ratings(1)"
name: "mpd-dump-ratings"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpd-dump-ratings/"
description: "mpd-dump-ratings – dump mpd ratings"
---

<p>mpd-dump-ratings – dump mpd ratings &amp; filter them</p> <h2>VERSION</h2>
<p>version 2.004</p> <h2>DESCRIPTION</h2>
<p>Dumps the mpd ratings associated to songs. Each filename will be dumped on a line with a prefix &quot;rating: &quot;. One can filter out the filenames dumped with some options.</p> <h2>NAME</h2>
<p>mpd-dump-ratings - dump mpd ratings</p> <h2>USAGE</h2>
<pre>    mpd-dump-ratings [options]
</pre> <h2>OPTIONS</h2>
<dl> 
<dt>-m[in[imum]] [=] &lt;min&gt;</dt> 
<dd>Minimum rating for a song to be displayed. Default to 0.</dd> 
<dt>-o[rphan[ed]]</dt> 
<dd>Print only orphan pathes (ie, with no matching filename).</dd> 
<dt>-r[epair]</dt> 
<dd>Try to fix the database for orphan pathes (ie, doesn't work if &quot;-orphan&quot; is not supplied). Existing fixes performed:</dd>
</dl> <dl> 
<dt>try to convert orphan path to utf8.</dt> 

</dl> <p>If one of those fix leads to a valid path, it will try to fix database. Of course, it checks if this leads to duplicate values.</p> <dl> 
<dt>-d[elete]</dt> 
<dd>If &quot;-repair&quot; did not manage to find a plausible replacement for the orphan rating, then it will remove this rating from the database. This can be the case when you removed a song... <p><b>Warning</b>: you will potentially loose some information!</p> </dd> 
<dt>&lt;pattern&gt;</dt> 
<dd>Filter out songs that don't match given &quot;pattern&quot;.</dd> 
<dt>--version</dt> 
 
<dt>--usage</dt> 
 
<dt>--help</dt> 
 
<dt>--man</dt> 
<dd>Print the usual program information</dd>
</dl> <h2>AUTHOR</h2>
<p>Jerome Quelin, &quot;&lt;jquelin at cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2008 Jerome Quelin, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
