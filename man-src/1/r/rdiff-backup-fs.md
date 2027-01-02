---
title: "rdiff-backup-fs(1)"
name: "rdiff-backup-fs"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rdiff-backup-fs/"
description: "rdiff-backup-fs – Filesystem for accessing rdiff-backup archives."
---

<p>rdiff-backup-fs – Filesystem for accessing rdiff-backup archives.</p>
 <h2>SYNOPSIS</h2>
<pre><code>rdiff-backup-fs &lt;mount_point&gt; &lt;repository&gt; [repositories ...] [-option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>rdiff-backup-fs</b> is a filesystem in userspace that reads rdiff-backup archives and provides convenient access.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug &lt;0-4&gt;</b></dt> 
<dd>Run rdiff-backup-fs in foreground with given verbosity of debug messages.  </dd> 
<dt><b>-o opt[,opt..]</b></dt> 
<dd>Pass mount options including allow_other for allowing other users to access the file system.  </dd> 
<dt><b>-f, --full</b></dt> 
<dd>Store information about all revisions in memory. CAUTION: this may take a lot of memory if your archive contains many revisions.  </dd> 
<dt><b>-l, --last</b></dt> 
<dd>Displays files from the most recent increment as directories, each holding every version of the file. CAUTION: this stores information about all revisions in memory and therefore may take a lot of memory if archive contains many revisions.  </dd> 
<dt><b>-c &lt;n&gt;, --caching &lt;n&gt;</b></dt> 
<dd>How many files retrieved from the rdiff-backup archive may be cached by filesystem. By default rdiff-backup-fs will cache up to 10 files. If this switch is set to 0, no caching will be done.  </dd> 
<dt><b>-r &lt;n&gt;, --revisions &lt;n&gt;</b></dt> 
<dd>How many revisions should be stored in memory for on demand revision retrieval. By default rdiff-backup-fs will store up to 10 revisions in memory.  </dd> 
<dt><b>-d, --directory &lt;path&gt;</b></dt> 
<dd>Set directory for directory with temporary files. By default rdiff-backup-fs uses /tmp.  </dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version of rdiff-backup-fs and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rdiff-backup/">rdiff-backup</a>(1)</b></p>
 <h2>COPYRIGHT</h2>
<p>rdiff-backup-fs is Copyright (c) 2007-2011 Filip Gruszczyński.</p>
<p>rdiff-backup-fs is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
 <h2>AUTHORS</h2>
<p>Filip Gruszczyński &lt;gruszczy@gmail.com&gt;</p>
