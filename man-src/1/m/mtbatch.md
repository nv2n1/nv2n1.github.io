---

title: "mtbatch(1)"
name: "mtbatch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtbatch/"
description: "mtbatch – Sends SMS in batch mode"
---

<p>mtbatch – Sends SMS in batch mode</p> <h2>SYNOPSIS</h2>
<pre><code>mtbatch [options] content-file receivers-file ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-v </b><i>number</i></dt> 
<dd>set log level for stderr logging</dd> 
<dt><b>-b </b><i>host</i></dt> 
<dd>defines the host of bearerbox (default: localhost)</dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>the smsbox port to connect to (default: 13002)</dd> 
<dt><b>-s</b></dt> 
<dd>inidicatr to use SSL for bearerbox connection (default: no)</dd> 
<dt><b>-i </b><i>smsbox-id</i></dt> 
<dd>defines the smsbox-id to be used for bearerbox connection (default: none)</dd> 
<dt><b>-f </b><i>sender</i></dt> 
<dd>which sender address should be used</dd> 
<dt><b>-n </b><i>service</i></dt> 
<dd>defines which service name should be logged (default: none)</dd> 
<dt><b>-a </b><i>account</i></dt> 
<dd>defines which account name should be logged (default: none)</dd> 
<dt><b>-d </b><i>seconds</i></dt> 
<dd>delay between message sending to bearerbox (default: 0)</dd> 
<dt><b>-r </b><i>smsc-id</i></dt> 
<dd>use a specific route for the MT traffic</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kannel/">kannel</a></b>(8)</p>
