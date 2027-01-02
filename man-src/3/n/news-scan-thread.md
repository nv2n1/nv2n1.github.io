---
title: "News::Scan::Thread(3)"
name: "news-scan-thread"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-scan-thread/"
description: "News::Scan::Thread – keep track of threads in a Usenet newsgroup"
---

<p>News::Scan::Thread – keep track of threads in a Usenet newsgroup</p> <h2>SYNOPSIS</h2>
<pre><code>    use News::Scan::Thread;
    my $thr = News::Scan::Thread-&gt;new($news_scan_article_obj);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a class whose objects can be used to keep track of threads of discussion in a Usenet newsgroup.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARTICLE )</dt> 
<dd>&quot;ARTICLE&quot; should be a &quot;News::Scan::Article&quot; object or an object of some class derived from &quot;News::Scan::Article&quot;. <p>&quot;new&quot; performs some initialization and returns a &quot;News::Scan::Thread&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>subject</dt> 
<dd>Returns this thread's subject.</dd> 
<dt>volume</dt> 
<dd>Returns the volume in bytes generated in this thread.</dd> 
<dt>articles</dt> 
<dd>Returns the number of posts to this thread.</dd> 
<dt>header_volume</dt> 
<dd>Returns the volume in bytes of the headers in this thread's articles.</dd> 
<dt>header_lines</dt> 
<dd>Returns the number of header lines in this thread's articles.</dd> 
<dt>body_volume</dt> 
<dd>Returns the volume in bytes of the message bodies of this thread's articles.</dd> 
<dt>body_lines</dt> 
<dd>Returns the number of lines in this thread's message bodies.</dd> 
<dt>orig_volume</dt> 
<dd>Returns the volume in bytes of the original content of this thread's articles.</dd> 
<dt>orig_lines</dt> 
<dd>Returns the number of original lines in this thread's articles.</dd> 
<dt>sig_volume</dt> 
<dd>Returns the volume in bytes of the signatures of this thread's articles.</dd> 
<dt>sig_lines</dt> 
<dd>Returns the number of signature lines in this thread's articles.</dd>
</dl> <h2>SEE ALSO</h2>
<p>News::Scan, News::Scan::Article</p> <h2>AUTHOR</h2>
<p>Greg Bacon &lt;gbacon@cs.uah.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997 Greg Bacon. All Rights Reserved. This library is free software. You may distribute and/or modify it under the same terms as Perl itself.</p>
