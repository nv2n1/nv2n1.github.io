---
title: "saunafs-admin(8)"
name: "saunafs-admin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-saunafs-admin/"
description: "saunafs-admin, saunafs-probe – SaunaFS monitoring and administration tool"
---

<p>saunafs-admin, saunafs-probe – SaunaFS monitoring and administration tool</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs-admin COMMAND [OPTIONS...] [ARGUMENTS...]</code></pre><h2>NOTES</h2>
<p><b>saunafs-probe</b> is deprecated, saunafs-admin should be used instead.</p> <h2>AVAILABLE COMMANDS</h2>
<p><b>chunks-health</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Returns chunks health reports in the installation. By default (if no report is specified) all reports will be shown. In replication and deletion states, the column means the number of chunks with number of copies specified in the label to replicate/delete.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--availability
<br/>
Print report about availability of chunks.
<br/>
--replication
<br/>
Print report about about number of chunks that need replication.
<br/>
--deletion
<br/>
Print report about about number of chunks that need deletion.
</p>
<p><b>info</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints statistics concerning the SaunaFS installation.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
</p>
<p><b>iolimits-status</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints current configuration of global I/O limiting</p>
<p><b>list-chunkservers</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints information about all connected chunkservers.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
</p>
<p><b>list-defective-files</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Lists files which currently have defective chunks.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--unavailable
<br/>
Print unavailable files
<br/>
--undergoal
<br/>
Print files with undergoal chunks
<br/>
--structure-error
<br/>
Print files/directories with structure error
<br/>
--limit=
<br/>
Limit maximum number of printed files
</p>
<p><b>list-disks</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints information about all connected chunkservers.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--verbose
<br/>
Be a little more verbose and show operations statistics.
</p>
<p><b>list-goals</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>List goal definitions.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--pretty
<br/>
Print nice table
</p>
<p><b>list-mounts</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints information about all connected mounts.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--verbose
<br/>
Be a little more verbose and show goal and trash time limits.
</p>
<p><b>list-metadataservers</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints status of active metadata servers.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
</p>
<p><b>metadataserver-status</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints status of a master or shadow master server
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
</p>
<p><b>list-tasks</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Lists tasks which are currently executed by master</p>
<p><b>manage-locks</b> <i>&lt;master ip&gt; &lt;master port&gt; [list/unlock] [flock/posix/all]</i></p>
<p>Manage locks.
<br/>
--porcelain
<br/>
Make the output parsing-friendly.
<br/>
--active
<br/>
Print only active locks
<br/>
--pending
<br/>
Print only pending locks
<br/>
--inode=
<br/>
Specify an inode for operation
<br/>
--owner=
<br/>
Specify an owner for operation
<br/>
--sessionid=
<br/>
Specify a sessionid for operation
<br/>
--start=
<br/>
Specify a range start for operation
<br/>
--end=
<br/>
Specify a range end for operation
</p>
<p><b>ready-chunkservers-count</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Prints number of chunkservers ready to be written to.</p>
<p><b>promote-shadow</b> <i>&lt;shadow ip&gt; &lt;shadow port&gt;</i></p>
<p>Promotes metadata server. Works only if personality <i>ha-cluster-managed</i> is used. + Authentication with the admin password is required.
</p>
<p><b>stop-master-without-saving-metadata</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Stop the master server without saving metadata in the metadata.sfs file. Used to quickly migrate a metadata server (works for all personalities).
<br/>
Authentication with the admin password is required.
</p>
<p><b>reload-config</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Requests reloading configuration from the config file. This is synchronous (waits for reload to finish).
<br/>
Authentication with the admin password is required.
</p>
<p><b>save-metadata</b> <i>&lt;metadataserver ip&gt; &lt;metadataserver port&gt;</i></p>
<p>Requests saving the current state of metadata into the metadata.sfs file. With --async fail if the process cannot be started, e.g. because the process is already in progress. Without --async, fails if either the process cannot be started or if it finishes with an error (i.e., no metadata file is created).
<br/>
Authentication with the admin password is required.
<br/>
--async
<br/>
Don’t wait for the task to finish.
</p>
<p><b>stop-task</b> <i>&lt;master ip&gt; &lt;master port&gt; &lt;task id&gt;</i></p>
<p>Stop execution of task with the given id</p>
<p><b>list-session</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Lists all currently open sessions.</p>
<p><b>delete-session</b> <i>&lt;master ip&gt; &lt;master port&gt; &lt;session_id&gt;</i></p>
<p>Deletes the specified session.</p>
<p><b>dump-config</b> <i>&lt;master ip&gt; &lt;master port&gt;</i></p>
<p>Dumps the configuration files of the master server
<br/>
Authentication with the admin password is required
</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p>
