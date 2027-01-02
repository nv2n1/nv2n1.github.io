---
title: "diskdefs(5)"
name: "diskdefs"
section: "5"
letter: "d"
url: "/docs/linux/man/5-diskdefs/"
description: "diskdefs – CP/M disk and file system format definitions"
---

<p>diskdefs – CP/M disk and file system format definitions</p> <h2>DESCRIPTION</h2>
<p>The diskdefs file contains CP/M format descriptions, because CP/M in general does not store those in the file system and there are no standards of any kind.</p>
<p>A diskdefs file consists of one or more entries of the format:</p>
 <pre><b>diskdef</b> <i>name</i>
  <b>seclen</b> <i>size</i>
  <b>tracks</b> <i>count</i>
  <b>sectrk</b> <i>count</i>
  <b>blocksize</b> <i>size</i>
  <b>maxdir</b> <i>count</i>
  [<b>dirblks</b> <i>count</i>]
  <b>boottrk</b> <i>number</i>
  [<b>bootsec</b> <i>number</i>]
  [<b>skew</b> <i>number</i>]
  [<b>skewtab</b> <i>sector</i>[<b>,</b><i>sector</i>]...]
  [<b>os</b> <b>2.2</b>|<b>3</b>|<b>isx</b>|<b>p2dos</b>|<b>zsys</b>]
  [<b>offset</b> <i>size</i>]
  [<b>logicalextents</b> <i>count</i>]
  [<b>libdsk:format</b> <i>name</i>]
<b>end</b></pre> 
<p><b>skew</b> and <b>skewtab</b> must only be used exclusively.</p>
<p>Comments are marked with a leading hash or semicolon and extend to the end of the line.</p>
<p>It is possible to reserve space after the directory beyond <b>maxdir</b> using an inflated DPB ALV0. If the format makes use of that, <b>dirblks</b> must be set.</p>
<p><b>bootsec</b> contains the total number of sectors used by the boot area. This is for CP/M systems that map multiple logical tracks onto a physical track. While raw disk images can be configured for doing the same, accessing libdsk images needs to be done by physical tracks.</p> <h2>SEE ALSO</h2>
<p><i>cpm</i>(5)</p>
