---
title: "dpt-gc(1)"
name: "dpt-gc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-gc/"
description: "dpt-gc – swipe pkg-perl working directories"
---

<p>dpt-gc – swipe pkg-perl working directories</p> <h2>SYNOPSIS</h2>
<pre><code>dpt gc [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt gc</b> runs <b><a href="/docs/linux/man/1-git/">git</a></b>(1) garbage collection in cloned pkg-perl's repositories. It is suitable to be run from <b>cron</b>(1), e.g. weekly.</p> <h2>CONFIGURATION</h2>
<p><b>dpt gc</b> uses the &quot;DPT_PACKAGES&quot; environment variable. If &quot;DPT_PACKAGES&quot; is not defined, the command fails.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-p</b></dt> 
<dd>Run in parallel, utilizing all CPUs.</dd> 
<dt><b>-s</b></dt> 
<dd>Display statistics about disk usage before and after garbage collection.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. Let <b><a href="/docs/linux/man/1-git-gc/">git-gc</a></b>(1) emit progress messages. Doesn't display per-repository stats when <b>-p</b> is used.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013, 2017 Damyan Ivanov dmn@debian.org</p>
<p>Copyright 2017, 2018 gregor herrmann gregoa@debian.org</p>
<p>This program is free software, licensed under the same terms as perl.</p>
