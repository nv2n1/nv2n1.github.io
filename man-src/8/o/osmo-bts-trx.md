---
title: "osmo-bts-trx(8)"
name: "osmo-bts-trx"
section: "8"
letter: "o"
url: "/docs/linux/man/8-osmo-bts-trx/"
description: "osmo-bts-trx – Base Transceiver Station for GSM"
---

<p><b>osmo-bts-trx </b>- Base Transceiver Station for GSM <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>osmo-bts-trx [options]</code></pre><h2>DESCRIPTION</h2>
<p>OsmoBTS is a software implementation of Layer2/3 of a BTS. It implements the following protocols/interfaces:</p> <ul> <li>LAPDm (GSM 04.06)</li> <li>RTP</li> <li>A-bis/IP in IPA multiplex</li> <li>OML (GSM TS 12.21)</li> <li>RSL (GSM TS 08.58)</li>
</ul> <p>OsmoBTS is modular and has support for multiple back-ends. A back-end talks to a specific L1/PHY implementation of the respective BTS hardware. Based on this architecture, it should be relatively easy to add a new back-end to support so-far unsupported GSM PHY/L1 and associated hardware. <br/>
</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-h</b>,<b>--help</b></b></dt> 
<dd>this text</dd> 
<dt><b><b>-d</b>,<b>--debug</b> MASK</b></dt> 
<dd>Enable debugging (e.g. <b>-d</b> DRSL:DOML:DLAPDM)</dd> 
<dt><b><b>-D</b>,<b>--daemonize</b></b></dt> 
<dd>For the process into a background daemon</dd> 
<dt><b><b>-c</b>,<b>--config-file</b></b></dt> 
<dd>Specify the filename of the config file</dd> 
<dt><b><b>-s</b>,<b>--disable-color</b></b></dt> 
<dd>Don't use colors in stderr log output</dd> 
<dt><b><b>-T</b>,<b>--timestamp</b></b></dt> 
<dd>Prefix every log line with a timestamp</dd> 
<dt><b><b>-V</b>,<b>--version</b></b></dt> 
<dd>Print version information and exit</dd> 
<dt><b><b>-e</b>,<b>--log-level</b></b></dt> 
<dd>Set a global log-level</dd> 
<dt><b><b>-r</b>,<b>--realtime</b> PRIO</b></dt> 
<dd>Set realtime scheduler with given prio</dd> 
<dt><b><b>-i</b>,<b>--gsmtap-ip</b></b></dt> 
<dd>The destination IP used for GSMTAP.</dd> 
<dt><b><b>-t</b>,<b>--trx-num</b></b></dt> 
<dd>Set number of TRX (default=1)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>osmo-trx-uhd</b>(1), <b>osmo-bsc</b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>
