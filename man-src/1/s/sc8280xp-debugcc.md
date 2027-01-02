---
title: "sc8280xp-debugcc(1)"
name: "sc8280xp-debugcc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc8280xp-debugcc/"
description: "debugcc – inspect Qualcomm clock controller configuration"
---

<p>debugcc – inspect Qualcomm clock controller configuration</p>
 <h2>SYNOPSIS</h2>
<pre><code>debugcc &lt;-p platform&gt; [-b block] &lt;-a | -l | clk&gt;
&lt;platform&gt;-debugcc [-b block] &lt;-a | -l | clk&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>debugcc</b> is a utility for inspecting and dumping clock controller information on Qualcomm SoCs. It provides access to clock tree data exposed by the debug clock controller framework and can list all known clocks, dump all clock states or query a specific clock.</p>
<p>The tool requires specifying a supported platform unless invoked via a symlink of the form <i>&lt;platform&gt;</i>-debugcc, in which case the platform is inferred automatically.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <b><i>platform</i></b></dt> 
<dd>Select the target platform. Mandatory unless the binary was invoked through a <i>&lt;platform&gt;</i>-debugcc symlink.  </dd> 
<dt><b>-b</b> <b><i>block</i></b></dt> 
<dd>Specify a clock controller block to inspect.  </dd> 
<dt><b>-a</b></dt> 
<dd>Dump all clocks for the platform.  </dd> 
<dt><b>-l</b></dt> 
<dd>List all available clocks for the platform.  </dd> 
<dt><i>clk</i></dt> 
<dd>Query a specific clock by name.  </dd>
</dl> <h2>SUPPORTED PLATFORMS</h2>
<p>The following platforms are supported:</p>

<pre>ipq8064
msm8936
msm8974
msm8994
msm8996
msm8998
qcm2290
qcs404
sc7180
sc8280xp
sdm845
sm6115
sm6125
sm6350
sm6375
sm8150
sm8250
sm8350
sm8450
sm8550
sm8650</pre>
 <h2>EXAMPLES</h2>
<dl> 
<dt>Dump all clocks on sdm845:</dt> 

</dl>

<pre>debugcc -p sdm845 -a</pre>

<dl> 
<dt>List clocks on sm8250:</dt> 

</dl>

<pre>debugcc -p sm8250 -l</pre>

<dl> 
<dt>Query a specific clock:</dt> 

</dl>

<pre>debugcc -p sc7180 gcc_uart1_clk</pre>

<dl> 
<dt>Using a platform symlink:</dt> 

</dl>

<pre>sdm845-debugcc -a</pre>
 <h2>AUTHOR</h2>
<p>Written by Linaro Ltd.</p>
 <h2>LICENSE</h2>
<p>BSD-3-Clause.</p>
