---

title: "nfstest_delegation(1)"
name: "nfstest_delegation"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfstest_delegation/"
description: "nfstest_delegation – Delegation tests"
---

<p>nfstest_delegation – Delegation tests</p> <h2>SYNOPSIS</h2>
<pre><code>nfstest_delegation --server &lt;server&gt; [--client &lt;client&gt;] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Basic delegation tests verify that a correct delegation is granted when opening a file for reading or writing. Also, another OPEN should not be sent for the same file when the client is holding a delegation. Verify that the stateid of all I/O operations should be the delegation stateid. Reads from a different process on the same file should not cause the client to send additional READ packets when the client is holding a read delegation. Furthermore, a LOCK packet should not be sent to the server when the client is holding a delegation.</p>
<p>Recall delegation tests verify the delegation is recalled when a conflicting operation is sent to the server from a different client. Conflicting operations are reading, writing, removing, renaming and changing the permissions on the same file. Note that reading a file from a different client can only recall a write delegation. Removing the delegated file from a different client recalls the delegation and the server may or may not allow any more writes from the client after the delegation has been returned. Renaming either the delegated file (as source) or into the delegated file (as target) recalls the delegation. In the case where the delegated file is the target of rename, the existing target is removed before the rename occurs, therefore the server may or may not allow nay more writes from the client after the delegation has been removed just like in the case when removing the delegated file.</p>
<p>Also, verify that a read delegation is not recalled when a different client is granted a read delegation. After a delegation is recalled, the client may send an OPEN with CLAIM_DELEGATE_CUR before returning the delegation specially when there is a open pending on the client. In addition, the stateid returned by the new open should be the same as the original OPEN stateid. Also, a delegation should not be granted when re-opening the file before returning the delegation. The client may flush all written data before returning the WRITE delegation. The LOCK should be sent as well before returning a delegation which has been recalled. Finally, a delegation should not be granted on the second client who cause the delegation recall on the first client.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>--version</dt> 
<dd>show program's version number and exit</dd> 
<dt>-h, --help</dt> 
<dd>show this help message and exit</dd> 
<dt>-f FILE, --file=FILE</dt> 
<dd>File where options are specified besides the system wide file /etc/nfstest, user wide file $HOME/.nfstest or in the current directory .nfstest file  </dd>
</dl> <h3>NFS specific options:</h3>
<dl> 
<dt>-s SERVER, --server=SERVER</dt> 
<dd>Server name or IP address</dd> 
<dt>-e EXPORT, --export=EXPORT</dt> 
<dd>Exported file system to mount [default: '/']</dd> 
<dt>--nfsversion=NFSVERSION</dt> 
<dd>NFS version, e.g., 3, 4, 4.1, etc. [default: 4.1]</dd> 
<dt>-m MTPOINT, --mtpoint=MTPOINT</dt> 
<dd>Mount point [default: '/mnt/t']</dd> 
<dt>-p PORT, --port=PORT</dt> 
<dd>NFS server port [default: 2049]</dd> 
<dt>--proto=PROTO</dt> 
<dd>NFS protocol name [default: 'tcp']</dd> 
<dt>--sec=SEC</dt> 
<dd>Security flavor [default: 'sys']</dd> 
<dt>--nconnect=NCONNECT</dt> 
<dd>Multiple TCP connections option [default: '1']</dd> 
<dt>-o MTOPTS, --mtopts=MTOPTS</dt> 
<dd>Mount options [default: 'hard,rsize=4096,wsize=4096']</dd> 
<dt>--datadir=DATADIR</dt> 
<dd>Data directory where files are created, directory is created on the mount point [default: '']  </dd>
</dl> <h3>Logging options:</h3>
<dl> 
<dt>-v VERBOSE, --verbose=VERBOSE</dt> 
<dd>Verbose level for debug messages [default: 'opts|info|dbg1|dbg2|dbg3']</dd> 
<dt>--tverbose=TVERBOSE</dt> 
<dd>Verbose level for test messages [default: '1']</dd> 
<dt>--createlog</dt> 
<dd>Create log file</dd> 
<dt>--rexeclog</dt> 
<dd>Create rexec log files</dd> 
<dt>--warnings</dt> 
<dd>Display warnings</dd> 
<dt>--tag=TAG</dt> 
<dd>Informational tag, it is displayed as an INFO message [default: '']</dd> 
<dt>--notty</dt> 
<dd>Do not use terminal colors on output</dd> 
<dt>--isatty</dt> 
<dd>Use terminal colors on output -- useful when running with nohup  </dd>
</dl> <h3>Packet trace options:</h3>
<dl> 
<dt>--createtraces</dt> 
<dd>Create a packet trace for each test</dd> 
<dt>--tbsize=TBSIZE</dt> 
<dd>Capture buffer size for tcpdump [default: 192k]</dd> 
<dt>--trcdelay=TRCDELAY</dt> 
<dd>Seconds to delay before stopping packet trace [default: 2.0]</dd> 
<dt>--keeptraces</dt> 
<dd>Do not remove any trace files [default: remove trace files if no errors]</dd> 
<dt>--rmtraces</dt> 
<dd>Remove trace files [default: remove trace files if no errors]</dd> 
<dt>-i INTERFACE, --interface=INTERFACE</dt> 
<dd>Device interface [default: automatically selected]  </dd>
</dl> <h3>File options:</h3>
<dl> 
<dt>--nfiles=NFILES</dt> 
<dd>Number of files to create [default: 2]</dd> 
<dt>--filesize=FILESIZE</dt> 
<dd>File size to use for test files [default: 64k]</dd> 
<dt>--rsize=RSIZE</dt> 
<dd>Read size to use when reading files [default: 4k]</dd> 
<dt>--wsize=WSIZE</dt> 
<dd>Write size to use when writing files [default: 4k]</dd> 
<dt>--iodelay=IODELAY</dt> 
<dd>Seconds to delay I/O operations [default: 0.1]</dd> 
<dt>--offset-delta=OFFSET_DELTA</dt> 
<dd>Read/Write offset delta [default: 4k]  </dd>
</dl> <h3>Path options:</h3>
<dl> 
<dt>--sudo=SUDO</dt> 
<dd>Full path of binary for sudo [default: '/usr/bin/sudo']</dd> 
<dt>--kill=KILL</dt> 
<dd>Full path of binary for kill [default: '/usr/bin/kill']</dd> 
<dt>--nfsstat=NFSSTAT</dt> 
<dd>Full path of binary for nfsstat [default: '/usr/sbin/nfsstat']</dd> 
<dt>--tcpdump=TCPDUMP</dt> 
<dd>Full path of binary for tcpdump [default: '/usr/sbin/tcpdump']</dd> 
<dt>--iptables=IPTABLES</dt> 
<dd>Full path of binary for iptables [default: '/usr/sbin/iptables']</dd> 
<dt>--messages=MESSAGES</dt> 
<dd>Full path of log messages file [default: '/var/log/messages']</dd> 
<dt>--trcevents=TRCEVENTS</dt> 
<dd>Full path of tracing events directory [default: '/sys/kernel/debug/tracing/events']</dd> 
<dt>--trcpipe=TRCPIPE</dt> 
<dd>Full path of trace pipe file [default: '/sys/kernel/debug/tracing/trace_pipe']</dd> 
<dt>--tmpdir=TMPDIR</dt> 
<dd>Temporary directory [default: '/tmp']  </dd>
</dl> <h3>Debug options:</h3>
<dl> 
<dt>--nocleanup</dt> 
<dd>Do not cleanup created files</dd> 
<dt>--notimestamps</dt> 
<dd>Do not display timestamps in debug messages</dd> 
<dt>--bugmsgs=BUGMSGS</dt> 
<dd>File containing test messages to mark as bugs if they failed</dd> 
<dt>--nomount</dt> 
<dd>Do not mount server and run the tests on local disk space</dd> 
<dt>--basename=BASENAME</dt> 
<dd>Base name for all files and logs [default: automatically generated]</dd> 
<dt>--nfsdebug=NFSDEBUG</dt> 
<dd>Set NFS kernel debug flags and save log messages [default: '']</dd> 
<dt>--rpcdebug=RPCDEBUG</dt> 
<dd>Set RPC kernel debug flags and save log messages [default: '']</dd> 
<dt>--tracepoints=TRACEPOINTS</dt> 
<dd>List of trace points modules to enable [default: '']</dd> 
<dt>--nfsstats</dt> 
<dd>Get NFS stats [default: 'False']</dd> 
<dt>--pktdisp</dt> 
<dd>Display main packets related to the given test</dd> 
<dt>--nfserrors</dt> 
<dd>Fail every NFS error found in the packet trace</dd> 
<dt>--client-ipaddr=CLIENT_IPADDR</dt> 
<dd>IP address of localhost  </dd>
</dl> <h3>Reporting options:</h3>
<dl> 
<dt>--xunit-report</dt> 
<dd>Generate xUnit compatible test report</dd> 
<dt>--xunit-report-file=XUNIT_REPORT_FILE</dt> 
<dd>Path to xout report file  </dd>
</dl> <h3>Test options:</h3>
<dl> 
<dt>--runtest=RUNTEST</dt> 
<dd>Comma separated list of tests to run, if list starts with a '^' then all tests are run except the ones listed [default: 'all']</dd> 
<dt>--client=CLIENT</dt> 
<dd>Remote NFS client and options used for recall delegation tests. Clients are separated by a ',' and each client definition is a list of arguments separated by a ':' given in the following order if positional arguments is used (see examples): clientname:server:export:nfsversion:port:proto:sec:mtpoint [default: 'nfsversion=3:proto=tcp:port=2049']</dd> 
<dt>--client-nfsvers=CLIENT_NFSVERS</dt> 
<dd>Comma separated list of valid NFS versions to use in the --client option. An NFS version from this list, which is different than that given by --nfsversion, is selected and included in the --client option [default: 4.0,4.1]</dd> 
<dt>--lock-offset=LOCK_OFFSET</dt> 
<dd>Starting offset for lock [default: 0]</dd> 
<dt>--lock-poffset=LOCK_POFFSET</dt> 
<dd>Starting offset for lock on pending open [default: 8192]</dd> 
<dt>--lock-len=LOCK_LEN</dt> 
<dd>Number of bytes to lock [default: 4096]</dd> 
<dt>--truncate</dt> 
<dd>Truncate file when writing from the second file for the recall tests</dd> 
<dt>--setup-delay=SETUP_DELAY</dt> 
<dd>Seconds to delay after setup so all opens are released [default: 4.0]</dd>
</dl> <h2>TESTS</h2> <h3>basic</h3>
<pre>Run all basic delegation tests: basic01, basic02, basic03, basic04,
basic05, basic06, basic07, basic08, basic09, basic10, basic11, basic12</pre> <h3>stat</h3>
<pre>Run all basic delegation tests with file stat: basic03, basic04,
basic09, basic10</pre> <h3>lock</h3>
<pre>Run all basic delegation tests with file lock: basic05, basic06,
basic11, basic12</pre> <h3>basic01</h3>
<pre>Basic read delegation test</pre> <h3>basic02</h3>
<pre>Basic write delegation test</pre> <h3>basic03</h3>
<pre>Basic read delegation test with file stat</pre> <h3>basic04</h3>
<pre>Basic write delegation test with file stat</pre> <h3>basic05</h3>
<pre>Basic read delegation test with file lock</pre> <h3>basic06</h3>
<pre>Basic write delegation test with file lock</pre> <h3>basic07</h3>
<pre>Basic write delegation test using RDWR open while reading</pre> <h3>basic08</h3>
<pre>Basic write delegation test using RDWR open while writing</pre> <h3>basic09</h3>
<pre>Basic write delegation test using RDWR open while reading with file stat</pre> <h3>basic10</h3>
<pre>Basic write delegation test using RDWR open while writing with file stat</pre> <h3>basic11</h3>
<pre>Basic write delegation test using RDWR open while reading with file lock</pre> <h3>basic12</h3>
<pre>Basic write delegation test using RDWR open while writing with file lock</pre> <h3>recall</h3>
<pre>Run all recall delegation tests: recall01, recall02, recall03, recall04,
recall05, recall06, recall07, recall08, recall09, recall10, recall11,
recall12, recall13, recall14, recall15, recall16, recall17, recall18,
recall19, recall20, recall21, recall22, recall23, recall24, recall25,
recall26, recall27, recall28, recall29, recall30, recall31, recall32,
recall33, recall34, recall35, recall36, recall37, recall38, recall39,
recall40, recall41, recall42, recall43, recall44, recall45, recall46,
recall47, recall48, recall49, recall50, recall51, recall52, recall53,
recall54</pre> <h3>setattr</h3>
<pre>Run all tests using SETATTR to recall the delegation: recall07,
recall08, recall09, recall10, recall35, recall36, recall37, recall38</pre> <h3>remove</h3>
<pre>Run all tests recalling the delegation by removing the delegated file:
recall11, recall12, recall13, recall14, recall39, recall40, recall41,
recall42</pre> <h3>rename</h3>
<pre>Run all tests recalling the delegation by renaming the delegated file:
recall15, recall16, recall17, recall18, recall19, recall20, recall21,
recall22, recall43, recall44, recall45, recall46, recall47, recall48,
recall49, recall50</pre> <h3>pending</h3>
<pre>Run all recall delegation tests having a pending open: recall23,
recall24, recall25, recall26, recall51, recall52, recall53, recall54</pre> <h3>recall01</h3>
<pre>Recall read delegation by writing from a second client</pre> <h3>recall02</h3>
<pre>Recall write delegation by writing from a second client</pre> <h3>recall03</h3>
<pre>Recall read delegation by writing from a second client with file lock</pre> <h3>recall04</h3>
<pre>Recall write delegation by writing from a second client with file lock</pre> <h3>recall05</h3>
<pre>Recall write delegation by reading from a second client</pre> <h3>recall06</h3>
<pre>Recall write delegation by reading from a second client with file lock</pre> <h3>recall07</h3>
<pre>Recall read delegation by changing the permissions to the file</pre> <h3>recall08</h3>
<pre>Recall write delegation by changing the permissions to the file</pre> <h3>recall09</h3>
<pre>Recall read delegation by changing the permissions to the file with file lock</pre> <h3>recall10</h3>
<pre>Recall write delegation by changing the permissions to the file with file lock</pre> <h3>recall11</h3>
<pre>Recall read delegation by removing the file</pre> <h3>recall12</h3>
<pre>Recall write delegation by removing the file</pre> <h3>recall13</h3>
<pre>Recall read delegation by removing the file with file lock</pre> <h3>recall14</h3>
<pre>Recall write delegation by removing the file with file lock</pre> <h3>recall15</h3>
<pre>Recall read delegation by renaming the file</pre> <h3>recall16</h3>
<pre>Recall write delegation by renaming the file</pre> <h3>recall17</h3>
<pre>Recall read delegation by renaming the file with file lock</pre> <h3>recall18</h3>
<pre>Recall write delegation by renaming the file with file lock</pre> <h3>recall19</h3>
<pre>Recall read delegation by renaming into the file</pre> <h3>recall20</h3>
<pre>Recall write delegation by renaming into the file</pre> <h3>recall21</h3>
<pre>Recall read delegation by renaming into the file with file lock</pre> <h3>recall22</h3>
<pre>Recall write delegation by renaming into the file with file lock</pre> <h3>recall23</h3>
<pre>Recall read delegation by writing from a second client with file lock,
having a pending read open</pre> <h3>recall24</h3>
<pre>Recall read delegation by writing from a second client with file lock,
having a pending write open.
Delegation is returned by the client when the second open is done so
there is no delegation recall</pre> <h3>recall25</h3>
<pre>Recall write delegation by writing from a second client with file lock,
having a pending read open</pre> <h3>recall26</h3>
<pre>Recall write delegation by writing from a second client with file lock,
having a pending write open</pre> <h3>recall27</h3>
<pre>Recall write delegation by reading from a second client using RDWR
open while reading</pre> <h3>recall28</h3>
<pre>Recall write delegation by reading from a second client using RDWR
open while writing</pre> <h3>recall29</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while reading</pre> <h3>recall30</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while writing</pre> <h3>recall31</h3>
<pre>Recall write delegation by reading from a second client using RDWR
open while reading with file lock</pre> <h3>recall32</h3>
<pre>Recall write delegation by reading from a second client using RDWR
open while writing with file lock</pre> <h3>recall33</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while reading with file lock</pre> <h3>recall34</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while writing with file lock</pre> <h3>recall35</h3>
<pre>Recall write delegation by changing the permissions to the file
from a second client using RDWR open while reading</pre> <h3>recall36</h3>
<pre>Recall write delegation by changing the permissions to the file
from a second client using RDWR open while writing</pre> <h3>recall37</h3>
<pre>Recall write delegation by changing the permissions to the file
from a second client using RDWR open while reading with file lock</pre> <h3>recall38</h3>
<pre>Recall write delegation by changing the permissions to the file
from a second client using RDWR open while writing with file lock</pre> <h3>recall39</h3>
<pre>Recall write delegation by removing the file from a second client
using RDWR open while reading</pre> <h3>recall40</h3>
<pre>Recall write delegation by removing the file from a second client
using RDWR open while writing</pre> <h3>recall41</h3>
<pre>Recall write delegation by removing the file from a second client
using RDWR open while reading with file lock</pre> <h3>recall42</h3>
<pre>Recall write delegation by removing the file from a second client
using RDWR open while writing with file lock</pre> <h3>recall43</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while reading</pre> <h3>recall44</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while writing</pre> <h3>recall45</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while reading with file lock</pre> <h3>recall46</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while writing with file lock</pre> <h3>recall47</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while reading</pre> <h3>recall48</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while writing</pre> <h3>recall49</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while reading with file lock</pre> <h3>recall50</h3>
<pre>Recall write delegation by renaming the file from a second client
using RDWR open while writing with file lock</pre> <h3>recall51</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while reading with file lock, having a pending read open</pre> <h3>recall52</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while reading with file lock, having a pending write open</pre> <h3>recall53</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while writing with file lock, having a pending read open</pre> <h3>recall54</h3>
<pre>Recall write delegation by writing from a second client using RDWR
open while writing with file lock, having a pending write open</pre> <h3>read_deleg</h3>
<pre>Run all read delegation tests: basic01, basic03, basic05, recall01,
recall03, recall07, recall09, recall11, recall13, recall15, recall17,
recall19, recall21, recall23, recall24</pre> <h3>write_deleg</h3>
<pre>Run all write delegation tests: basic02, basic04, basic06, basic07,
basic08, basic09, basic10, basic11, basic12, recall02, recall04,
recall05, recall06, recall08, recall10, recall12, recall14, recall16,
recall18, recall20, recall22, recall25, recall26, recall27, recall28,
recall29, recall30, recall31, recall32, recall33, recall34, recall35,
recall36, recall37, recall38, recall39, recall40, recall41, recall42,
recall43, recall44, recall45, recall46, recall47, recall48, recall49,
recall50, recall51, recall52, recall53, recall54</pre> <h3>all</h3>
<pre>Run all tests: basic01, basic02, basic03, basic04, basic05, basic06,
basic07, basic08, basic09, basic10, basic11, basic12, recall01,
recall02, recall03, recall04, recall05, recall06, recall07, recall08,
recall09, recall10, recall11, recall12, recall13, recall14, recall15,
recall16, recall17, recall18, recall19, recall20, recall21, recall22,
recall23, recall24, recall25, recall26, recall27, recall28, recall29,
recall30, recall31, recall32, recall33, recall34, recall35, recall36,
recall37, recall38, recall39, recall40, recall41, recall42, recall43,
recall44, recall45, recall46, recall47, recall48, recall49, recall50,
recall51, recall52, recall53, recall54</pre> <h2>EXAMPLES</h2>
<p>Run the basic delegation tests (no client option): <br/> nfstest_delegation --server 192.168.0.2 --export /exports</p>
<p>Use short options instead: <br/> nfstest_delegation -s 192.168.0.2 -e /exports</p>
<p>Run both the basic and recall tests using positional arguments with nfsversion=3 for the second client: <br/> nfstest_delegation -s 192.168.0.2 -e /exports --client 192.168.0.10:::3</p>
<p>Use named arguments instead: <br/> nfstest_delegation -s 192.168.0.2 -e /exports --client 192.168.0.10:nfsversion=3</p> <h2>NOTES</h2>
<p>The user id in the local host and the host specified by --client must have access to run commands as root using the 'sudo' command without the need for a password.</p>
<p>The user id must be able to 'ssh' to remote host without the need for a password.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nfstest-test_util/">nfstest.test_util</a>(3),</b> <b><a href="/docs/linux/man/1-nfstest_alloc/">nfstest_alloc</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_cache/">nfstest_cache</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_dio/">nfstest_dio</a>(1),</b> <b>nfstest_fcmp(1),</b> <b><a href="/docs/linux/man/1-nfstest_file/">nfstest_file</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_interop/">nfstest_interop</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_io/">nfstest_io</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_lock/">nfstest_lock</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pkt/">nfstest_pkt</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_pnfs/">nfstest_pnfs</a>(1),</b> <b><a href="/docs/linux/man/1-nfstest_posix/">nfstest_posix</a>(1),</b> <b>nfstest_rdma(1),</b> <b><a href="/docs/linux/man/1-nfstest_sparse/">nfstest_sparse</a>(1),</b> <b>nfstest_ssc(1),</b> <b>nfstest_xattr(1),</b> <b><a href="/docs/linux/man/1-nfstest_xid/">nfstest_xid</a>(1),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs3_const/">packet.nfs.nfs3_const</a>(3),</b> <b><a href="/docs/linux/man/3-packet-nfs-nfs4_const/">packet.nfs.nfs4_const</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
