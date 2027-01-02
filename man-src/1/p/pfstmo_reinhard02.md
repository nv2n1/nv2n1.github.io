---
title: "pfstmo_reinhard02(1)"
name: "pfstmo_reinhard02"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_reinhard02/"
description: "pfstmo_reinhard02 – Photographic Tone Reproduction for Digital Images"
---

<p>pfstmo_reinhard02 – Photographic Tone Reproduction for Digital Images</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_reinhard02 [--scales] [--key &lt;val&gt;] [--phi &lt;val&gt;] [--range &lt;val&gt;] [--lower &lt;val&gt;] [--upper &lt;val&gt;] [--temporal-coherent] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command implements a tone mapping operator as described in:</p>
<p>Photographic Tone Reproduction for Digital Images. E. Reinhard, M. Stark, P. Shirley, and J. Ferwerda. In ACM Transactions on Graphics, 2002.</p>
<p>According to the paper, results of this TMO require gamma correction.</p> <h2>OPTIONS</h2>
<dl> 
<dt>[--scales]</dt> 
<dd> <p>Use scales to calculate local adaptation. That means: use local version of this operator. By default, global version is used.</p> </dd> 
<dt>[--key &lt;val&gt;]</dt> 
<dd> <p>Set key value for the image (refer to paper for details). Default value: 0.18, accepted range &lt;0..1&gt;.</p> </dd> 
<dt>[--phi &lt;val&gt;]</dt> 
<dd> <p>Set phi value (refer to paper for details). Default value: 1.0, accepted range &gt;=0.0.</p> </dd> 
<dt>[--range &lt;val&gt;]</dt> 
<dd> <p>Set range size (refer to paper for details). Default value: 8, accepted range &gt;1.</p> </dd> 
<dt>[--lower &lt;val&gt;]</dt> 
<dd> <p>Set lower scale size (refer to paper for details). Default value: 1, accepted range &gt;=1.</p> </dd> 
<dt>[--upper &lt;val&gt;]</dt> 
<dd> <p>Set upper scale size (refer to paper for details). Default value: 43, accepted range &gt;=1.</p> </dd> 
<dt>[--temporal-coherent], [-t]</dt> 
<dd> <p>When this option is specified, tone mapping is time coherent for video sequences. Currently the option imposes that the average and maximum luminance value can change at most by 1% between two consecutive frames.</p> </dd> 
<dt>--verbose</dt> 
<dd> <p>Print additional information during program execution.</p> </dd> 
<dt>--help</dt> 
<dd> <p>Print list of commandline options.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_reinhard02 -s | pfsgamma -g 2.2 | pfsout memorial.png</dt> 
<dd> <p>Tone map image and save it in png format.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to Grzegorz Krawczyk &lt;krawczyk@mpi-sb.mpg.de&gt;.</p>
