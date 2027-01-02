---
title: "Tie::Cache::LRU::LinkedList(3)"
name: "tie-cache-lru-linkedlist"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-cache-lru-linkedlist/"
description: "Tie::Cache::LRU::LinkedList – Tie::Cache::LRU implemented using a linked list"
---

<p>Tie::Cache::LRU::LinkedList – Tie::Cache::LRU implemented using a linked list</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::Cache::LRU::LinkedList;
  tie %cache, 'Tie::Cache::LRU', 500;
  ...the rest is as Tie::Cache::LRU...</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of Tie::Cache::LRU using a linked list structure. Theoretically, this is an efficient algorithm, however it may be lose out in smaller cache sizes (where small &lt;= ??) due to its relatively high constant.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>Tie::Cache::LRU, Tie::Cache::LRU::LinkedList, Tie::Cache::LRU::Virtual, Tie::Cache</p>
