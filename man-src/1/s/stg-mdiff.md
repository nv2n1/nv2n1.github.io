---
title: "stg-mdiff(1)"
name: "stg-mdiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-mdiff/"
description: "stg-mdiff – display meta-diffs (diffs of diffs)"
---

<p>stg-mdiff – display meta-diffs (diffs of diffs)</p> <h2>SYNOPSIS</h2>
<pre><code>stg-mdiff [-o diff-flags] [-O gitdiff-flags] spec1 spec2</code></pre><h2>DESCRIPTION</h2>
<p><b>stg-mdiff</b> compares two patch states and shows the difference between their diffs. Its main use is to show how a patch has evolved over time. Each <i>spec</i> argument is either a patch name or a revision range in <i>from..to</i> form.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b><i> diff-flags</i></dt> 
<dd>Pass <i>diff-flags</i> to the outer <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) invocation.</dd> 
<dt><b>-O</b><i> gitdiff-flags</i></dt> 
<dd>Pass <i>gitdiff-flags</i> to the inner <b><a href="/docs/linux/man/1-stg-diff/">stg-diff</a></b>(1) invocation.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Show how patch</dt> 
<dd><i>foo</i> changed relative to the <i>stable</i> branch: <b>stg-mdiff foo@stable foo</b></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stg/">stg</a></b>(1), <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1)</p>
