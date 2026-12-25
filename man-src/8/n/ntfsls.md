---
title: "ntfsls(8)"
name: "ntfsls"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfsls/"
description: "ntfsls – list directory contents on an NTFS filesystem"
---

<p>ntfsls – list directory contents on an NTFS filesystem</p> <h2>SYNOPSIS</h2>
<p>ntfsls [options] device</p><p>ntfsls [ -a | --all ] [ -F | --classify ] [ -f | --force ] [ -h | --help ] [ -i | --inode ] [ -l | --long ] [ -p | --path PATH ] [ -q | --quiet ] [ -s | --system ] [ -V | --version ] [ -v | --verbose ] [ -x | --dos ] device</p><h2>DESCRIPTION</h2>
<p><b>ntfsls</b> is used to list information about the files specified by the <i>PATH</i> option (the root directory by default). <i>DEVICE</i> is the special file corresponding to the device (e.g <i>/dev/hdXX</i>) or an NTFS image file.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfsls</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Display all files. If this option is not specified file names in the POSIX namespace will not be displayed.</dd> 
<dt><b>-F</b>, <b>--classify</b></dt> 
<dd>Append indicator (one of */=@|) to entries.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force execution. For example necessary to run on an NTFS partition stored in a normal file.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the usage information of <b>ntfsls</b> and exit.</dd> 
<dt><b>-i</b>, <b>--inode</b></dt> 
<dd>Print inode number of each file. This is the MFT reference number in NTFS terminology.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>Use a long listing format.</dd> 
<dt><b>-p</b>, <b>--path</b> PATH</dt> 
<dd>The directory whose contents to list or the file (including the path) about which to display information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>Show the contents of all directories beneath the specified directory.</dd> 
<dt><b>-s</b>, <b>--system</b></dt> 
<dd>Unless this options is specified, all files beginning with a dollar sign character will not be listed as these files are usually system files.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number of <b>ntfsls</b> and exit.</dd> 
<dt><b>-x</b>, <b>--dos</b></dt> 
<dd>Display short file names, i.e. files in the DOS namespace, instead of long file names, i.e. files in the WIN32 namespace.</dd>
</dl> <h2>BUGS</h2>
<p>There are no known problems with <b>ntfsls</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p>This version of <b>ntfsls</b> was written by Lode Leroy, Anton Altaparmakov, Richard Russon, Carmelo Kintana and Giang Nguyen. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfsls</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
