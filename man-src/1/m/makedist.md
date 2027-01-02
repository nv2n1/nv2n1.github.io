---
title: "makedist(1)"
name: "makedist"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makedist/"
description: "makedist – a distribution kit maker"
---

<p>makedist – a distribution kit maker</p> <h2>SYNOPSIS</h2>
<pre><code>makedist [ -dhqvV ] [ -c dir ] [ -s size ] [-f manifest ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Makedist</i> is a rather simpleminded shar program that knows how to pack files into multiple kits of approximately 50000 bytes each. The shar scripts produced assume very little about the target machine; there is correspondingly little error checking done compared to other shar programs. Alternatively, with the <b>-c</b> option, you can create a directory containing the whole source tree, and then pack it up using your own shell archiver.</p>
<p>If you are using the copyright expansion feature (as determined by <i>packinit</i>), then you have to pack your distribution using this program to ensure the copyright is correctly set.</p>
<p>In order to run <i>makedist</i> you have to do two things:</p>
<dl> 
<dt>1)</dt> 
<dd>Create a .package file in the package's top-level directory by running <i>packinit</i>. This program will ask you about your package and remember what you tell it so that all the <i>dist</i> programs can be smart.</dd> 
<dt>2)</dt> 
<dd>Create a MANIFEST.new file in your top-level directory that lists all the files in your package. The filename should be the first field on each line. After some whitespace you can add a comment describing your file (briefly).</dd>
</dl>
<p>After running <i>makedist</i>, you will have a set of kits in your top-level directory. If your package name is &quot;foo&quot;, they will be named foo.kit1, foo.kit2, etc. The file created PACKLIST file is automatically added to the distribution and tells which files come with which kits. If you used the <b>-c</b> option, you will end-up with a single directory instead, containing the whole distribution, ready to be sent to the end-user.</p>
<p>If a file is too large to be packed as-is in one archive, it will be automatically split in smaller parts. Only the first 11 characters of the file will be kept though, and <i>makedist</i> will abort if two distinct files are to be split and have the same 11 first characters in their names. The split files will automatically be reconstructed at the end of the archive extraction by running a script generated in PACKNOTES.</p>
<p>You may then mail your kits via <i>kitsend</i> or post them with <i>kitpost</i>.</p> <h2>OPTIONS</h2>
<p>The following options are handled by <i>makedist</i>:</p>
<dl> 
<dt><b>-c <i>dir</i></b></dt> 
<dd>Tell <i>makedist</i> that the distribution should be copied (mirrored) in the specified directory, instead of producing shell archives. Compatible with the <b>-q</b> option.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debug mode. Probably not useful.</dd> 
<dt><b>-f</b><i> file</i></dt> 
<dd>Use <i>file</i> as manifest. By default, MANIFEST.new is used.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-q</b></dt> 
<dd>Quick production of the kits: the checked-out version of the files is used, instead of using the RCS file to actually get the latest checked-in version. This will save some considerable time, but you have to be sure the checked-out version is up-to-date or you might end up with an inconsistent package.</dd> 
<dt><b>-s</b><i> size</i></dt> 
<dd>Set maximum kit size to <i>size</i> bytes.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode: trace kit building process or tree mirroring.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd>
</dl> <h2>AUTHORS</h2>
<p>Larry Wall &lt;lwall@netlabs.com&gt; (version 2.0) <br/> Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt;</p> <h2>FILES</h2>
<p>Creates ./$package.kit* unless <b>-c</b> option is used. <br/> PACKLIST and PACKNOTES are also temporarily created.</p> <h2>SEE ALSO</h2>
<p>kitsend(1), kitpost(1), metaconfig(1), patcol(1)</p>
