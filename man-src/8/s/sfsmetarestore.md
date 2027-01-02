---
title: "sfsmetarestore(8)"
name: "sfsmetarestore"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfsmetarestore/"
description: "sfsmetarestore – replay SaunaFS metadata change logs or dump SaunaFS metadata image"
---

<p>sfsmetarestore – replay SaunaFS metadata change logs or dump SaunaFS metadata image</p> <h2>SYNOPSIS</h2>
<pre><code>sfsmetarestore [-z] -m OLDMETADATAFILE -o NEWMETADATAFILE [CHANGELOGFILE...]
sfsmetarestore -m METADATAFILE
sfsmetarestore [-z] -a [-d DIRECTORY]
sfsmetarestore -g -d DIRECTORY
sfsmetarestore -v
sfsmetarestore -?</code></pre><h2>DESCRIPTION</h2>
<p>When <b>sfsmetarestore</b> is called with both <b>-m</b> and <b>-o</b> options, it replays given <i>CHANGELOGFILEs</i> on <i>OLDMETADATAFILE</i> and writes result to <i>NEWMETADATAFILE</i>. Multiple change log files can be given.</p>
<p><b>sfsmetarestore</b> with just <b>-m</b> <i>METADATAFILE</i> option dumps SaunaFS metadata image file in human readable form.</p>
<p><b>sfsmetarestore</b> called with -a option automatically performs all operations needed to merge change log files. Master data directory can be specified using -d <i>DIRECTORY</i> option.</p>
<p><b>sfsmetarestore</b> -g with path to metadata files, prints latest metadata version that can be restored from disk. Prints 0 if metadata files are corrupted.</p>
<p><b>-v</b></p>
<p>print version information and exit</p>
<p><b>-a</b></p>
<p>autorestore mode (see above)</p>
<p><b>-d</b> <i>DATAPATH</i></p>
<p>master data directory (for autorestore mode)</p>
<p><b>-g</b> <i>DIRECTORY</i></p>
<p>Print latest metadata version that can be restored from disk at the directory. Prints 0 if metadata files are corrupted.</p>
<p><b>-m</b> <i>METADATAFILE</i></p>
<p>specify input metadata image file</p>
<p><b>-o</b> <i>NEWMETADATAFILE</i></p>
<p>specify output metadata image file</p>
<p><b>-z</b></p>
<p>ignore metadata checksum inconsistency while applying changelogs</p> <h2>FILES</h2>
<p><b>metadata.sfs</b></p>
<p>Sauna File System metadata image as read by <b>sfsmaster</b> process</p>
<p><b>metadata.sfs.back</b></p>
<p>Sauna File System metadata image as left by killed or crashed <b>sfsmaster</b> process</p>
<p><b>changelog.</b>*<b>.sfs</b></p>
<p>Sauna File System metadata change logs</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsrestoremaster(8), sfsmaster(8), sfs(7)</p>
