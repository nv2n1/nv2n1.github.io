---
title: "lei-add-external(1)"
name: "lei-add-external"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-add-external/"
description: "lei-add-external – add inbox or external index"
---

<p>lei-add-external – add inbox or external index</p> <h2>SYNOPSIS</h2>
<pre><code>lei add-external [OPTIONS] LOCATION</code></pre><h2>DESCRIPTION</h2>
<p>Configure lei to search against an external (an inbox or external index). When &quot;LOCATION&quot; is an existing local path, it should point to a directory that is a &quot;publicinbox.$NAME.inboxdir&quot; or &quot;extindex.$NAME.topdir&quot; value in ~/.public-inbox/config.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--boost=NUMBER</dt> 
<dd>Set priority of a new or existing location. <p>Default: 0</p> </dd> 
<dt>--mirror=URL</dt> 
<dd>Create &quot;LOCATION&quot; by mirroring the public-inbox at &quot;URL&quot;. &quot;LOCATION&quot; will have a Makefile with a &quot;make update&quot; target to update the external.</dd> 
<dt>--epoch=RANGE</dt> 
<dd>Restrict clones of <b>public-inbox-v2-format</b>(5) inboxes to the given range of epochs. The range may be a single non-negative integer or a (possibly open-ended) &quot;LOW..HIGH&quot; range of non-negative integers. &quot;~&quot; may be prefixed to either (or both) integer values to represent the offset from the maximum possible value. <p>For example, &quot;--epoch=~0&quot; alone clones only the latest epoch, &quot;--epoch=~2..&quot; clones the three latest epochs.</p> <p>Default: &quot;0..~0&quot; or 0.. or &quot;..~0&quot; (all epochs, all three examples are equivalent)</p> </dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Provide more feedback on stderr.</dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h3>MIRRORING</h3>
<dl> 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
<dd>Whether to wrap <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) commands with <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1). <p>Default: &quot;auto&quot;</p> </dd> 
<dt>--inbox-version=NUM</dt> 
<dd>Force a public-inbox version (must be 1 or 2).</dd>
</dl>
<p>The following options are passed to <b>public-inbox-init</b>(1):</p>
<dl> 
<dt>-j JOBS, --jobs=JOBS</dt> 
 
<dt>-L LEVEL, --indexlevel=LEVEL</dt> 

</dl>
<p>The following options are passed to <b>public-inbox-index</b>(1):</p>
<dl> 
<dt>--batch-size=SIZE</dt> 
 
<dt>--compact</dt> 
 
<dt>-j JOBS, --jobs=JOBS</dt> 
 
<dt>--max-size=SIZE</dt> 
 
<dt>--sequential-shard</dt> 
 
<dt>--skip-docdata</dt> 

</dl> <h2>FILES</h2>
<p>The configuration for lei resides at &quot;$XDG_CONFIG_HOME/lei/config&quot;.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-forget-external</b>(1), <b>lei-ls-external</b>(1), <b>lei-import</b>(1), <b>public-inbox-index</b>(1), <b>public-inbox-extindex</b>(1), <b>public-inbox-extindex-format</b>(5)</p>
