---
title: "WWW::Search::Null(3)"
name: "www-search-null"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-search-null/"
description: "WWW::Search::NULL – class for searching any web site"
---

<p>WWW::Search::NULL – class for searching any web site</p> <h2>SYNOPSIS</h2>
<pre><code>    require WWW::Search;
    $search = new WWW::Search('Null');</code></pre><h2>DESCRIPTION</h2>
<p>This class is a specialization of WWW::Search that only returns an error message.</p>
<p>This class exports no public interface; all interaction should be done through WWW::Search objects.</p>
<p>This modules is really a hack for systems that want to include indices that have no corresponding WWW::Search module (like UNIONS)</p> <h2>AUTHOR</h2>
<p>&quot;WWW::Search::Null&quot; is written by Paul Lindner, &lt;lindner@itu.int&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998 by the United Nations Administrative Committee on Coordination (ACC)</p>
<p>All rights reserved.</p>
