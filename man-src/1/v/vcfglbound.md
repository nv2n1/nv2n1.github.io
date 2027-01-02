---
title: "vcfglbound(1)"
name: "vcfglbound"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfglbound/"
description: "vcfglbound"
---

<p><b>vcfglbound</b></p> <h2>SYNOPSIS</h2>
<pre><code>vcfglbound options</code></pre><h2>DESCRIPTION</h2>
<p>Adjust GLs so that the maximum GL is 0 by dividing all GLs for each sample by the max.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Then cap (bound) at N (e.g. -10).options:
    -b, --bound N          Bound GLs to this limit.
    -x, --exclude-broken   If GLs are &gt; 0, remove site.
Type: transformation
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
