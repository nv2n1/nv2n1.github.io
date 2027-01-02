---
title: "getsram(8)"
name: "getsram"
section: "8"
letter: "g"
url: "/docs/linux/man/8-getsram/"
description: "getsram – part of xscom utils"
---

<p>getsram – part of xscom utils</p> <h2>SYNOPIS</h2>
<dl> 
<dt><b>getsram</b> [-c | --chip <i>chip-id</i>] <i>addr</i></dt> 
 
<dt><b>getsram</b> [-n | --occ-channel <i>chan</i>]</dt> 
 
<dt><b>getsram</b> [-v | --version]</dt> 

</dl> <h2>DESCRIPTION</h2>
<p><b>getsram</b> utility provides an interface to query the OCC RAM of an OpenPower system.</p> <h3>Options</h3>
<dl> 
<dt><b>-c|--chip-id</b> <i>chip-id</i></dt> 
<dd>Specify chipset where to read register at <i>addr</i></dd> 
<dt><b>-n|--occ-channel</b></dt> 
<dd>Specify the channel : 0, 1, 2 or 3</dd> 
<dt><b>-v|--version</b></dt> 
<dd>Display version of the tool</dd>
</dl>
