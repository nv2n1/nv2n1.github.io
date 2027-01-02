---
title: "gnb_es(8)"
name: "gnb_es"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gnb_es/"
description: "gnb_es – Environment Service for opengnb"
---

<p>gnb_es – Environment Service for opengnb</p> <h2>SYNOPSIS</h2>
<pre><code>gnb_es -b CTL_BLOCK [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>gnb_es use Service version 1.0.0 protocol version 1.1.2</p> <h2>Command Summary:</h2>
<dl> 
<dt><b>-b</b>, <b>--ctl-block</b></dt> 
<dd>ctl block mapper file</dd> 
<dt><b>-s</b>, <b>--service</b></dt> 
<dd>service mode</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>daemon</dd> 
<dt><b>-L</b>, <b>--discover-in-lan</b></dt> 
<dd>discover in lan</dd> 
<dt><b>--upnp</b></dt> 
<dd>upnp</dd> 
<dt><b>--resolv</b></dt> 
<dd>resolv</dd> 
<dt><b>--dump-address</b></dt> 
<dd>dump address</dd> 
<dt><b>--broadcast-addres</b></dt> 
<dd>broadcast addre</dd> 
<dt><b>--pid-file</b></dt> 
<dd>pid file</dd> 
<dt><b>--wan-address6-file</b></dt> 
<dd>wan address6 file</dd> 
<dt><b>--if-up</b></dt> 
<dd>call at interface up</dd> 
<dt><b>--if-down</b></dt> 
<dd>call at interface down</dd> 
<dt><b>--log-udp4</b></dt> 
<dd>send log to the address ipv4 default is '127.0.0.1:9000'</dd> 
<dt><b>--log-udp-type</b></dt> 
<dd>the log udp type 'binary' or 'text' default is 'binary'</dd>
</dl>
<p><b>--help</b></p> <h2>Example:</h2>
<dl> 
<dt>./gnb_es <b>--ctl_block=</b>./gnb.map <b>-s</b> <b>--upnp</b></dt> 
 
<dt>./gnb_es <b>--ctl_block=</b>./gnb.map <b>-s</b> <b>--resolv</b></dt> 

</dl> <h2>SEE ALSO</h2>
<p>gnb_crypto(1), gnb(8), gnb_ctl(8)</p> <h2>HOMEPAGE</h2>
<p>Source Code and Documentation at https://github.com/gnbdev/opengnb</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2022 gnbdev&lt;gnbdev@qq.com&gt;</p>
