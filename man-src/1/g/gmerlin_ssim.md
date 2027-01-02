---
title: "gmerlin_ssim(1)"
name: "gmerlin_ssim"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmerlin_ssim/"
description: "gmerlin_ssim – compare two images"
---

<p>gmerlin_ssim – compare two images</p> <h2>SYNOPSIS</h2>
<pre><code>gmerlin_ssim &lt;image1&gt; &lt;image2&gt; [&lt;output_image&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmerlin_ssim</b> will calculate the structural similarity between &lt;image1&gt; and &lt;image2&gt; and store the resulting image into &lt;output_image&gt;.</p>
<p>The input images should be of the same dimension and format.</p>
<p>The SSIM algorithm is taken from the paper &quot;Image Quality Assessment: From Error Visibility to Structural Similarity&quot; by Z. Want et. al. published in IEEE Transactions on image processing, VOL. 13, NO. 4, APRIL 2004. Homepage of the author:</p>
<p><b>http://www.ece.uwaterloo.ca/~z70wang/research/ssim/</b></p>
<p><b>gmerlin_ssim</b> is part of the Gmerlin suite of media applications.</p>
