---
title: "agh-profile-gen(1)"
name: "agh-profile-gen"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agh-profile-gen/"
description: "agh-profile-gen – Sleep profile generator using various metrics."
---

<p>	agh-profile-gen -- Sleep profile generator using various metrics.</p> <h2>SYNOPSIS</h2>
<pre><code>edfcat OPTIONS FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>agh-profile-gen</b> produces PSD, MC or SWU profiles of an EEG recording.</p>
<dl> 
<dt><b>-h</b>, <b>--channel</b>=<i>CHANNEL</i></dt> 
<dd>use this channel (0-based)</dd> 
<dt><b>-i</b>, <b>--step</b>=<i>STEP</i></dt> 
<dd>step (sec)</dd> 
<dt><b>-M</b>, <b>--mc-params</b>=<i>SCOPE</i>:F0FC:BANDWIDTH:IIR_BACKPOLATE:GAIN:SMOOTH</dt> 
<dd>MC parameters</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PAGESIZE</i></dt> 
<dd>page size (sec)</dd> 
<dt><b>-P</b>, <b>--psd-params</b>=<i>BINSIZE</i></dt> 
<dd>PSD: binsize (sec, one of .1, .25, .5)</dd> 
<dt><b>-S</b>, <b>--swu-params</b>=<i>MIN_UPSWING_LEN</i></dt> 
<dd>SWU parameters</dd> 
<dt><b>-t</b>, <b>--profile</b>=<i>pms</i></dt> 
<dd>profile(s) to generate (p=PSD, m=MC, s=SWU)</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version  </dd>
</dl> <h2>SEE ALSO</h2>
<p>aghermann(1).</p> <h2>AUTHOR</h2>
<p>agh-profile-gen is written by Andrei Zavada &lt;johnhommer@gmail.com&gt; as part of the Aghermann project.</p>
