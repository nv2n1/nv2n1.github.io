---
title: "hwstamp_ctl(8)"
name: "hwstamp_ctl"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hwstamp_ctl/"
description: "hwstamp_ctl – set time stamping policy at the driver level"
---

<p>hwstamp_ctl – set time stamping policy at the driver level</p>
 <h2>SYNOPSIS</h2>
<pre><code>hwstamp_ctl -i interface [ -r
    rx-filter ] [ -t tx-type ] [ -v ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hwstamp_ctl</b> is a program used to set and get the hardware time stamping policy at the network driver level with the <b>SIOCSHWTSTAMP</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2). The <i>tx-type</i> and <i>rx-filter</i> values are hints to the driver what it is expected to do. If the requested fine-grained filtering for incoming packets is not supported, the driver may time stamp more than just the requested types of packets.</p>
<p>If neither <i>tx-type</i> nor <i>rx-filter</i> values are passed to the program, it will use the <b>SIOCGHWTSTAMP</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a>(2)</b> to non-destructively read the current hardware time stamping policy.</p>
<p>This program is a debugging tool. The <b>ptp4l</b>(8) program does not need this program to function, it will set the policy automatically as appropriate.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b><i> interface</i></dt> 
<dd>Specify the network interface of which the policy should be changed.</dd> 
<dt><b>-r</b><i> rx-filter</i></dt> 
<dd>Specify which types of incoming packets should be time stamped, <i>rx-filter</i> is an integer value.</dd> 
<dt><b>-t</b><i> tx-type</i></dt> 
<dd>Enable or disable hardware time stamping for outgoing packets, <i>tx-type</i> is an integer value.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a help message and list of possible values for <i>rx-filter</i> and <i>tx-type</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints the software version and exits.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b>ptp4l</b>(8)</p>
