---
title: "ntfscluster(8)"
name: "ntfscluster"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfscluster/"
description: "ntfscluster – identify files in a specified region of an NTFS volume."
---

<p>ntfscluster – identify files in a specified region of an NTFS volume.</p> <h2>SYNOPSIS</h2>
<pre><code>ntfscluster [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfscluster</b> has three modes of operation: <i>info</i>, <i>sector</i> and <i>cluster</i>.</p> <h3>Info</h3>
<p>The default mode, <i>info</i> is currently not implemented. It will display general information about the NTFS volume when it is working.</p> <h3>Sector</h3>
<p>The <i>sector</i> mode will display a list of files that have data in the specified range of sectors.</p> <h3>Cluster</h3>
<p>The <i>cluster</i> mode will display a list of files that have data in the specified range of clusters. When the cluster size is one sector, this will be equivalent to the <i>sector</i> mode of operation.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfscluster</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-c</b>, <b>--cluster</b> RANGE</dt> 
<dd>Any files whose data is in this range of clusters will be displayed.</dd> 
<dt><b>-F</b>, <b>--filename</b> NAME</dt> 
<dd>Show information about this file.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not working with a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-I</b>, <b>--inode</b> NUM</dt> 
<dd>Show information about this inode.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>This option is not yet implemented.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Reduce the amount of output to a minimum. Naturally, it doesn't make sense to combine this option with <b>--verbose</b></dd> 
<dt><b>-s</b>, <b>--sector</b> RANGE</dt> 
<dd>Any files whose data is in this range of sectors will be displayed.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the amount of output that <b>ntfscluster</b> prints.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license for <b>ntfscluster</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Get some information about the volume /dev/hda1.</p> <p><b>ntfscluster /dev/hda1</b></p>
<p>Look for files in the first 500 clusters of /dev/hda1.</p><p><b>ntfscluster -c 0-500 /dev/hda1</b></p>
 <h2>BUGS</h2>
<p>The <i>info</i> mode isn't implemented yet. <b>ntfscluster</b> is quite limited, but it has no known bugs. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfscluster</b> was written by Richard Russon, with contributions from Anton Altaparmakov. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfscluster</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfsinfo/">ntfsinfo</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
