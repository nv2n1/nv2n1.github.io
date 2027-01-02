---
title: "testj1939(1)"
name: "testj1939"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testj1939/"
description: "testj1939 – manual page for testj1939 2023.03-1build1"
---

<p>testj1939 – manual page for testj1939 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>testj1939 [OPTIONS] FROM TO</code></pre><h2>DESCRIPTION</h2>
<p>testj1939: demonstrate j1939 use</p>
<dl> 
<dt>FROM / TO</dt> 
<dd>- or [IFACE][:[SA][,[PGN][,NAME]]]</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print relevant API calls</dd> 
<dt><b>-s</b>[=<i>LEN</i>]</dt> 
<dd>Initial send of LEN bytes dummy data</dd> 
<dt><b>-r</b></dt> 
<dd>Receive (and print) data</dd> 
<dt><b>-e</b></dt> 
<dd>Echo incoming packets back This actually receives packets</dd> 
<dt><b>-c</b></dt> 
<dd>Issue connect()</dd> 
<dt><b>-p</b>=<i>PRIO</i></dt> 
<dd>Set priority to PRIO</dd> 
<dt><b>-P</b></dt> 
<dd>Promiscuous mode. Allow to receive all packets</dd> 
<dt><b>-b</b></dt> 
<dd>Do normal bind with SA+1 and rebind with actual SA</dd> 
<dt><b>-B</b></dt> 
<dd>Allow to send and receive broadcast packets.</dd> 
<dt><b>-o</b></dt> 
<dd>Omit bind</dd> 
<dt><b>-n</b></dt> 
<dd>Emit 64bit NAMEs in output</dd> 
<dt><b>-w[TIME]</b></dt> 
<dd>Return after TIME (default 1) seconds</dd>
</dl> <h2>EXAMPLES</h2>
<p>testj1939 can1 20</p>
