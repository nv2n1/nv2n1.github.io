---
title: "intelvbttool(8)"
name: "intelvbttool"
section: "8"
letter: "i"
url: "/docs/linux/man/8-intelvbttool/"
description: "intelvbttool – Parse VBT from VGA BIOS"
---

<p>intelvbttool – Parse VBT from VGA BIOS</p> <h2>SYNOPSIS</h2>
<pre><code>intelvbttool --&lt;SOURCECMD&gt; [filename] --&lt;DESTCMD&gt; [filename]</code></pre><h2>DESCRIPTION</h2>
<p>Parse VBT from VGA BIOS</p> <h2>OPTIONS</h2>
<p><b>-h</b> <b>--help</b></p> <h3>SOURCECMD</h3>
<p>Set the VBT source. Supports:</p>
<dl> 
<dt>--inlegacy</dt> 
<dd>Legacy BIOS area at phys. memory 0xc0000</dd> 
<dt>--invbt &lt;path&gt;</dt> 
<dd>Read raw Intel VBT file</dd> 
<dt>--inoprom</dt> 
<dd>Read VBT from Intel Option ROM file from &lt;path&gt;</dd>
</dl> <h3>DESTCMD</h3>
<p>Set the VBT destination. Supports:</p>
<dl> 
<dt>--outdump</dt> 
<dd>Print VBT in human readable form</dd> 
<dt>--outvbt &lt;path&gt;</dt> 
<dd>Write raw Intel VBT file to &lt;path&gt;</dd> 
<dt>--patchoprom &lt;path&gt;</dt> 
<dd>Patch existing Intel Option ROM at &lt;path&gt;</dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
