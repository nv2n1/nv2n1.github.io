---
title: "ntfsinfo(8)"
name: "ntfsinfo"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfsinfo/"
description: "ntfsinfo – dump a file's attributes"
---

<p>ntfsinfo – dump a file's attributes</p> <h2>SYNOPSIS</h2>
<pre><code>ntfsinfo [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfsinfo</b> will dump the attributes of inode <i>inode-number</i> or the file <i>path-filename</i> and/or information about the mft ( <i>-m</i> option). Run ntfsinfo without arguments for a full list of options.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfsinfo</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-F</b>, <b>--file</b> FILE</dt> 
<dd>Show information about this file</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not overwriting an existing file. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-i</b>, <b>--inode</b> NUM</dt> 
<dd>Show information about this inode.</dd> 
<dt><b>-m</b>, <b>--mft</b></dt> 
<dd>Show information about the volume.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Produce less output.</dd> 
<dt><b>-t</b>, <b>--notime</b></dt> 
<dd>Do not display timestamps in the output.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the amount of output that <b>ntfsinfo</b> prints.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license.</dd>
</dl> <h2>BUGS</h2>
<p>There are no known problems with <b>ntfsinfo</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfsinfo</b> was written by Matthew J. Fanto, Anton Altaparmakov, Richard Russon, Szabolcs Szakacsits, Yuval Fledel, Yura Pakhuchiy and Cristian Klein. It was ported to ntfs-3g by Erik Larsson and Jean-Pierre Andre.</p> <h2>AVAILABILITY</h2>
<p><b>ntfsinfo</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
