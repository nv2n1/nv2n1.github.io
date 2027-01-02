---
title: "genwqe_vpdupdate(1)"
name: "genwqe_vpdupdate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_vpdupdate/"
description: "genwqe_vpdupdate – IBM Hardware Accelerator Tool."
---

<p>genwqe_vpdupdate – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_vpdupdate [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print usage information</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl>
<p><b>-C</b>, <b>--card</b>=<i>CARDNO</i></p>
<p><b>-f</b>, <b>--file</b>=<i>VPD</i>.BIN</p>
<dl> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>use multiple d to increase dump info</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>set this flag for update VPD</dd> 
<dt><b>-s</b>, <b>--show</b></dt> 
<dd>set this flag to display VPD from a card</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose level, use multiple v's to increase</dd>
</dl>
<p>This utility updates the Genwqes FLASH with new VPD information from a *.bin file. Do not disconnect the card from power while updating. Ensure you have the correct update image. Use of incorrect images or interrupting the update will make the card unusable. In this case you need a USB-Blaster utility or similar to get it working again.</p> <h3>Example flashing new vpd to GenWQE card:</h3>
<dl> 
 
<dd>./genwqe_vpdupdate <b>-C0</b> <b>-f</b> vpd.bin</dd>
</dl> <h3>Example to display vpd from GenWQE card to stdout:</h3>
<dl> 
 
<dd>./genwqe_vpdupdate <b>-C0</b> <b>-s</b></dd>
</dl> <h3>Example to display and dump vpd from GenWQE card to stdout:</h3>
<dl> 
 
<dd>./genwqe_vpdupdate <b>-C0</b> <b>-s</b> <b>-d</b></dd>
</dl>
