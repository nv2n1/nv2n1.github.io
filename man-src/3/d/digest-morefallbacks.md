---
title: "Digest::MoreFallbacks(3)"
name: "digest-morefallbacks"
section: "3"
letter: "d"
url: "/docs/linux/man/3-digest-morefallbacks/"
description: "Digest::MoreFallbacks – Provide additional fallbacks in Digest's MMAP table."
---

<p>Digest::MoreFallbacks – Provide additional fallbacks in Digest's MMAP table.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Digest::MoreFallbacks;
        Digest-&gt;new("SHA-1")</code></pre><h2>DESCRIPTION</h2>
<p>This module adds entries to Digest's algorithm to implementation table. The intent is to provide better fallback facilities, including pure Perl modules (Digest::SHA::PurePerl, Digest::MD5), and facilitating for modules that don't match the naming convention (Crypt::RIPEMD160 would have worked if it were named Digest::RIPEMD160).</p>
