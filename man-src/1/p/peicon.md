---

title: "peicon(1)"
name: "peicon"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peicon/"
description: "peicon – extract icon resources from PE files"
---

<p>peicon – extract icon resources from PE files</p> <h2>Syntax</h2>
<p><b>peicon</b> [<b>-Llv] [</b><b>-o</b><b> </b><i>virtual-shift</i><b>] </b><i>file.exe</i><b></b></p> <h2>Description</h2>
<p>Extracts the icons from PE files. Icons will be written to files of the name pe-%x:%x.ico, where the first number is the icon group number and the second is the independent icon number.</p> <h2>Options</h2>
<dl> 
<dt><b>-L</b></dt> 
<dd>In addition to extracting icons, list the directory entries from the PE's resource section.</dd> 
<dt><b>-l</b></dt> 
<dd>In addition to extracting icons, list the file entries from the PE's resource section.</dd> 
<dt><b>-o</b> <i>n</i></dt> 
<dd>Subtract <i>n</i> from all resource entry offsets. This can be used when the offsets are relative to the mapped base address rather than the file start.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd>
</dl> <h2>See also</h2>
<p><b>hxtools</b>(7)</p>
