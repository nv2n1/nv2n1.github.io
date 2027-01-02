---
title: "bs11_config(1)"
name: "bs11_config"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bs11_config/"
description: "bs11_config – Configuration of BS-11 BTS via RS232"
---

<p><b>bs11_config </b>- Configuration of BS-11 BTS via RS232 <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>bs11_config [options] [command]</code></pre><h2>DESCRIPTION</h2>
<p><b>bs11_config</b> is a small commandline program that can be used to configure the BS-11? BTS using its RS232 link.</p>
<p>It can perform a subset of the functions that are typically performed using the Siemens LMT (Local Maintenance Terminal) software, such as</p> <dl> 
<dt><b>-</b></dt> 
<dd>querying some essential configuration values</dd> 
<dt><b>-</b></dt> 
<dd>creating and deleting TRX1 objects</dd> 
<dt><b>-</b></dt> 
<dd>download of SAFETY LOAD software</dd> 
<dt><b>-</b></dt> 
<dd>download of BTS software</dd> 
<dt><b>-</b></dt> 
<dd>creating an initial configuration (such as creating BBSIG,CCLK,PA,... objects)</dd> 
<dt><b>-</b></dt> 
<dd>setting the Tx output power of the RF amplifier</dd>
</dl> <p>It is part of the OpenBSC base station controller software from Osmocom.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>,<b>--help</b></b></dt> 
<dd>Print this help text</dd> 
<dt><b><b>-p</b>,<b>--port</b> &lt;/dev/ttyXXX&gt;</b></dt> 
<dd>Specify serial port</dd> 
<dt><b><b>-s</b>,<b>--software</b> &lt;file&gt;</b></dt> 
<dd>Specify Software file</dd> 
<dt><b><b>-S</b>,<b>--safety</b> &lt;file&gt;</b></dt> 
<dd>Specify Safety Load file</dd> 
<dt><b><b>-d</b>,<b>--delay</b> &lt;ms&gt;</b></dt> 
<dd>Specify delay in milliseconds</dd> 
<dt><b><b>-D</b>,<b>--disconnect</b></b></dt> 
<dd>Disconnect BTS from BSC</dd> 
<dt><b><b>-w</b>,<b>--win-size</b> &lt;num&gt;</b></dt> 
<dd>Specify Window Size</dd> 
<dt><b><b>-f</b>,<b>--forced</b></b></dt> 
<dd>Force Software Load</dd>
</dl> <h2>SUPPORTED COMMANDS</h2>
<dl> 
<dt><b>query</b></dt> 
<dd>Query the BS-11 about serial number and configuration</dd> 
<dt><b>disconnect</b></dt> 
<dd>Disconnect A-bis link (go into administrative state)</dd> 
<dt><b>resconnect</b></dt> 
<dd>Reconnect A-bis link (go into normal state)</dd> 
<dt><b>restart</b></dt> 
<dd>Restart the BTS</dd> 
<dt><b>software</b></dt> 
<dd>Download Software (only in administrative state)</dd> 
<dt><b>create-trx1</b></dt> 
<dd>Create objects for TRX1 (Danger: Your BS-11 might overheat)</dd> 
<dt><b>delete-trx1</b></dt> 
<dd>Delete objects for TRX1</dd> 
<dt><b>pll-e1-locked</b></dt> 
<dd>Set the PLL to be locked to E1 clock</dd> 
<dt><b>pll-standalone</b></dt> 
<dd>Set the PLL to be in standalone mode</dd> 
<dt><b>pll-setvalue &lt;value&gt;</b></dt> 
<dd>Set the PLL set value</dd> 
<dt><b>pll-workvalue &lt;value&gt;</b></dt> 
<dd>Set the PLL work value</dd> 
<dt><b>oml-tei</b></dt> 
<dd>Set OML E1 TS and TEI</dd> 
<dt><b>bport0-star</b></dt> 
<dd>Set BPORT0 line config to star</dd> 
<dt><b>bport0-multidrop</b></dt> 
<dd>Set BPORT0 line config to multidrop</dd> 
<dt><b>bport1-multidrop</b></dt> 
<dd>Set BPORT1 line config to multidrop</dd> 
<dt><b>create-bport1</b></dt> 
<dd>Create BPORT1 object</dd> 
<dt><b>delete-bport1</b></dt> 
<dd>Delete BPORT1 object</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>isdnsync</b>(1), <b>osmo-bsc</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>
