---
title: "dmascc_cfg(8)"
name: "dmascc_cfg"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dmascc_cfg/"
description: "dmascc_cfg – Configure dmascc devices"
---

<p>dmascc_cfg – Configure dmascc devices</p> <h2>SYNOPSIS</h2>
<pre><code>dmascc_cfg &lt;interface&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>dmascc_cfg</b> is used to configure dmascc devices such as PI2 and PackeTwin cards. The <b>--show</b> option can be used by any user, all other options must be used by root.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--speed </b><i><i>frequency</i></i></dt> 
<dd>Set frequency of baud rate generator to <i>frequency</i>. A value of 0 disables the baud rate generator and the digital PLL. Use the <b>--show</b> option to check whether the frequency you selected could be approximated with sufficient accuracy.</dd> 
<dt><b>--nrzi </b><i>[<i>0</i>|<i>1</i>]</i></dt> 
<dd><i>0</i> selects NRZ mode, <i>1</i> selects NRZI mode.</dd> 
<dt><b>--clocks </b><i><i>integer</i></i></dt> 
<dd>Set the clock mode. You may <b>OR</b> together three choices (other values are not supported and may cause strange results).</dd>
</dl>
<p>TX clock pin:</p>
<dl> 
 
<dd>0x00 input <br/> 0x05 output TX clock * <br/> 0x06 output baud rate generator * <br/> 0x07 output digital PLL *</dd>
</dl>
<p>TX clock source:</p>
<dl> 
 
<dd>0x00 RX clock pin <br/> 0x08 TX clock pin # <br/> 0x10 baud rate generator <br/> 0x18 digital PLL +</dd>
</dl>
<p>RX clock source:</p>
<dl> 
 
<dd>0x00 RX clock pin <br/> 0x20 TX clock pin <br/> 0x40 baud rate generator <br/> 0x60 digital PLL +</dd>
</dl>
<p>* Not allowed on PI2 Port A if J3 is installed.</p>
<p># TX clock pin must be configured as input.</p>
<p>+ Speed must be equal to 32 times the baud rate.</p>
<dl> 
<dt><b>--txdelay </b><i><i>milliseconds</i></i></dt> 
<dd>Set transmit delay to <i>milliseconds</i>. Maximum is 2500 ms.</dd> 
<dt><b>--txtime </b><i><i>seconds</i></i></dt> 
<dd>Set maximum time the transmitter may be active to <i>seconds</i>.</dd> 
<dt><b>--sqdelay </b><i><i>milliseconds</i></i></dt> 
<dd>Set the squelch delay to <i>milliseconds</i>. Maximum delay is 2500 ms.</dd> 
<dt><b>--slottime </b><i><i>milliseconds</i></i></dt> 
<dd>Set the slot time to <i>milliseconds</i>. Maximum slottime is 2500 ms.</dd> 
<dt><b>--waittime </b><i><i>milliseconds</i></i></dt> 
<dd>Set the minimum time between the transmitter turning off to when it turns on to <i>milliseconds</i>. Maximum wait time is 2500 ms.</dd> 
<dt><b>--persist </b><i><i>f</i></i></dt> 
<dd>Set the persistence parameter to <i>f</i>. Must be between 0 and 255 (inclusive).</dd> 
<dt><b>--dma </b><i><i>channel</i></i></dt> 
<dd>Set the DMA channel to <i>channel</i>. Can be 1 or 3. Setting to 0 disables DMA.</dd>
</dl> <h2>BUGS</h2>
<p><b>dmascc_cfg</b> does not check the parameters for validity. The driver or kernel may crash if you specify invalid values.</p> <h2>AUTHORS</h2>
<pre>Klaus Kudielka
This manual page written by Craig Small &lt;csmall@small.dropbear.id.au&gt;</pre>
