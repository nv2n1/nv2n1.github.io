---

title: "deghosting_mask(1)"
name: "deghosting_mask"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deghosting_mask/"
description: "deghosting_mask – Creates mask for removing ghosting in images"
---

<p>deghosting_mask – Creates mask for removing ghosting in images</p> <h2>SYNOPSIS</h2>
<pre><code>deghosting_mask [options] &lt;image1&gt; &lt;image2&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>Takes a series of aligned photos, usually three or more, and generates masks for removal of ghosts - Data that only appears in a minority of photos.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o|--output</b> &lt;path&gt;</dt> 
<dd>Prefix for output masks</dd> 
<dt><b>-s|--sigma</b> &lt;float&gt;</dt> 
<dd>Standard deviation of Gaussian weighting function (SIGMA &gt; 0); default: 30</dd> 
<dt><b>-i|--iterations</b> &lt;int&gt;</dt> 
<dd>Number of iterations, default is (ITER &gt; 0) default: 4</dd> 
<dt><b>-t|--threshold</b> &lt;float&gt;</dt> 
<dd>Threshold; default: 150</dd> 
<dt><b>-c|--contrast</b> &lt;float&gt;</dt> 
<dd>Change contrast before applying threshold; default: 1.3</dd> 
<dt><b>-a|--advanced</b> &lt;f|g|m|t|w&gt;</dt> 
<dd>Advanced settings. Possible options are:</dd>
</dl> <dl> 
<dt><b>f</b> Use gray images for computation. It's about two times faster but it usually returns worse results. You also have to change threshold to smaller value (around 100)</dt> 
 
<dt><b>g</b> Use gamma 2.2 correction instead of logarithm if input images are HDR</dt> 
 
<dt><b>m</b> Do not scale image, NOTE: slows down process</dt> 
 
<dt><b>t</b> Use simple threshold, may result in holes in images</dt> 
 
<dt><b>w</b> Compute &quot;complete&quot; weights, not only probabilities</dt> 

</dl> 
<dl> 
<dt><b>-w|--save</b> &lt;i|w&gt;</dt> 
<dd>Advanced save settings</dd>
</dl> <dl> 
<dt><b>i</b> Save initial weigths</dt> 
 
<dt><b>w</b> Save generated weigths</dt> 

</dl> 
<dl> 
<dt><b>-b</b> &lt;int&gt;</dt> 
<dd>Image cache BLOCKSIZE in kilobytes; default: 2048KB</dd> 
<dt><b>-m</b> &lt;int&gt;</dt> 
<dd>Set image CACHESIZE in megabytes; default: 1024MB</dd> 
<dt><b>-h|--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>-v|--verbose</b> &lt;0|1&gt;</dt> 
<dd>Verbose, repeat for more verbose output</dd>
</dl> <h2>AUTHORS</h2>
<p>Lukáš Jirkovský</p>
