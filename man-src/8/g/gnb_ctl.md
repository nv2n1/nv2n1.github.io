---
title: "gnb_ctl(8)"
name: "gnb_ctl"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnb_ctl/"
description: "gnb_ctl – command to control VPN used by opengnb"
---

<p>gnb_ctl – command to control VPN used by opengnb</p> <h2>SYNOPSIS</h2>
<pre><code>gnb_ctl -b CTL_BLOCK [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>GNB Ctl version 1.0.0 protocol version 1.1.2</p> <h2>Command Summary:</h2>
<dl> 
<dt><b>-b</b>, <b>--ctl-block</b></dt> 
<dd>ctl block mapper file</dd> 
<dt><b>-a</b>, <b>--address</b></dt> 
<dd>operate address zone</dd> 
<dt><b>-c</b>, <b>--core</b></dt> 
<dd>operate core zone</dd> 
<dt><b>-r</b>, <b>--reachabl</b></dt> 
<dd>only output reachabl node</dd> 
<dt><b>-s</b>, <b>--show</b></dt> 
<dd>show info</dd>
</dl>
<p><b>--help</b></p> <h2>Example:</h2>
<dl> 
<dt>./gnb_ctl <b>--ctl_block=</b>./gnb.map</dt> 

</dl> <h2>SEE ALSO</h2>
<p>gnb_crypto(1), gnb(8), gnb_es(8)</p> <h2>HOMEPAGE</h2>
<p>Source Code and Documentation at https://github.com/gnbdev/opengnb</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 gnbdev&lt;gnbdev@qq.com&gt;</p>
