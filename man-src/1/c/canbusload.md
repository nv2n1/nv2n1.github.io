---
title: "canbusload(1)"
name: "canbusload"
section: "1"
letter: "c"
url: "/docs/linux/man/1-canbusload/"
description: "canbusload – manual page for canbusload 2023.03-1build1"
---

<p>canbusload – manual page for canbusload 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>canbusload [options] &lt;CAN interface&gt;+</code></pre><h2>DESCRIPTION</h2>
<p>canbusload - monitor CAN bus load.</p>
<dl> 
 
<dd>(use CTRL-C to terminate canbusload)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>(show current time on the first line)</dd> 
<dt><b>-c</b></dt> 
<dd>(colorize lines)</dd> 
<dt><b>-b</b></dt> 
<dd>(show bargraph in 5% resolution)</dd> 
<dt><b>-r</b></dt> 
<dd>(redraw the terminal - similar to top)</dd> 
<dt><b>-i</b></dt> 
<dd>(ignore bitstuffing in bandwidth calculation)</dd> 
<dt><b>-e</b></dt> 
<dd>(exact calculation of stuffed bits)</dd>
</dl>
<p>Up to 16 CAN interfaces with mandatory bitrate can be specified on the commandline in the form: &lt;ifname&gt;@&lt;bitrate&gt;[,&lt;dbitrate&gt;]</p>
<p>The bitrate is mandatory as it is needed to know the CAN bus bitrate to calculate the bus load percentage based on the received CAN frames. Due to the bitstuffing estimation the calculated busload may exceed 100%. For each given interface the data is presented in one line which contains:</p>
<p>(interface) (received CAN frames) (used bits total) (used bits for payload)</p> <h2>EXAMPLES</h2>
<p>user$&gt; canbusload can0@100000 can1@500000 can2@500000 can3@500000 -r -t -b -c</p>
<p>canbusload 2014-02-01 21:13:16 (worst case bitstuffing)</p>
<dl> 
<dt>can0@100000</dt> 
<dd>805 74491 36656 74% |XXXXXXXXXXXXXX......|</dd> 
<dt>can1@500000</dt> 
<dd>796 75140 37728 15% |XXX.................|</dd> 
<dt>can2@500000</dt> 
<dd>0 0 0 0% |....................|</dd> 
<dt>can3@500000</dt> 
<dd>47 4633 2424 0% |....................|</dd>
</dl>
