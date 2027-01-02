---
title: "sfshdd.cfg(5)"
name: "sfshdd-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfshdd-cfg/"
description: "sfshdd.cfg – list of SaunaFS storage directories for sfschunkserver"
---

<p>sfshdd.cfg – list of SaunaFS storage directories for sfschunkserver</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfshdd.cfg</b> contains list of directories (mountpoints) used for SaunaFS storage (one per line). Directory prefixed by <b>/</b>* character causes given directory to be freed by replicating all data already stored there to another locations. Lines starting with <b>#</b> character are ignored.</p>
<p>The chunks are divided into metadata (.met) and data (.dat) parts. The metadata parts contain information about the chunks, while data parts are only aligned data. It is possible to store the metadata parts in a different directory, or even in a separate drive, by splitting both paths using ' | ':</p>
 <pre>/path/to/metadata | /path/to/data</pre> <p>This way, the metadata parts can be stored, for instance, in NVMe and the data parts in HDD.</p> <h3>HOST-MANAGED SMR SPECIFICS</h3>
<p>With the proprietary chunkserver plugin for Host-Managed SMR drives, use the zonefs: prefix with the following syntax:</p>
 <pre>[*]zonefs:/path/to/metadata | /path/to/data</pre> <p>For example:</p>
 <pre>zonefs:/mnt/nvme1 | /mnt/host-managed-smr1</pre> <p>Note that the /path/to/metadata should always be on a non-SMR drive. The optional * has the same meaning as described above and marks the drive for removal.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfschunkserver(8), sfschunkserver.cfg(5)</p>
