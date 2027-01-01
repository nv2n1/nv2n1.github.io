---

title: "dumpet(1)"
name: "dumpet"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dumpet/"
description: "dumpet – dump information about bootable CDs and other similar formats"
---

<p><code>dumpet</code> – dump information about bootable CDs and other similar formats</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dumpet</code></td> <td><code>--iso</code> <var>image</var> [<code>--dumpdisks</code>] [<code>--dumphex</code>|<code>--xml</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>dumpet</code> is a tool for debugging El Torito boot images.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-</code>?, <code>--help</code></dt> 
<dd>Display help information.</dd> 
<dt><code>-i</code>, <code>--iso</code> <var>image</var></dt> 
<dd>The file name of the input ISO image.</dd> 
<dt><code>-d</code>, <code>--dumpdisks</code></dt> 
<dd>Dump each El Torito boot image into a file. If <code>--xml</code> is not given, the files will be named <var>image</var>.1, <var>image</var>.2, etc. in sequence. Otherwise, <code>BootImage</code> tags will be added to the output XML document with the content of each boot image in hexadecimal.</dd> 
<dt><code>-h</code>, <code>--dumphex</code></dt> 
<dd>Dump each El Torito structure in hexadecimal. This option has no effect if <code>--xml</code> is given.</dd> 
<dt><code>-x</code>, <code>--xml</code></dt> 
<dd>Dump the El Torito structure to standard output as an XML document.</dd>
</dl> <h2>AUTHORS</h2>
<p>Peter Jones ⟨pjones@redhat.com⟩</p>
