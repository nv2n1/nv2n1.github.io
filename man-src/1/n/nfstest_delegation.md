---

title: "nfstest_delegation(1)"
name: "nfstest_delegation"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_delegation/"
description: "nfstest_delegation – Delegation tests"
---

<p> nfstest_delegation &#8211; Delegation tests</p>
<h2>SYNOPSIS</h2>
<p> nfstest_delegation --server &lt;server&gt; [--client &lt;client&gt;] [options]</p>
<h2>DESCRIPTION</h2>
<p> Basic delegation tests verify that a correct delegation is granted when opening a file for reading or writing. Also, another OPEN should not be sent for the same file when the client is holding a delegation. Verify that the stateid of all I/O operations should be the delegation stateid. Reads from a different process on the same file should not cause the client to send additional READ packets when the client is holding a read delegation. Furthermore, a LOCK packet should not be sent to the server when the client is holding a delegation. </p>
<p> Recall delegation tests verify the delegation is recalled when a conflicting operation is sent to the server from a different client. Conflicting operations are reading, writing and changing the permissions on the same file. Note, that reading a file from a different client can only recall a read delegation. Also, verify that a delegation is not recalled when a different client is granted a read delegation. After a delegation is recalled, the client should send an OPEN with CLAIM_DELEGATE_CUR before returning the delegation and the stateid should be the same as the original OPEN stateid. Also, a delegation should not be granted when re-opening the file right before returning the delegation. Verify client flushes all written data before returning the WRITE delegation. The LOCK should be sent as well right before returning a delegation which has been recalled. A delegation should not be granted on the second client who cause the delegation recall on the first client. </p>
<h2>OPTIONS</h2>
<dl>
<dt>--version</dt>
<dd> show program&#8217;s version number and exit</dd>
<dt>-h, --help</dt>
<dd> show this help message and exit</dd>
<dt>-f FILE, --file=FILE</dt>
<dd> File where options are specified besides the system wide file /etc/nfstest, user wide file $HOME/.nfstest or in the current directory .nfstest file </dd>
</dl>
<h3>NFS specific options:</h3>
<dl>
<dt>-s SERVER, --server=SERVER</dt>
<dd> Server name or IP address</dd>
<dt>-e EXPORT, --export=EXPORT</dt>
<dd> Exported file system to mount [default: &#8216;/&#8217;]</dd>
<dt>--nfsversion=NFSVERSION</dt>
<dd> NFS version, e.g., 3, 4, 4.1, etc. [default: 4.1]</dd>
<dt>-m MTPOINT, --mtpoint=MTPOINT</dt>
<dd> Mount point [default: &#8216;/mnt/t&#8217;]</dd>
<dt>-p PORT, --port=PORT</dt>
<dd> NFS server port [default: 2049]</dd>
<dt>--proto=PROTO</dt>
<dd> NFS protocol name [default: &#8216;tcp&#8217;]</dd>
<dt>--sec=SEC</dt>
<dd> Security flavor [default: &#8216;sys&#8217;]</dd>
<dt>-o MTOPTS, --mtopts=MTOPTS</dt>
<dd> Mount options [default: &#8216;hard,rsize=4096,wsize=4096&#8217;]</dd>
<dt>--datadir=DATADIR</dt>
<dd> Data directory where files are created, directory is created on the mount point [default: &#8221;] </dd>
</dl>
<h3>Logging options:</h3>
<dl>
<dt>-v VERBOSE, --verbose=VERBOSE</dt>
<dd> Verbose level for debug messages [default: &#8216;none&#8217;]</dd>
<dt>--tverbose=TVERBOSE</dt>
<dd> Verbose level for test messages [default: &#8216;1&#8217;]</dd>
<dt>--createlog</dt>
<dd> Create log file</dd>
<dt>--warnings</dt>
<dd> Display warnings</dd>
<dt>--tag=TAG</dt>
<dd> Informational tag, it is displayed as an INFO message [default: &#8221;] </dd>
</dl>
<h3>Packet trace options:</h3>
<dl>
<dt>--createtraces</dt>
<dd> Create a packet trace for each test</dd>
<dt>--tbsize=TBSIZE</dt>
<dd> Capture buffer size for tcpdump [default: &#8216;50000&#8217;]</dd>
<dt>--trcdelay=TRCDELAY</dt>
<dd> Seconds to delay before stopping packet trace [default: 0.0]</dd>
<dt>--keeptraces</dt>
<dd> Do not remove any trace files [default: remove trace files if no errors]</dd>
<dt>--rmtraces</dt>
<dd> Remove trace files [default: remove trace files if no errors]</dd>
<dt>-i INTERFACE, --interface=INTERFACE</dt>
<dd> Device interface [default: automatically selected] </dd>
</dl>
<h3>File options:</h3>
<dl>
<dt>--nfiles=NFILES</dt>
<dd> Number of files to create [default: 2]</dd>
<dt>--filesize=FILESIZE</dt>
<dd> File size to use for test files [default: 65536]</dd>
<dt>--rsize=RSIZE</dt>
<dd> Read size to use when reading files [default: 4096]</dd>
<dt>--wsize=WSIZE</dt>
<dd> Write size to use when writing files [default: 4096]</dd>
<dt>--iodelay=IODELAY</dt>
<dd> Seconds to delay I/O operations [default: 0.1]</dd>
<dt>--offset-delta=OFFSET_DELTA</dt>
<dd> Read/Write offset delta [default: 4096] </dd>
</dl>
<h3>Path options:</h3>
<dl>
<dt>--sudo=SUDO</dt>
<dd> Full path of binary for sudo [default: &#8216;/usr/bin/sudo&#8217;]</dd>
<dt>--tcpdump=TCPDUMP</dt>
<dd> Full path of binary for tcpdump [default: &#8216;/usr/sbin/tcpdump&#8217;]</dd>
<dt>--iptables=IPTABLES</dt>
<dd> Full path of binary for iptables [default: &#8216;/sbin/iptables&#8217;]</dd>
<dt>--messages=MESSAGES</dt>
<dd> Full path of log messages file [default: &#8216;/var/log/messages&#8217;]</dd>
<dt>--tmpdir=TMPDIR</dt>
<dd> Temporary directory [default: &#8216;/tmp&#8217;] </dd>
</dl>
<h3>Debug options:</h3>
<dl>
<dt>--nocleanup</dt>
<dd> Do not cleanup created files</dd>
<dt>--bugmsgs=BUGMSGS</dt>
<dd> File containing test messages to mark as bugs if they failed</dd>
<dt>--ignore</dt>
<dd> Ignore all bugs given by bugmsgs</dd>
<dt>--nomount</dt>
<dd> Do not mount server and run the tests on local disk space</dd>
<dt>--basename=BASENAME</dt>
<dd> Base name for all files and logs [default: automatically generated]</dd>
<dt>--nfsdebug=NFSDEBUG</dt>
<dd> Set NFS kernel debug flags and save log messages [default: &#8221;]</dd>
<dt>--rpcdebug=RPCDEBUG</dt>
<dd> Set RPC kernel debug flags and save log messages [default: &#8221;] </dd>
</dl>
<h3>Test options:</h3>
<dl>
<dt>--runtest=RUNTEST</dt>
<dd> Comma separated list of tests to run, if list starts with a &#8216;^&#8217; then all tests are run except the ones listed [default: &#8216;all&#8217;]</dd>
<dt>--client=CLIENT</dt>
<dd> Remote NFS client used for recall tests</dd>
<dt>--lock-offset=LOCK_OFFSET</dt>
<dd> Starting offset for lock [default: 0]</dd>
<dt>--lock-len=LOCK_LEN</dt>
<dd> Number of bytes to lock [default: 0]</dd>
<dt>--truncate</dt>
<dd> Truncate file when writing from the second file for the recall tests</dd></dl>
<h2>TESTS</h2>
<h3>basic</h3>
<pre>
Run all basic delegation tests: read, write, read_stat, write_stat,
read_lock, write_lock
</pre>
<h3>read</h3>
<pre>
Basic read delegation test
</pre>
<h3>write</h3>
<pre>
Basic write delegation test
</pre>
<h3>read_stat</h3>
<pre>
Basic read delegation test with file stat
</pre>
<h3>write_stat</h3>
<pre>
Basic write delegation test with file stat
</pre>
<h3>read_lock</h3>
<pre>
Basic read delegation test with file lock
</pre>
<h3>write_lock</h3>
<pre>
Basic write delegation test with file lock
</pre>
<h3>recall</h3>
<pre>
Run all recall delegation tests: read_recall_write, write_recall_write,
read_recall_write_lock, write_recall_write_lock, write_recall_read,
write_recall_read_lock, read_recall_setattr, write_recall_setattr,
read_recall_setattr_lock, write_recall_setattr_lock
</pre>
<h3>read_recall_write</h3>
<pre>
Recall read delegation by writing from a second client
</pre>
<h3>write_recall_write</h3>
<pre>
Recall write delegation by writing from a second client
</pre>
<h3>read_recall_write_lock</h3>
<pre>
Recall read delegation by writing from a second client with file lock
</pre>
<h3>write_recall_write_lock</h3>
<pre>
Recall write delegation by writing from a second client with file lock
</pre>
<h3>write_recall_read</h3>
<pre>
Recall write delegation by reading from a second client
</pre>
<h3>write_recall_read_lock</h3>
<pre>
Recall write delegation by reading from a second client with file lock
</pre>
<h3>read_recall_setattr</h3>
<pre>
Recall read delegation by changing the permissions to the file
</pre>
<h3>write_recall_setattr</h3>
<pre>
Recall write delegation by changing the permissions to the file
</pre>
<h3>read_recall_setattr_lock</h3>
<pre>
Recall read delegation by changing the permissions to the file with file lock
</pre>
<h3>write_recall_setattr_lock</h3>
<pre>
Recall write delegation by changing the permissions to the file with file lock
</pre>
<h2>EXAMPLES</h2>
<p> The only required option is --server but only the basic delegation tests will be run. Use the --client option to run the recall tests as well<br/>
 $ nfstest_delegation --server 192.168.0.11 --client 192.168.0.20</p>
<h2>NOTES</h2>
<p> The user id in the local host and the host specified by --client must have access to run commands as root using the &#8216;sudo&#8217; command without the need for a password. </p>
<p> The user id must be able to &#8216;ssh&#8217; to remote host without the need for a password.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</code> <code><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</code> <code><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</code> <code><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3)</code> </p>
<h2>BUGS</h2>
<p> No known bugs.</p>
<h2>AUTHOR</h2>
<p> Jorge Mora (mora [at] netapp.com) </p>
