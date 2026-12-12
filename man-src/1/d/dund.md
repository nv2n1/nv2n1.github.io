---

title: "dund(1)"
name: "dund"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dund/"
description: "dund – BlueZ Bluetooth dial-up networking daemon"
---

<p> dund &#8211; BlueZ Bluetooth dial-up networking daemon</p>
<h2>DESCRIPTION</h2>
<p> DUN daemon</p>
<h2>SYNOPSIS</h2>
<p> dund &lt;options&gt; [pppd options]</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--show</code> <code>--list</code> <code>-l</code></dt>
<dd> Show active DUN connections</dd>
<dt><code>--listen</code> <code>-s</code></dt>
<dd> Listen for DUN connections</dd>
<dt><code>--dialup</code> <code>-u</code></dt>
<dd> Listen for dialup/telephone connections</dd>
<dt><code>--connect</code> <code>-c</code> &lt;bdaddr&gt;</dt>
<dd> Create DUN connection</dd>
<dt><code>--mrouter</code> <code>-m</code> &lt;bdaddr&gt;</dt>
<dd> Create mRouter connection</dd>
<dt><code>--search</code> <code>-Q[duration]</code></dt>
<dd> Search and connect</dd>
<dt><code>--kill</code> <code>-k</code> &lt;bdaddr&gt;</dt>
<dd> Kill DUN connection</dd>
<dt><code>--killall</code> <code>-K</code></dt>
<dd> Kill all DUN connections</dd>
<dt><code>--channel</code> <code>-C</code> &lt;channel&gt;</dt>
<dd> RFCOMM channel</dd>
<dt><code>--device</code> <code>-i</code> &lt;bdaddr&gt;</dt>
<dd> Source bdaddr</dd>
<dt><code>--nosdp</code> <code>-D</code></dt>
<dd> Disable SDP</dd>
<dt><code>--auth</code> <code>-A</code></dt>
<dd> Enable authentification</dd>
<dt><code>--encrypt</code> <code>-E</code></dt>
<dd> Enable encryption</dd>
<dt><code>--secure</code> <code>-S</code></dt>
<dd> Secure connection</dd>
<dt><code>--master</code> <code>-M</code></dt>
<dd> Become the master of a piconet</dd>
<dt><code>--nodetach</code> <code>-n</code></dt>
<dd> Do not become a daemon</dd>
<dt><code>--persist</code> <code>-p[interval]</code></dt>
<dd> Persist mode</dd>
<dt><code>--pppd</code> <code>-d</code> &lt;pppd&gt;</dt>
<dd> Location of the PPP daemon (pppd)</dd>
<dt><code>--msdun</code> <code>-X</code> [timeo]</dt>
<dd> Enable Microsoft dialup networking support</dd>
<dt><code>--activesync</code> <code>-a</code></dt>
<dd> Enable Microsoft ActiveSync networking</dd>
<dt><code>--cache</code> <code>-C</code> [valid]</dt>
<dd> Enable address cache </dd>
</dl>
