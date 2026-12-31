---

title: "condor_chirp(1)"
name: "condor_chirp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_chirp/"
description: "Access files or job ClassAd from an executing job"
---

<p>condor_chirp – HTCondor Manual</p>
<p>Access files or job ClassAd from an executing job</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_chirp &lt;Chirp-Command&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_chirp</i> is not intended for use as a command-line tool. It is most often invoked by an HTCondor job, while the job is executing. It accesses files or job ClassAd attributes on the access point. Files can be read, written or removed. Job attributes can be read, and most attributes can be updated.</p>
<p>When invoked by an HTCondor job, the command-line arguments describe the operation to be performed. Each of these arguments is described below within the section on Chirp Commands. Descriptions using the terms local and remote are given from the point of view of the executing job.</p>
<p>If the input file name for <b>put</b> or <b>write</b> is a dash, <i>condor_chirp</i> uses standard input as the source. If the output file name for <b>fetch</b> is a dash, <i>condor_chirp</i> writes to standard output instead of a local file.</p>
<p>Jobs that use <i>condor_chirp</i> must have the attribute <b>WantIOProxy</b> set to <b>True</b> in the job ClassAd. To do this, place</p> 
<pre>want_io_proxy = true
</pre>
<p>in the submit description file of the job.</p>
<p><i>condor_chirp</i> only works for jobs run in the vanilla, parallel and java universes.</p> <h2>CHIRP COMMANDS</h2> <dl> 
<dt><b>fetch</b> <i>RemoteFileName LocalFileName</i></dt> 
<dd>Copy the <i>RemoteFileName</i> from the access point to the execute machine, naming it <i>LocalFileName</i>.</dd> 
<dt><b>put</b> [<b>-mode</b> <i>mode</i>] [<b>-perm</b> <i>UnixPerm</i>] <i>LocalFileName</i> <i>RemoteFileName</i></dt> 
<dd>Copy the <i>LocalFileName</i> from the execute machine to the submit machine, naming it <i>RemoteFileName</i>. The optional <b>-perm</b> <i>UnixPerm</i> argument describes the file access permissions in a Unix format; 660 is an example Unix format. <p>The optional <b>-mode</b> <i>mode</i> argument is one or more of the following characters describing the <i>RemoteFileName</i> file: <b>w</b>, open for writing; <b>a</b>, force all writes to append; <b>t</b>, truncate before use; <b>c</b>, create the file, if it does not exist; <b>x</b>, fail if <b>c</b> is given and the file already exists.</p> </dd> 
<dt><b>remove</b> <i>RemoteFileName</i></dt> 
<dd>Remove the <i>RemoteFileName</i> file from the access point.</dd> 
<dt><b>get_job_attr</b> <i>JobAttributeName</i></dt> 
<dd>Prints the named job ClassAd attribute to standard output.</dd> 
<dt><b>set_job_attr</b> <i>JobAttributeName AttributeValue</i></dt> 
<dd>Sets the named job ClassAd attribute with the given attribute value.</dd> 
<dt><b>get_job_attr_delayed</b> <i>JobAttributeName</i></dt> 
<dd>Prints the named job ClassAd attribute to standard output, potentially reading the cached value from a recent set_job_attr_delayed.</dd> 
<dt><b>set_job_attr_delayed</b> <i>JobAttributeName AttributeValue</i></dt> 
<dd>Sets the named job ClassAd attribute with the given attribute value, but does not immediately synchronize the value with the submit side. It can take 15 minutes before the synchronization occurs. This has much less overhead than the non delayed version. With this option, jobs do not need ClassAd attribute <b>WantIOProxy</b> set. With this option, job attribute names are restricted to begin with the case sensitive substring <b>Chirp</b>.</dd> 
<dt><b>ulog</b> <i>Message</i></dt> 
<dd>Appends <i>Message</i> to the job event log.</dd> 
<dt><b>read</b> [<b>-offset</b> <i>offset</i>] [<b>-stride</b> <i>length skip</i>] <i>RemoteFileName</i> <i>Length</i></dt> 
<dd>Read <i>Length</i> bytes from <i>RemoteFileName</i>. Optionally, implement a stride by starting the read at <i>offset</i> and reading <i>length</i> bytes with a stride of <i>skip</i> bytes.</dd> 
<dt><b>write</b> [<b>-offset</b> <i>offset</i>] [<b>-stride</b> <i>length skip</i>] <i>RemoteFileName</i> <i>LocalFileName</i> [<i>numbytes</i></dt> 
<dd>] Write the contents of <i>LocalFileName</i> to <i>RemoteFileName</i>. Optionally, start writing to the remote file at <i>offset</i> and write <i>length</i> bytes with a stride of <i>skip</i> bytes. If the optional <i>numbytes</i> follows <i>LocalFileName</i>, then the write will halt after <i>numbytes</i> input bytes have been written. Otherwise, the entire contents of <i>LocalFileName</i> will be written.</dd> 
<dt><b>rmdir</b> [<b>-r</b> ] <i>RemotePath</i></dt> 
<dd>Delete the directory specified by <i>RemotePath</i>. If the optional <b>-r</b> is specified, recursively delete the entire directory.</dd> 
<dt><b>getdir</b> [<b>-l</b> ] <i>RemotePath</i></dt> 
<dd>List the contents of the directory specified by <i>RemotePath</i>. If <i>-l</i> is specified, list all metadata as well.</dd> 
<dt><b>whoami</b></dt> 
<dd>Get the user's current identity.</dd> 
<dt><b>whoareyou</b> <i>RemoteHost</i></dt> 
<dd>Get the identity of <i>RemoteHost</i>.</dd> 
<dt><b>link</b> [<b>-s</b> ] <i>OldRemotePath</i> <i>NewRemotePath</i></dt> 
<dd>Create a hard link from <i>OldRemotePath</i> to <i>NewRemotePath</i>. If the optional <i>-s</i> is specified, create a symbolic link instead.</dd> 
<dt><b>readlink</b> <i>RemoteFileName</i></dt> 
<dd>Read the contents of the file defined by the symbolic link <i>RemoteFileName</i>.</dd> 
<dt><b>stat</b> <i>RemotePath</i></dt> 
<dd>Get metadata for <i>RemotePath</i>. Examines the target, if it is a symbolic link.</dd> 
<dt><b>lstat</b> <i>RemotePath</i></dt> 
<dd>Get metadata for <i>RemotePath</i>. Examines the file, if it is a symbolic link.</dd> 
<dt><b>statfs</b> <i>RemotePath</i></dt> 
<dd>Get file system metadata for <i>RemotePath</i>.</dd> 
<dt><b>access</b> <i>RemotePath Mode</i></dt> 
<dd>Check access permissions for <i>RemotePath</i>. <i>Mode</i> is one or more of the characters <b>r</b>, <b>w</b>, <b>x</b>, or <b>f</b>, representing read, write, execute, and existence, respectively.</dd> 
<dt><b>chmod</b> <i>RemotePath UnixPerm</i></dt> 
<dd>Change the permissions of <i>RemotePath</i> to <i>UnixPerm</i>. <i>UnixPerm</i> describes the file access permissions in a Unix format; 660 is an example Unix format.</dd> 
<dt><b>chown</b> <i>RemotePath UID GID</i></dt> 
<dd>Change the ownership of <i>RemotePath</i> to <i>UID</i> and <i>GID</i>. Changes the target of <i>RemotePath</i>, if it is a symbolic link.</dd> 
<dt><b>lchown</b> <i>RemotePath UID GID</i></dt> 
<dd>Change the ownership of <i>RemotePath</i> to <i>UID</i> and <i>GID</i>. Changes the link, if <i>RemotePath</i> is a symbolic link.</dd> 
<dt><b>truncate</b> <i>RemoteFileName Length</i></dt> 
<dd>Truncates <i>RemoteFileName</i> to <i>Length</i> bytes.</dd> 
<dt><b>utime</b> <i>RemotePath AccessTime ModifyTime</i></dt> 
<dd>Change the access to <i>AccessTime</i> and modification time to <i>ModifyTime</i> of <i>RemotePath</i>.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>To copy a file from the access point to the execute machine while the user job is running, run</p> 
<pre>$ condor_chirp fetch remotefile localfile
</pre>
<p>To print to standard output the value of the <b>Requirements</b> expression from within a running job, run</p> 
<pre>$ condor_chirp get_job_attr Requirements
</pre>
<p>Note that the remote (submit-side) directory path is relative to the submit directory, and the local (execute-side) directory is relative to the current directory of the running program.</p>
<p>To append the word &quot;foo&quot; to a file called <b>RemoteFile</b> on the submit machine, run</p> 
<pre>$ echo foo | condor_chirp put -mode wa - RemoteFile
</pre>
<p>To append the message &quot;Hello World&quot; to the job event log, run</p> 
<pre>$ condor_chirp ulog &quot;Hello World&quot;
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_chirp</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
