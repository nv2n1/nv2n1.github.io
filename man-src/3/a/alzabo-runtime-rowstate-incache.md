---
title: "Alzabo::Runtime::RowState::InCache(3)"
name: "alzabo-runtime-rowstate-incache"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-rowstate-incache/"
description: "Alzabo::Runtime::RowState::InCache – Cached row objects that represent actual database rows"
---

<p>Alzabo::Runtime::RowState::InCache – Cached row objects that represent actual database rows</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Runtime::UniqueRowCache;
  my $row = $table-&gt;row_by_pk( pk =&gt; 1 );</code></pre><h2>DESCRIPTION</h2>
<p>This state is used for live rows that are cached via the &quot;Alzabo::Runtime::UniqueRowCache&quot; class.</p> <h2>METHODS</h2>
<p>See &quot;Alzabo::Runtime::Row&quot;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
