---
title: "osmo-trx-uhd(1)"
name: "osmo-trx-uhd"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osmo-trx-uhd/"
description: "osmo-trx-uhd – SDR transceiver that implements Layer 1 of a GSM BTS"
---

<p>osmo-trx-uhd – SDR transceiver that implements Layer 1 of a GSM BTS</p> <h2>SYNOPSIS</h2>
<pre><code>osmo-trx [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>osmo-trx-uhd</b> command.</p>
<p><b>osmo-trx-uhd</b> is a software-defined radio transceiver that implements the Layer 1 physical layer of a BTS comprising the following 3GPP specifications:</p>
<p>For quickly getting started with a default configuration, run:</p>
<p><b>osmo-trx-uhd -C /usr/share/doc/osmo-trx/examples/osmo-trx.cfg</b></p>
<p>TS 05.01 &quot;Physical layer on the radio path&quot; <br/> TS 05.02 &quot;Multiplexing and Multiple Access on the Radio Path&quot; <br/> TS 05.04 &quot;Modulation&quot; <br/> TS 05.10 &quot;Radio subsystem synchronization&quot;</p>
<p>In this context, BTS is &quot;Base transceiver station&quot;. It's the stations that connect mobile phones to the mobile network.</p>
<p>3GPP is the &quot;3rd Generation Partnership Project&quot; which is the collaboration between different telecommunication associations for developing new generations of mobile phone networks. (post-2G/GSM)</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show command line options</dd> 
<dt><b>-C &lt;config&gt;</b></dt> 
<dd>Alternative config file. If not specified it looks for osm-trx.cfg in the current directory  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt;, for the Debian project (and may be used by others).</p>
