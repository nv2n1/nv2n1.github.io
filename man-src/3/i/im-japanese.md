---
title: "IM::Japanese(3)"
name: "im-japanese"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-japanese/"
description: "IM::Japanese – Japanese message handler"
---

<p>IM::Japanese – Japanese message handler</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Japanese;
 $code = code_check($line, $use_hankaku_kana);
 $code = code_check_body($content);
 convert_iso2022jp_body($content, $code);
 $converted = conv_iso2022jp($line, $code);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Japanese</i> module handles Japanese message encoded with ISO-2022-JP, EUC-JP, Shift_JIS, or US-ASCII.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
