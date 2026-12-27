---
title: "Config::Extensions(3)"
name: "config-extensions"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-extensions/"
description: "Config::Extensions – hash lookup of which core extensions were built."
---

<p>Config::Extensions – hash lookup of which core extensions were built.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Config::Extensions '%Extensions';
    if ($Extensions{PerlIO::via}) {
        # This perl has PerlIO::via built
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Config::Extensions module provides a hash %Extensions containing all the core extensions that were enabled for this perl. The hash is keyed by extension name, with each entry having one of 3 possible values:</p>
<dl> 
<dt>dynamic</dt> 
<dd>The extension is dynamically linked</dd> 
<dt>nonxs</dt> 
<dd>The extension is pure perl, so doesn't need linking to the perl executable</dd> 
<dt>static</dt> 
<dd>The extension is statically linked to the perl binary</dd>
</dl>
<p>As all values evaluate to true, a simple &quot;if&quot; test is good enough to determine whether an extension is present.</p>
<p>All the data uses to generate the %Extensions hash is already present in the &quot;Config&quot; module, but not in such a convenient format to quickly reference.</p> <h2>AUTHOR</h2>
<p>Nicholas Clark &lt;nick@ccl4.org&gt;</p>
