---
title: "ntfstruncate(8)"
name: "ntfstruncate"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfstruncate/"
description: "ntfstruncate – truncate a file on an NTFS volume"
---

<p>ntfstruncate – truncate a file on an NTFS volume</p> <h2>SYNOPSIS</h2>
<pre><code>ntfstruncate [options] device file
    [attr-type [attr-name]] new-length</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfstruncate</b> truncates (or extends) a specified attribute belonging to a file or directory, to a specified length.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfstruncate</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not using a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-l</b></dt> 
<dd>Display licensing information.</dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Simulate the truncation without actually write to device.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license of <b>ntfstruncate</b>.</dd> 
<dt><b>attr-type</b></dt> 
<dd>Define a particular attribute type to be truncated (advanced use only). By default, the unnamed $DATA attribute (the contents of a plain file) will be truncated. The attribute has to be specified by a number in decimal or hexadecimal : <table style="border-style: solid;"> <tr> <td><b>Hex</b></td> <td><b>Decimal</b></td> <td><b>Name</b></td> </tr> <tr> <td>0x10</td> <td>16</td> <td>&quot;$STANDARD_INFORMATION&quot;</td> </tr> <tr> <td>0x20</td> <td>32</td> <td>&quot;$ATTRIBUTE_LIST&quot;</td> </tr> <tr> <td>0x30</td> <td>48</td> <td>&quot;$FILE_NAME&quot;</td> </tr> <tr> <td>0x40</td> <td>64</td> <td>&quot;$OBJECT_ID&quot;</td> </tr> <tr> <td>0x50</td> <td>80</td> <td>&quot;$SECURITY_DESCRIPTOR&quot;</td> </tr> <tr> <td>0x60</td> <td>96</td> <td>&quot;$VOLUME_NAME&quot;</td> </tr> <tr> <td>0x70</td> <td>112</td> <td>&quot;$VOLUME_INFORMATION&quot;</td> </tr> <tr> <td>0x80</td> <td>128</td> <td>&quot;$DATA&quot;</td> </tr> <tr> <td>0x90</td> <td>144</td> <td>&quot;$INDEX_ROOT&quot;</td> </tr> <tr> <td>0xA0</td> <td>160</td> <td>&quot;$INDEX_ALLOCATION&quot;</td> </tr> <tr> <td>0xB0</td> <td>176</td> <td>&quot;$BITMAP&quot;</td> </tr> <tr> <td>0xC0</td> <td>192</td> <td>&quot;$REPARSE_POINT&quot;</td> </tr> <tr> <td>0xD0</td> <td>208</td> <td>&quot;$EA_INFORMATION&quot;</td> </tr> <tr> <td>0xE0</td> <td>224</td> <td>&quot;$EA&quot;</td> </tr> <tr> <td>0xF0</td> <td>240</td> <td>&quot;$PROPERTY_SET&quot;</td> </tr> <tr> <td>0x100</td> <td>256</td> <td>&quot;$LOGGED_UTILITY_STREAM&quot;</td> </tr> </table>  </dd> 
<dt><b>attr-name</b></dt> 
<dd>Define the name of the particular attribute type to be truncated (advanced use only).  </dd> 
<dt><b>new-length</b></dt> 
<dd>Specify the target size of the file. It will be rounded up to a multiple of the cluster size. A suffix of K, M, G, T, P or E may be appended to mean a multiplicative factor of a power of 1000. Similarly a suffix of Ki, Mi, Gi, Ti, Pi or Ei may be appended to mean a multiplicative factor of a power of 1024.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Resize to 100MB the file database.db located in the Data directory which is at the root of an NTFS file system.</p> <p><b>ntfstruncate /dev/sda1 Data/database.db 100M</b></p>
 <h2>BUGS</h2>
<p>There are no known problems with <b>ntfstruncate</b>. If you find a bug, please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfstruncate</b> was written by Anton Altaparmakov.</p> <h2>AVAILABILITY</h2>
<p><b>ntfstruncate</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8), <b><a href="/docs/linux/man/8-ntfsfallocate/">ntfsfallocate</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8).</p>
