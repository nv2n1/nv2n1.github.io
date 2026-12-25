---
title: "ntfscat(8)"
name: "ntfscat"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfscat/"
description: "ntfscat – print NTFS files and streams on the standard output"
---

<p>ntfscat – print NTFS files and streams on the standard output</p> <h2>SYNOPSIS</h2>
<pre><code>[options] device [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfscat</b> will read a file or stream from an NTFS volume and display the contents on the standard output.</p>
<p>The case of the filename passed to <b>ntfscat</b> is ignored.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfscat</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-a</b>, <b>--attribute</b> TYPE</dt> 
<dd>Display the contents of a particular attribute type. By default, the unnamed $DATA attribute will be shown. The attribute can be specified by a number in decimal or hexadecimal, or by name. <table style="border-style: solid;"> <tr> <td><b>Hex</b></td> <td><b>Decimal</b></td> <td><b>Name</b></td> </tr> <tr> <td>0x10</td> <td>16</td> <td>&quot;$STANDARD_INFORMATION&quot;</td> </tr> <tr> <td>0x20</td> <td>32</td> <td>&quot;$ATTRIBUTE_LIST&quot;</td> </tr> <tr> <td>0x30</td> <td>48</td> <td>&quot;$FILE_NAME&quot;</td> </tr> <tr> <td>0x40</td> <td>64</td> <td>&quot;$OBJECT_ID&quot;</td> </tr> <tr> <td>0x50</td> <td>80</td> <td>&quot;$SECURITY_DESCRIPTOR&quot;</td> </tr> <tr> <td>0x60</td> <td>96</td> <td>&quot;$VOLUME_NAME&quot;</td> </tr> <tr> <td>0x70</td> <td>112</td> <td>&quot;$VOLUME_INFORMATION&quot;</td> </tr> <tr> <td>0x80</td> <td>128</td> <td>&quot;$DATA&quot;</td> </tr> <tr> <td>0x90</td> <td>144</td> <td>&quot;$INDEX_ROOT&quot;</td> </tr> <tr> <td>0xA0</td> <td>160</td> <td>&quot;$INDEX_ALLOCATION&quot;</td> </tr> <tr> <td>0xB0</td> <td>176</td> <td>&quot;$BITMAP&quot;</td> </tr> <tr> <td>0xC0</td> <td>192</td> <td>&quot;$REPARSE_POINT&quot;</td> </tr> <tr> <td>0xD0</td> <td>208</td> <td>&quot;$EA_INFORMATION&quot;</td> </tr> <tr> <td>0xE0</td> <td>224</td> <td>&quot;$EA&quot;</td> </tr> <tr> <td>0xF0</td> <td>240</td> <td>&quot;$PROPERTY_SET&quot;</td> </tr> <tr> <td>0x100</td> <td>256</td> <td>&quot;$LOGGED_UTILITY_STREAM&quot;</td> </tr> </table>  <p><b>Notes</b> The attribute names may be given without the leading $ symbol. <br/> If you use the $ symbol, you must quote the name to prevent the shell interpreting the name.</p> </dd> 
<dt><b>-n</b>, <b>--attribute-name</b> NAME</dt> 
<dd>Display this named attribute, stream.</dd> 
<dt><b>-i</b>, <b>--inode</b> NUM</dt> 
<dd>Specify a file by its inode number instead of its name.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not using a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license <b>ntfscat</b>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Display the contents of a file in the root of an NTFS volume.</p> <p><b>ntfscat /dev/hda1 boot.ini</b></p>
<p>Display the contents of a file in a subdirectory of an NTFS volume.</p><p><b>ntfscat /dev/hda1 /winnt/system32/drivers/etc/hosts</b></p>
<p>Display the contents of the $INDEX_ROOT attribute of the root directory (inode 5).</p><p><b>ntfscat /dev/hda1 -a INDEX_ROOT -i 5 | hexdump -C</b></p>
 <h2>BUGS</h2>
<p>There are no known problems with <b>ntfscat</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfscat</b> was written by Richard Russon, Anton Altaparmakov and Szabolcs Szakacsits. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfscat</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p>Read <b><a href="/docs/linux/man/8-libntfs/">libntfs</a></b>(8) for details how to access encrypted files.</p>
<p><b><a href="/docs/linux/man/8-libntfs/">libntfs</a></b>(8), <b><a href="/docs/linux/man/8-ntfsls/">ntfsls</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
