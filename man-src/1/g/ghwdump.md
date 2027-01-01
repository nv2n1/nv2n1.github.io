---

title: "ghwdump(1)"
name: "ghwdump"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghwdump/"
description: "ghwdump – Dumps info contained in GHW files"
---

<p>ghwdump – Dumps info contained in GHW files</p> <h2>SYNTAX</h2>
<p>ghwdump [<i>option</i>]... <i>GHWFILE</i> [[<i>GHWFILE</i>]...]</p>
 <h2>DESCRIPTION</h2>
<p>Dumps information contained in GHW files for debugging purposes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Display types</dd> 
<dt><b>-h</b></dt> 
<dd>Display hierarchy</dd> 
<dt><b>-H</b></dt> 
<dd>Display hierarchy with full pathnames</dd> 
<dt><b>-T</b></dt> 
<dd>Display time</dd> 
<dt><b>-s</b></dt> 
<dd>Display signals (and time)</dd> 
<dt><b>-S</b></dt> 
<dd>Display strings</dd> 
<dt><b>-f</b> <i>LIST</i></dt> 
<dd>List of signals to display (default: all, example: -f 1,3,5-7,21-33)</dd> 
<dt><b>-l</b></dt> 
<dd>Display list of sections</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose  </dd>
</dl> <h2>AUTHORS</h2>
<p>Tristan Gingold</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gtkwave/">gtkwave</a></i>(1)</p>
