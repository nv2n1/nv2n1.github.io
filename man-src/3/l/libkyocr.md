---
title: "libkyocr(3)"
name: "libkyocr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libkyocr/"
description: "libkyocr – OCR 文字识别功能"
---

<p>libkyocr – OCR 文字识别功能</p> <h2>SYNOPSIS</h2>
<h3>Classes</h3><p>class kdk::kdkOCR OCR文字识别功能类 主要用来获取文字框和获取文字内容</p><h3>Functions</h3><p>std::vector&lt; std::vector&lt; std::vector&lt; int &gt; &gt; &gt; kdk::kdkOCR::getRect (const std::string &amp;imagePath) 获取文字框 std::vector&lt; std::string &gt; kdk::kdkOCR::getCls (const std::string &amp;imagePath, int nums) 获取文字内容</p><h2>Detailed Description</h2>
<p>此库的主要功能是提供OCR文字识别接口和类</p>
 <h2>Function Documentation</h2> <h3>std::vector&lt;std::string&gt; kdk::kdkOCR::getCls (const std::string &amp; imagePath, int nums)</h3>
<p>获取文字内容</p>
<p><b>Parameters</b></p>
<p><i>String</i> 图片文件路径
<br/>
<i>nums</i> 同时处理的文字栈个数</p>
<p><b>Returns</b></p>
<p>Vector&lt;string&gt; 图片中的文字字符串</p>
<p>Referenced by getCls().</p> <h3>std::vector&lt;std::vector&lt;std::vector&lt;int&gt; &gt; &gt; kdk::kdkOCR::getRect (const std::string &amp; imagePath)</h3>
<p>获取文字框</p>
<p><b>Parameters</b></p>
<p><i>String</i> 图片文件路径</p>
<p><b>Returns</b></p>
<p>Vector&lt;vector&lt;vector&lt;vector&lt;int&gt; 文字框点的坐标矩阵、以及文字框的个数</p>
<p>Referenced by getRect().</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libkyocr.hpp from the source code.</p>
