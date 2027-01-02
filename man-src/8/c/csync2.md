---
title: "csync2(8)"
name: "csync2"
section: "8"
letter: "c"
url: "/docs/linux/man/8-csync2/"
description: "csync2 – cluster synchronization tool, 2nd generation"
---

<p>csync2 – cluster synchronization tool, 2nd generation</p> <h2>SYNOPSIS</h2>
<pre><code>csync2 [-v..] [-C config-name] [-D database-dir] [-N hostname] [-p port]...</code></pre><h2>COPYRIGHT</h2>
<p>csync2 is copyright © 2004 - 2017 by LINBIT Information Technologies GmbH</p>
<dl> 
 
<dd>http://www.linbit.com</dd>
</dl>
<p>csync2 is distributed under the GNU General Public License. See the file COPYING for details.</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>csync2</b> command.</p>
<p>A verbose manual can be found in the <b>csync2</b> source:</p><dl> 
 
<dd><b>https://github.com/LINBIT/csync2/blob/master/doc/csync2.adoc</b></dd>
</dl>
<p><b>csync2</b> is a program for cluster wide file synchronization.</p> <h2>OPTIONS</h2> <h3>With file parameters:</h3>
<dl> 
<dt><b>-h</b> [-r] file..</dt> 
<dd>Add (recursive) hints for check to db</dd> 
<dt><b>-c</b> [-r] file..</dt> 
<dd>Check files and maybe add to dirty db</dd> 
<dt><b>-u</b> [-d] [-r] file..</dt> 
<dd>Updates files if listed in dirty db</dd> 
<dt><b>-o</b> [-r] file..</dt> 
<dd>Create list of files in compare-mode</dd> 
<dt><b>-f</b> [-r] file..</dt> 
<dd>Force files to win next conflict resolution</dd> 
<dt><b>-m</b> file..</dt> 
<dd>Mark files in database as dirty</dd>
</dl> <h3>Simple mode:</h3>
<dl> 
<dt><b>-x</b> [-d] [[-r] file..]</dt> 
<dd>Run checks for all given files and update remote hosts.</dd>
</dl> <h3>Without file parameters:</h3>
<dl> 
<dt><b>-c</b></dt> 
<dd>Check all hints in db and eventually mark files as dirty</dd>
</dl>
<p><b>-u</b> [-d] Update (transfer dirty files to peers and mark as clear)</p>
<dl> 
<dt><b>-H</b></dt> 
<dd>List all pending hints from status db</dd> 
<dt><b>-L</b></dt> 
<dd>List all file-entries from status db</dd> 
<dt><b>-M</b></dt> 
<dd>List all dirty files from status db</dd> 
<dt><b>-S</b> myname peername</dt> 
<dd>List file-entries from status db for this synchronization pair.</dd> 
<dt><b>-T</b></dt> 
<dd>Test if everything is in sync with all peers.</dd> 
<dt><b>-T</b> filename</dt> 
<dd>Test if this file is in sync with all peers.</dd> 
<dt><b>-T</b> myname peername</dt> 
<dd>Test if this synchronization pair is in sync.</dd> 
<dt><b>-T</b> myname peer file</dt> 
<dd>Test only this file in this sync pair.</dd> 
<dt><b>-TT</b></dt> 
<dd>As <b>-T</b>, but print the unified diffs.</dd> 
<dt><b>-R</b></dt> 
<dd>Remove files from database which do not match config entries.</dd> 
<dt><b>-i</b></dt> 
<dd>Run in inetd server mode.</dd> 
<dt><b>-ii</b></dt> 
<dd>Run in stand-alone server mode.</dd> 
<dt><b>-iii</b></dt> 
<dd>Run in stand-alone server mode (one connect only).</dd> 
<dt><b>-l</b></dt> 
<dd>Send some messages to syslog instead of stderr to not clobber the protocol in case stdout and stderr point to the same fd. Default for inetd mode.</dd>
</dl> <h3>Exit codes:</h3>
<dl> 
 
<dd>The modes <b>-H</b>, <b>-L</b>, <b>-M</b> and <b>-S</b> return 2 if the requested db is empty. The mode <b>-T</b> returns 2 if both hosts are in sync. Otherwise, only exit codes 0 (no errors) and 1 (some unspecified errors) are expected.</dd>
</dl> <h3>Modifiers:</h3>
<dl> 
<dt><b>-r</b></dt> 
<dd>Recursive operation over subdirectories</dd> 
<dt><b>-d</b></dt> 
<dd>Dry-run on all remote update operations</dd> 
<dt><b>-B</b></dt> 
<dd>Do not block everything into big SQL transactions. This slows down csync2 but allows multiple csync2 processes to access the database at the same time. Use e.g. when slow lines are used or huge files are transferred.</dd> 
<dt><b>-A</b></dt> 
<dd>Open database in asynchronous mode. This will cause data corruption if the operating system crashes or the computer loses power.</dd> 
<dt><b>-N</b> address</dt> 
<dd>When running in stand-alone mode with <b>-ii</b> bind to a</dd>
<dd>specific interface. You can pass either a hostname or ip address. If used, this value must match exactly the host value in each csync2.cfg file.</dd></dl>
<dl> 
<dt><b>-I</b></dt> 
<dd>Init-run. Use with care and read the documentation first! You usually do not need this option unless you are initializing groups with really large file lists.</dd> 
<dt><b>-X</b></dt> 
<dd>Also add removals to dirty db when doing a <b>-TI</b> run.</dd> 
<dt><b>-U</b></dt> 
<dd>Don't mark all other peers as dirty when doing a <b>-TI</b> run.</dd>
</dl>
<p><b>-G</b> Group1,Group2,Group3,...</p>
<dl> 
 
<dd>Only use these groups from config-file.</dd>
</dl>
<p><b>-P</b> peer1,peer1,...</p>
<dl> 
 
<dd>Only update these peers (still mark all as dirty). Only show files for these peers in <b>-o</b> (compare) mode.</dd>
</dl>
<dl> 
<dt><b>-F</b></dt> 
<dd>Add new entries to dirty database with force flag set.</dd> 
<dt><b>-t</b></dt> 
<dd>Print timestamps to debug output (e.g. for profiling).</dd>
</dl>
<p><b>-s</b> filename</p>
<dl> 
 
<dd>Print timestamps also to this file.</dd>
</dl>
<dl> 
<dt><b>-W</b> fd</dt> 
<dd>Write a list of directories in which relevant files can be found to the specified file descriptor (when doing a <b>-c</b> run). The directory names in this output are zero-terminated.</dd>
</dl> <h3>Database switches:</h3>
<p><b>-D</b> database-dir or url</p>
<dl> 
 
<dd>default: <i>/var/lib/csync2</i> <br/> Absolute path: use sqlite database in that directory.</dd> 
 
<dd>URLs: <br/> sqlite:///some/path[/database.db3] <br/> sqlite3:///some/path[/database.db3] <br/> sqlite2:///some/path[/database.db] <br/> mysql://[&lt;user&gt;:&lt;password&gt;@]&lt;hostname&gt;/[database] <br/> pgsql://[&lt;user&gt;:&lt;password&gt;@]&lt;hostname&gt;/[database]</dd> 
 
<dd>If <b>database</b> is not given, it defaults to <b>csync2_&lt;qualified hostname&gt;</b></dd> 
 
<dd>Note that for non-sqlite backends, the database name is &quot;cleaned&quot;, characters outside of [0-9][a-z][A-Z] will be replaced with _.</dd>
</dl> <h3>Creating key file:</h3>
<dl> 
 
<dd><b>csync2 -k filename</b></dd>
</dl> <h3>Environment variables:</h3>
<dl> 
 
<dd>CSYNC2_SYSTEM_DIR</dd> 
 
<dd>Directory containing csync2.cfg and other csync2 system files. Defaults to /etc.</dd>
</dl> <h3>Note:</h3>
<p>Csync2 will refuse to do anything if this file is found: $CSYNC2_SYSTEM_DIR/csync2.lock</p> <h2>SEE ALSO</h2>
<dl> 
<dt>https://github.com/LINBIT/csync2/blob/master/doc/csync2.adoc</dt> 
 
<dt>http://git.linbit.com/csync2.git/?a=blob;f=AUTHORS</dt> 

</dl>
<p>This manual page is a hand-edited help2man processed csync2 help.</p>
