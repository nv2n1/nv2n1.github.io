---
title: "dpt-missing-upstream(1)"
name: "dpt-missing-upstream"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-missing-upstream/"
description: "dpt-missing-upstream – fix missing \"upstream\" branch and/or tags"
---

<p>dpt-missing-upstream – fix missing &quot;upstream&quot; branch and/or tags</p> <h2>SYNOPSIS</h2>
<pre><code>dpt missing-upstream [--skip-missing-snapshots] [--check-only]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt missing-upstream</b> tries to find releases present in <i>debian/changelog</i> that have no corresponding tags like &quot;upstream/x.y.z&quot;.</p>
<p>For each missing tag, an attempt is made to download the upstream sources from &lt;https://snapshot.debian.org/&gt; and then put them in version control using <b>gbp-import-orig</b>(1).</p>
<p>If the &quot;upstream&quot; branch is also not present, it is either created from the remote repository, or, if it is not present on the remote repository, created from scratch.</p>
<p>When all is done, the &quot;upstream&quot; branch is merged into &quot;master&quot;. Nothing is pushed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>--check-only</i></dt> 
<dd>Only report missing tags, do not try to download sources.</dd> 
<dt><i>--skip-missing-snapshots</i></dt> 
<dd>If a given upstream source is not found even on &lt;https://snapshot.debian.org&gt;, just move on and do not abort execution.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011 Damyan Ivanov dmn@debian.org</p>
<p>Copyright 2019 intrigeri intrigeri@boum.org</p>
<p>License: Artistic | GPL-1+</p>
