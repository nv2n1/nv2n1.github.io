---
title: "ntfsfix(8)"
name: "ntfsfix"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfsfix/"
description: "ntfsfix – fix common errors and force Windows to check NTFS"
---

<p>ntfsfix – fix common errors and force Windows to check NTFS</p> <h2>SYNOPSIS</h2>
<pre><code>ntfsfix [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfsfix</b> is a utility that fixes some common NTFS problems. <b>ntfsfix</b> is <b>NOT</b> a Linux version of chkdsk. It only repairs some fundamental NTFS inconsistencies, resets the NTFS journal file and schedules an NTFS consistency check for the first boot into Windows.</p>
<p>You may run <b>ntfsfix</b> on an NTFS volume if you think it was damaged by Windows or some other way and it cannot be mounted.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfsfix</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-b</b>, <b>--clear-bad-sectors</b></dt> 
<dd>Clear the list of bad sectors. This is useful after cloning an old disk with bad sectors to a new disk.</dd> 
<dt><b>-d</b>, <b>--clear-dirty</b></dt> 
<dd>Clear the volume dirty flag if the volume can be fixed and mounted. If the option is not present or the volume cannot be fixed, the dirty volume flag is set to request a volume checking at next mount.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Do not write anything, just show what would have been done.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license</dd>
</dl> <h2>BUGS</h2>
<p>There are no known problems with <b>ntfsfix</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfsfix</b> was written by Anton Altaparmakov, with contributions from Szabolcs Szakacsits. It was ported to ntfs-3g by Erik Larsson and Jean-Pierre Andre.</p> <h2>AVAILABILITY</h2>
<p><b>ntfsfix</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkntfs/">mkntfs</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
