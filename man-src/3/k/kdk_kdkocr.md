---
title: "kdk_kdkOCR(3)"
name: "kdk_kdkocr"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_kdkocr/"
description: "kdk::kdkOCR – OCR文字识别功能类 主要用来获取文字框和获取文字内容"
---

<p>kdk::kdkOCR – OCR文字识别功能类 主要用来获取文字框和获取文字内容</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyocr.hpp&gt;</code></pre><h3>Public Member Functions</h3><p>std::vector&lt; std::vector&lt; std::vector&lt; int &gt; &gt; &gt; getRect (const std::string &amp;imagePath) 获取文字框 std::vector&lt; std::string &gt; getCls (const std::string &amp;imagePath, int nums) 获取文字内容</p><h2>Detailed Description</h2>
<p>OCR文字识别功能类 主要用来获取文字框和获取文字内容</p> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>getRect</b>() and <b>getCls</b>().</p> <h2>SEE ALSO</h2>
<p><b>getRect</b>(3) and <b>getCls</b>(3).</p>
