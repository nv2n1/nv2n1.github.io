---
title: "genwqe_echo(1)"
name: "genwqe_echo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_echo/"
description: "genwqe_echo – IBM Hardware Accelerator Tool."
---

<p>genwqe_echo – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_echo [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>-h</b>, <b>--help</b></p>
<p><b>-v</b>, <b>--verbose</b></p>
<dl> 
<dt><b>-C</b>, <b>--card</b>=<i>CARDNO</i>|RED</dt> 
<dd>Note: RED is for Card Redundant mode</dd>
</dl>
<p><b>-A</b>, <b>--accelerator-type</b>=<i>GENWQE</i>|CAPI CAPI is only available for System p</p>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>quiece output</dd>
</dl>
<p><b>-V</b>, <b>--version</b></p>
<p><b>-H</b>, <b>--hardware-version</b></p>
<p><b>-c</b>, <b>--count</b>=<i>COUNT</i></p>
<dl> 
<dt><b>-X</b>, <b>--cpu</b>=<i>CPU</i></dt> 
<dd>only run on this CPU number</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>create extended debug data on failure</dd> 
<dt><b>-e</b>, <b>--exit-on-err</b></dt> 
<dd>exit program when seeing an error</dd>
</dl>
<p><b>-f</b>, <b>--flood</b></p>
<dl> 
<dt><b>-l</b>, <b>--preload</b>=<i>1</i>..N</dt> 
<dd>N &lt;= 64</dd>
</dl>
<p><b>-i</b>, <b>--interval</b>=<i>INTERVAL_USEC</i></p>
<p><b>-s</b>, <b>--string</b>=<i>TESTSTRING</i></p>
<dl> 
<dt><b>-p</b>, <b>--polling</b></dt> 
<dd>use DDCB polling mode.</dd>
</dl>
<p>This utility sends echo DDCBs either to the service layer or other chip units. It can be used to check the cards health and/or to produce stress on the card to verify its correct function.</p>
