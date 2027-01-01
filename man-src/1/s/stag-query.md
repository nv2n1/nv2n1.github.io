---
title: "stag-query(1)"
name: "stag-query"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stag-query/"
description: "stag-query – aggregare queries"
---

<p>stag-query – aggregare queries</p> <h2>SYNOPSIS</h2>
<pre><code>  stag-query avg person/age file.xml
  stag-query sum person/salary file.xml
  stag-query 'sub { $agg .= ", ".shift }' person/name file.xml</code></pre><h2>DESCRIPTION</h2>
<p>Performs aggregate queries</p>
