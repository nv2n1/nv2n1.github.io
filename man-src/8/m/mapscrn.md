---
title: "mapscrn(8)"
name: "mapscrn"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mapscrn/"
description: "mapscrn – load screen output mapping table"
---

<p>mapscrn – load screen output mapping table</p> <h2>SYNOPSIS</h2>
<pre><code>mapscrn [options] mapfile</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mapscrn</b> command is obsolete - its function is now built-in into setfont. However, for backwards compatibility it is still available as a separate command.</p>
<p>The <i>mapscrn</i> command loads a user defined output character mapping table into the console driver. The console driver may be later put into <b>use user-defined mapping table</b> mode by outputting a special escape sequence to the console device. This sequence is <i>&lt;esc&gt;(K</i> for the <b>G0</b> character set and <i>&lt;esc&gt;)K</i> for the <b>G1</b> character set. When the <i>-o</i> option is given, the old map is saved in <i>map.orig.</i></p> <h2>USE</h2>
<p>There are two kinds of mapping tables: direct-to-font tables, that give a font position for each user byte value, and user-to-unicode tables that give a unicode value for each user byte. The corresponding glyph is now found using the unicode index of the font. The command</p>
<p>mapscrn trivial</p><p>sets up a one-to-one direct-to-font table where user bytes directly address the font. This is useful for fonts that are in the same order as the character set one uses. A command like</p><p>mapscrn 8859-2</p><p>sets up a user-to-unicode table that assumes that the user uses ISO 8859-2.</p><h2>INPUT FORMAT</h2>
<p>The <i>mapscrn</i> command can read the map in either of two formats: <br/> 1. 256 or 512 bytes binary data <br/> 2. two-column text file <br/> Format (1) is a direct image of the translation <i>table. The 256-bytes tables are direct-to-font,</i> the 512-bytes tables are user-to-unicode tables. Format (2) is used to fill the <i>table</i> as follows: cell with offset mentioned in the first column is filled with the value mentioned in the second column. When values larger than 255 occur, or values are written using the U+xxxx notation, the table is assumed to be a user-to-unicode table, otherwise it is a direct-to-font table.</p>
<p>Values in the file may be specified in one of several <b>formats:</b> <br/> <b>1. Decimal:</b> String of decimal digits not starting with '0' <br/> <b>2. Octal:</b> String of octal digits beginning with '0'. <br/> <b>3. Hexadecimal:</b> String of hexadecimal digits preceded by &quot;0x&quot;. <br/> <b>4. Unicode:</b> String of four hexadecimal digits preceded by &quot;U+&quot;. <br/> <b>5. Character:</b> Single character enclosed in single quotes. (And the binary value is used.) Note that blank, comma, tab character and '#' cannot be specified with this format. <br/> <b>6. UTF-8 Character:</b> Single (possibly multi-byte) UTF-8 character, enclosed in single quotes.</p>
<p>Note that control characters (with codes &lt; 32) cannot be re-mapped with <i>mapscrn</i> because they have special meaning for the driver.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save the old map to the <i>FILE</i>.</dd> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be more verbose.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/consoletrans</i></dt> 
<dd>The default directory for screen mappings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-setfont/">setfont</a></i>(8)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 1993 Eugene G. Crosser <br/> &lt;crosser@pccross.msk.su&gt; <br/> This software and documentation may be distributed freely.</p>
