---
title: "hxxmlns(1)"
name: "hxxmlns"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxxmlns/"
description: "hxxmlns – replace XML Namespace prefixes by \"global names\""
---

<p>hxxmlns – replace XML Namespace prefixes by &quot;global names&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>hxxmlns [ -d ] [ -- ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hxxmlns</b> expands all element and attribute names to &quot;global names&quot; by expanding the prefix. All names will be printed as &quot;{URL}name&quot;. Attribute names without a prefix will have an empty namespace part: &quot;{}name&quot;. The namespace attributes (those that start with &quot;xmlns&quot;) will be removed.</p>
<p>By default comments, PIs and the DOCTYPE declaration are copied unchanged, but with option <b>-d</b> they are removed.</p>
<p>[ToDo]</p>
