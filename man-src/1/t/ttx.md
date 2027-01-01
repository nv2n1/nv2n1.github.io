---

title: "ttx(1)"
name: "ttx"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttx/"
description: "ttx – tool for manipulating TrueType and OpenType fonts"
---

<p><code>ttx</code> – tool for manipulating TrueType and OpenType fonts</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ttx</code></td> <td>[<var>option ...</var>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ttx</code> is a tool for manipulating TrueType and OpenType fonts. It can convert TrueType and OpenType fonts to and from an XML-based format called TTX. TTX files have a ‘<code>.ttx</code>’ extension.</p>
<p>For each <var>file</var> argument it is given, <code>ttx</code> detects whether it is a ‘<code>.ttf</code>’, ‘<code>.otf</code>’ or ‘<code>.ttx</code>’ file and acts accordingly: if it is a ‘<code>.ttf</code>’ or ‘<code>.otf</code>’ file, it generates a ‘<code>.ttx</code>’ file; if it is a ‘<code>.ttx</code>’ file, it generates a ‘<code>.ttf</code>’ or ‘<code>.otf</code>’ file.</p>
<p>By default, every output file is created in the same directory as the corresponding input file and with the same name except for the extension, which is substituted appropriately. <code>ttx</code> never overwrites existing files; if necessary, it appends a suffix to the output file name before the extension, as in Arial#1.ttf.</p> <h3>General options</h3>
<dl> 
<dt><code>-h</code></dt> 
<dd>Display usage information.</dd> 
<dt><code>-d</code> <var>dir</var></dt> 
<dd>Write the output files to directory <var>dir</var> instead of writing every output file to the same directory as the corresponding input file.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Write the output to <var>file</var> instead of writing it to the same directory as the corresponding input file.</dd> 
<dt><code>-v</code></dt> 
<dd>Be verbose. Write more messages to the standard output describing what is being done.</dd> 
<dt><code>-a</code></dt> 
<dd>Allow virtual glyphs ID's on compile or decompile.</dd>
</dl> <h3>Dump options</h3>
<p>The following options control the process of dumping font files (TrueType or OpenType) to TTX files.</p>
<dl> 
<dt><code>-l</code></dt> 
<dd>List table information. Instead of dumping the font to a TTX file, display minimal information about each table.</dd> 
<dt><code>-t</code> <var>table</var></dt> 
<dd>Dump table <var>table</var>. This option may be given multiple times to dump several tables at once. When not specified, all tables are dumped.</dd> 
<dt><code>-x</code> <var>table</var></dt> 
<dd>Exclude table <var>table</var> from the list of tables to dump. This option may be given multiple times to exclude several tables from the dump. The <code>-t</code> and <code>-x</code> options are mutually exclusive.</dd> 
<dt><code>-s</code></dt> 
<dd>Split tables. Dump each table to a separate TTX file and write (under the name that would have been used for the output file if the <code>-s</code> option had not been given) one small TTX file containing references to the individual table dump files. This file can be used as input to <code>ttx</code> as long as the referenced files can be found in the same directory.</dd> 
<dt><code>-i</code></dt> 
<dd>Don't disassemble TrueType instructions. When this option is specified, all TrueType programs (glyph programs, the font program and the pre-program) are written to the TTX file as hexadecimal data instead of assembly. This saves some time and results in smaller TTX files.</dd> 
<dt><code>-y</code> <var>n</var></dt> 
<dd>When decompiling a TrueType Collection (TTC) file, decompile font number <var>n</var>, starting from 0.</dd>
</dl> <h3>Compilation options</h3>
<p>The following options control the process of compiling TTX files into font files (TrueType or OpenType):</p>
<dl> 
<dt><code>-m</code> <var>fontfile</var></dt> 
<dd>Merge the input TTX file <var>file</var> with <var>fontfile</var>. No more than one <var>file</var> argument can be specified when this option is used.</dd> 
<dt><code>-b</code></dt> 
<dd>Don't recalculate glyph bounding boxes. Use the values in the TTX file as is.</dd>
</dl> <h2>THE TTX FILE FORMAT</h2>
<p>You can find some information about the TTX file format in documentation.html. In particular, you will find in that file the list of tables understood by <code>ttx</code> and the relations between TrueType GlyphIDs and the glyph names used in TTX files.</p> <h2>EXAMPLES</h2>
<p>In the following examples, all files are read from and written to the current directory. Additionally, the name given for the output file assumes in every case that it did not exist before <code>ttx</code> was invoked.</p>
<p>Dump the TrueType font contained in FreeSans.ttf to FreeSans.ttx:</p>

<p><code>ttx FreeSans.ttf</code></p>
<p>Compile MyFont.ttx into a TrueType or OpenType font file:</p>

<p><code>ttx MyFont.ttx</code></p>
<p>List the tables in FreeSans.ttf along with some information:</p>

<p><code>ttx -l FreeSans.ttf</code></p>
<p>Dump the ‘cmap’ table from FreeSans.ttf to FreeSans.ttx:</p>

<p><code>ttx -t cmap FreeSans.ttf</code></p> <h2>NOTES</h2>
<p>On MS-Windows and MacOS, <code>ttx</code> is available as a graphical application to which files can be dropped.</p> <h2>SEE ALSO</h2>
<p>documentation.html</p>
<p><a href="/docs/linux/man/1-fontforge/">fontforge</a>(1), ftinfo(1), gfontview(1), xmbdfed(1), Font::TTF(3pm)</p> <h2>AUTHORS</h2>
<p><code>ttx</code> was written by Just van Rossum ⟨just@letterror.com⟩.</p>
<p>This manual page was written by Florent Rougon ⟨f.rougon@free.fr⟩ for the Debian GNU/Linux system based on the existing FontTools documentation. It may be freely used, modified and distributed without restrictions.</p>
