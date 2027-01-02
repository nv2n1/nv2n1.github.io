---
title: "Domain::PublicSuffix::Default(3)"
name: "domain-publicsuffix-default"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domain-publicsuffix-default/"
description: "Domain::PublicSuffix::Default – Default PublicSuffix data file"
---

<p>Domain::PublicSuffix::Default – Default PublicSuffix data file</p> <h2>SYNOPSIS</h2>
<pre><code> use Domain::PublicSuffix::Default;
 my $tld_list = Domain::PublicSuffix::Default::retrieve();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a default public suffix list, as distributed by Mozilla at time of module release.</p>
<p>This was last updated on 2024-11-25.</p> <h2>PUBLIC ACCESSORS</h2>
<dl> 
<dt><b>retrieve()</b></dt> 
<dd>Returns current list as an array reference.</dd>
</dl>
