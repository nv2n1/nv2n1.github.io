---
title: "FcConfigAcceptFilter(3)"
name: "fcconfigacceptfilter"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcconfigacceptfilter/"
description: "FcConfigAcceptFilter – Test whether the given pattern matches filter"
---

<p>FcConfigAcceptFilter – Test whether the given pattern matches filter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fontconfig/fontconfig.h&gt;
FcBool FcConfigAcceptFilter (FcConfig *config, const FcPattern *font);</code></pre><h2>DESCRIPTION</h2>
<p>This triggers a predicate function set by <b>FcConfigSetFontSetFilter</b> and return FcTrue if <i>font</i> matches something they expect. otherwise FcFalse.</p> <h2>SINCE</h2>
<p>version 2.16.0</p>
