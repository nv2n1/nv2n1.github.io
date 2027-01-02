---
title: "News::Scan::Article(3)"
name: "news-scan-article"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-scan-article/"
description: "News::Scan::Article – collect information about news articles"
---

<p>News::Scan::Article – collect information about news articles</p> <h2>SYNOPSIS</h2>
<pre><code>    use News::Scan::Article;
    my $art = News::Scan::Article-&gt;new( ARG, [ OPTIONS, ] SCAN );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a derived class of &quot;Mail::Internet&quot; whose objects are suitable for digesting Usenet news articles.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( ARG, [ OPTIONS, ] SCAN-OBJ )</dt> 
<dd>The &quot;ARG&quot; and &quot;OPTIONS&quot; parameters are identical to those required by &quot;Mail::Internet&quot;, except &quot;ARG&quot; is required. See Mail::Internet. The &quot;SCAN&quot; parameter should be a &quot;News::Scan&quot; object. See News::Scan. <p>If the article falls into the period of interest for &quot;SCAN&quot;, the object is returned, else &quot;undef&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>group ( [ SCAN-OBJ ] )</dt> 
<dd>Sets or returns an object's group depending on whether &quot;SCAN-OBJ&quot; is present.</dd> 
<dt>author</dt> 
<dd>Returns the article's author represented as a &quot;Mail::Address&quot; object.</dd> 
<dt>message_id</dt> 
<dd>Returns the article's Message-ID.</dd> 
<dt>subject</dt> 
<dd>Returns the article's subject.</dd> 
<dt>newsgroups</dt> 
<dd>Returns the list of newsgroups this article was posted to.</dd> 
<dt>size</dt> 
<dd>Returns the size of this article in bytes.</dd> 
<dt>header_size</dt> 
<dd>Returns the size of this article's header in bytes.</dd> 
<dt>header_lines</dt> 
<dd>Returns the number of lines consumed in this article by headers.</dd> 
<dt>body_size</dt> 
<dd>Returns the size of this article's body in bytes.</dd> 
<dt>body_lines</dt> 
<dd>Returns the number of lines consumed in this article by the body.</dd> 
<dt>orig_size</dt> 
<dd>Returns the size of this article's original content in bytes. See &quot;QuoteRE&quot; in News::Scan.</dd> 
<dt>orig_lines</dt> 
<dd>Returns the number of lines consumed in this article by original content. Keep in mind that original content is a subset of the body.</dd> 
<dt>sig_size</dt> 
<dd>Returns the size of this article'ss signature in bytes.</dd> 
<dt>sig_lines</dt> 
<dd>Returns the number of lines consumed in this article by the signature.</dd>
</dl> <h2>SEE ALSO</h2>
<p>News::Scan, Mail::Internet, Mail::Address</p> <h2>AUTHOR</h2>
<p>Greg Bacon &lt;gbacon@cs.uah.edu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997 Greg Bacon. All Rights Reserved. This library is free software. You may distribute and/or modify it under the same terms as Perl itself.</p>
