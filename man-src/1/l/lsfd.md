---
title: "lsfd(1)"
name: "lsfd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsfd/"
description: "lsfd – list file descriptors"
---

<p>lsfd – list file descriptors</p> <h2>SYNOPSIS</h2>
<pre><code>lsfd [option]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsfd</b> is intended to be a modern replacement for <b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8) on Linux systems. Unlike <b>lsof</b>, <b>lsfd</b> is specialized to Linux kernel; it supports Linux specific features like namespaces with simpler code. <b>lsfd</b> is not a drop-in replacement for <b>lsof</b>; they are different in the command line interface and output formats.</p>
<p>The default output is subject to change. So whenever possible, you should avoid using default outputs in your scripts. Always explicitly define expected columns by using <b>--output</b> <i>columns-list</i> in environments where a stable output is required.</p>
<p><b>lsfd</b> uses Libsmartcols for output formatting and filtering. See the description of <b>--output</b> option for customizing the output format, and <b>--filter</b> option for filtering. Use <b>lsfd --list-columns</b> to get a list of all available columns.</p> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--threads</b></p>
<p>List in threads level.</p>
<p><b>-J</b>, <b>--json</b></p>
<p>Use JSON output format.</p>
<p><b>-n</b>, <b>--noheadings</b></p>
<p>Don’t print headings.</p>
<p><b>-o</b>, <b>--output</b> <i>list</i></p>
<p>Specify which output columns to print. See the <b>OUTPUT COLUMNS</b> section for details of available columns.</p><p>The default list of columns may be extended if <i>list</i> is specified in the format +<i>list</i> (e.g., <b>lsfd -o +DELETED</b>).</p> <p><b>-r</b>, <b>--raw</b></p>
<p>Use raw output format.</p>
<p><b>--notruncate</b></p>
<p>Don’t truncate text in columns.</p>
<p><b>-p</b>, <b>--pid</b> <i>list</i></p>
<p>Collect information only for the specified processes. The <i>list</i> is a comma-separated list of PIDs. See also <b>FILTER EXAMPLES</b>.</p>
<p><b>-i</b>[<b>4</b>|<b>6</b>], <b>--inet</b>[<b>=4</b>|<b>=6</b>]</p>
<p>List only IPv4 sockets and/or IPv6 sockets.</p>
<p><b>-Q</b>, <b>--filter</b> <i>expression</i></p>
<p>Print only the files matching the condition represented by the <i>expression</i>. See also <b>scols-filter</b>(5) and <b>FILTER EXAMPLES</b>.</p><p>The <b>-Q</b> option with a PID (for example: <b>-Q PID==1</b>) and the <b>-p</b> option (for example: <b>-p 1</b>) can be used to achieve the same result, but using the <b>-p</b> option is much more efficient because it works at a much earlier stage of processing than the <b>-Q</b> option.</p> <p><b>-C</b>, <b>--counter</b> <i>label</i>:<i>filter_expr</i></p>
<p>Define a custom counter used in <b>--summary</b> output. <b>lsfd</b> makes a counter named <i>label</i>. During collect information, <b>lsfd</b> counts files matching <i>filter_expr</i>, and stores the counted number to the counter named <i>label</i>. <b>lsfd</b> applies filters defined with <b>--filter</b> options before counting; files excluded by the filters are not counted.</p><p>See <b>scols-filter</b>(5) about <i>filter_expr</i>. <i>label</i> should not include <b>{</b> nor <b>:</b>. You can define multiple counters by specifying this option multiple times. See also <b>COUNTER EXAMPLES</b>.</p> <p><b>--summary</b>[<b>=</b><i>mode</i>]</p>
<p>This option controls summary lines output. The optional argument <i>mode</i> can be <b>only</b>, <b>append</b>, or <b>never</b>. If the <i>mode</i> argument is omitted, it defaults to <b>only</b>.</p><p>The summary reports counters. A counter consists of a label and an integer value. <b>--counter</b> is the option for defining a counter. If a user defines no counter, <b>lsfd</b> uses the definitions of pre-defined built-in counters (default counters) to make the summary output.</p>
<p>CAUTION: Using <b>--summary</b> and <b>--json</b> may make the output broken. Only combining <b>--summary</b>=<b>only</b> and <b>--json</b> is valid.</p> <p><b>--debug-filter</b></p>
<p>Dump the internal data structure for the filter and exit. This is useful only for <b>lsfd</b> developers.</p>
<p><b>--dump-counters</b></p>
<p>Dump the definition of counters used in <b>--summary</b> output.</p>
<p><b>--hyperlink</b>[<b>=</b><i>when</i>]</p>
<p>Print paths as terminal hyperlinks. The optional <i>when</i> argument can be <b>always</b>, <b>never</b>, or <b>auto</b>. If the argument is omitted, it defaults to <b>auto</b>, which means that hyperlinks will only be used when the output goes to a terminal.</p>
<p><b>-H</b>, <b>--list-columns</b></p>
<p>List the columns that can be specified with the <b>--output</b> option. Can be used with <b>--json</b> or <b>--raw</b> to get the list in a machine-readable format.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>ENVIRONMENT</h2>
<p><b>LIBSMARTCOLS_DEBUG</b>=all</p>
<p>enables libsmartcols debug output.</p>
<p><b>LIBSMARTCOLS_DEBUG_PADDING</b>=on</p>
<p>use visible padding characters.</p>
<p><b>LIBSMARTCOLS_JSON</b>=compact|lines</p>
<p>Controls JSON output format when using <b>--json</b>. Supported values are <b>compact</b> for JSON output with minimal whitespace, and <b>lines</b> for JSON Lines format (one JSON object per line). If unset or set to any other value, pretty-printed JSON is used.</p> <h2>OUTPUT COLUMNS</h2>
<p>Each column has a type. Types are surround by &lt; and &gt;.</p>
<p>CAUTION: The names and types of columns are not stable yet. They may be changed in the future releases.</p>
<p>AINODECLASS &lt;string&gt;</p>
<p>Class of anonymous inode.</p>
<p>ASSOC &lt;string&gt;</p>
<p>Association between file and process.</p>
<p>BLKDRV &lt;string&gt;</p>
<p>Block device driver name resolved by /proc/devices.</p>
<p>BPF-MAP.ID &lt;number&gt;</p>
<p>Bpf map ID.</p>
<p>BPF-MAP.TYPE &lt;string&gt;</p>
<p>Decoded name of bpf map type.</p>
<p>BPF-MAP.TYPE.RAW &lt;number&gt;</p>
<p>Bpf map type (raw).</p>
<p>BPF.NAME &lt;string&gt;</p>
<p>Bpf object name.</p>
<p>BPF-PROG.ID &lt;number&gt;</p>
<p>Bpf program ID.</p>
<p>BPF-PROG.TAG &lt;string&gt;</p>
<p>Bpf program TAG.</p>
<p>BPF-PROG.TYPE &lt;string&gt;</p>
<p>Decoded name of bpf program type.</p>
<p>BPF-PROG.TYPE.RAW &lt;number&gt;</p>
<p>Bpf program type (raw).</p>
<p>CHRDRV &lt;string&gt;</p>
<p>Character device driver name resolved by /proc/devices.</p>
<p>COMMAND &lt;string&gt;</p>
<p>Command of the process opening the file.</p>
<p>DELETED &lt;boolean&gt;</p>
<p>Reachability from the file system.</p>
<p>DEV &lt;string&gt;</p>
<p>ID of the device containing the file.</p>
<p>DEVTYPE &lt;string&gt;</p>
<p>Device type (blk, char, or nodev).</p>
<p>ENDPOINTS &lt;string&gt;</p>
<p>IPC endpoints information communicated with the fd.</p><p><b>lsfd</b> collects endpoints within the processes that <b>lsfd</b> scans; <b>lsfd</b> may miss some endpoints if you limits the processes with <b>-p</b> option.</p>
<p>The format of the column depends on the object associated with the fd:</p>
<p>FIFO type, mqueue type, ptmx and pts sources</p>
<p><i>PID</i>,<i>COMMAND</i>,<i>ASSOC</i>[-r][-w]</p><p>The last characters ([-r][-w]) represent the read and/or write mode of the endpoint.</p> <p>eventfd type</p>
<p><i>PID</i>,<i>COMMAND</i>,<i>ASSOC</i></p>
<p>UNIX</p>
<p>Same as <i>UNIX-STREAM</i>.</p><p>In a container, <b>lsfd</b> may not fill <i>ENDPOINTS</i> column. <b>lsfd</b> uses <b><a href="/docs/linux/man/7-sock_diag/">sock_diag</a></b>(7) to collect information about UNIX endpoints. SELinux may limit the use <b>sock_diag</b> in a container. You can remove the limit by setting 1 to <i>virt_sandbox_use_netlink</i> bool. See <b>container_selinux</b>(8) for more details.</p> <p>UNIX-STREAM</p>
<p><i>PID</i>,<i>COMMAND</i>,<i>ASSOC</i>[-r?][-w?]</p><p>About the last characters ([-r?][-w?]), see the description of <i>SOCK.SHUTDOWN</i>.</p> <p>EVENTFD.ID &lt;number&gt;</p>
<p>Eventfd ID.</p>
<p>EVENTPOLL.TFDS &lt;string&gt;</p>
<p>File descriptors targeted by the eventpoll file.</p>
<p>FD &lt;number&gt;</p>
<p>File descriptor for the file.</p>
<p>FLAGS &lt;string&gt;</p>
<p>Flags specified when opening the file.</p>
<p>FUID &lt;number&gt;</p>
<p>User ID number of the file’s owner.</p>
<p>INET.LADDR &lt;string&gt;</p>
<p>Local IP address.</p>
<p>INET.RADDR &lt;string&gt;</p>
<p>Remote IP address.</p>
<p>INET6.LADDR &lt;string&gt;</p>
<p>Local IP6 address.</p>
<p>INET6.RADDR &lt;string&gt;</p>
<p>Remote IP6 address.</p>
<p>INODE &lt;number&gt;</p>
<p>Inode number.</p>
<p>INOTIFY.INODES &lt;string&gt;</p>
<p>Cooked version of INOTIFY.INODES.RAW. The format of the element is <i>inode-number</i>,<i>source-of-inode</i>.</p>
<p>INOTIFY.INODES.RAW &lt;string&gt;</p>
<p>List of monitoring inodes. The format of the element is <i>inode-number</i>,<i>device-major</i>:<i>device-minor</i>.</p>
<p>KNAME &lt;string&gt;</p>
<p>Raw file name extracted from from /proc/<i>pid</i>/fd/<i>fd</i> or /proc/<i>pid</i>/map_files/<i>region</i>.</p>
<p>KTHREAD &lt;boolean&gt;</p>
<p>Whether the process is a kernel thread or not.</p>
<p>MAJ:MIN &lt;string&gt;</p>
<p>Device ID for special, or ID of device containing file.</p>
<p>MAPLEN &lt;number&gt;</p>
<p>Length of file mapping (in page).</p>
<p>MISCDEV &lt;string&gt;</p>
<p>Misc character device name resolved by /proc/misc.</p>
<p>MNTID &lt;number&gt;</p>
<p>Mount ID.</p>
<p>MODE &lt;string&gt;</p>
<p>Access mode (rwx).</p>
<p>NAME &lt;string&gt;</p>
<p>Cooked version of KNAME. It is mostly same as KNAME.</p><p>Some files have special formats and information sources:</p>
<p>AF_VSOCK</p>
<p>state=<i>SOCK.STATE</i> type=<i>SOCK.TYPE</i> laddr=<i>VSOCK.LADDR</i>[ raddr=<i>VSOCK.RADDR</i>]</p><p>raddr is not shown for listening sockets.</p> <p>bpf-map</p>
<p>id=<i>BPF-MAP.ID</i> type=<i>BPF-MAP.TYPE</i>[ name=<i>BPF.NAME</i>]</p>
<p>bpf-prog</p>
<p>id=<i>BPF-PROG.ID</i> type=<i>BPF-PROG.TYPE</i> tag= <i>BPF-PROG.TAG</i> [ name=<i>BPF.NAME</i>]</p>
<p>eventpoll</p>
<p>tfds=<i>EVENTPOLL.TFDS</i></p>
<p>eventfd</p>
<p>id=<i>EVENTFD.ID</i></p>
<p>inotify</p>
<p>inodes=<i>INOTIFY.INODES</i></p>
<p>misc:tun</p>
<p>iface=<i>TUN.IFACE</i>[ devnetns=<i>TUN.DEVNETNS</i>][ socknetns=<i>SOCK.NETNS</i>]</p>
<p>NETLINK</p>
<p>protocol=<i>NETLINK.PROTOCOL</i>[ lport=<i>NETLINK.LPORT</i>[ group=<i>NETLINK.GROUPS</i>]]</p>
<p>PACKET</p>
<p>type=<i>SOCK.TYPE</i>[ protocol=<i>PACKET.PROTOCOL</i>][ iface=<i>PACKET.IFACE</i>]</p>
<p>pidfd</p>
<p>pid=<i>TARGET-PID</i> comm=<i>TARGET-COMMAND</i> nspid=<i>TARGET-NSPIDS</i></p><p><b>lsfd</b> extracts <i>TARGET-PID</i> and <i>TARGET-NSPIDS</i> from /proc/<i>pid</i>/fdinfo/<i>fd</i>.</p> <p>PING</p>
<p>state=<i>SOCK.STATE</i>[ id=<i>PING.ID</i>][ laddr=<i>INET.LADDR</i> [ raddr=<i>INET.RADDR</i>]]</p>
<p>PINGv6</p>
<p>state=<i>SOCK.STATE</i>[ id=<i>PING.ID</i>][ laddr=<i>INET6.LADDR</i> [ raddr=<i>INET6.RADDR</i>]]</p>
<p>ptmx</p>
<p>tty-index=<i>PTMX.TTY-INDEX</i></p><p><b>lsfd</b> extracts <i>PTMX.TTY-INDEX</i> from /proc/<i>pid</i>/fdinfo/<i>fd</i>.</p> <p>RAW</p>
<p>state=<i>SOCK.STATE</i>[ protocol=<i>RAW.PROTOCOL</i> [ laddr=<i>INET.LADDR</i> [ raddr=<i>INET.RADDR</i>]]]</p>
<p>RAWv6</p>
<p>state=<i>SOCK.STATE</i>[ protocol=<i>RAW.PROTOCOL</i> [ laddr=<i>INET6.LADDR</i> [ raddr=<i>INET6.RADDR</i>]]]</p>
<p>signalfd</p>
<p>mask=<i>SIGNALFD.MASK</i></p>
<p>TCP, TCPv6</p>
<p>state=<i>SOCK.STATE</i>[ laddr=<i>TCP.LADDR</i> [ raddr=<i>TCP.RADDR</i>]]</p>
<p>timerfd</p>
<p>clockid=<i>TIMERFD.CLOCKID</i>[ remaining=<i>TIMERFD.REMAINING</i> [ interval=<i>TIMERFD.INTERVAL</i>]]</p>
<p>UDP, UDPv6</p>
<p>state=<i>SOCK.STATE</i>[ laddr=<i>UDP.LADDR</i> [ raddr=<i>UDP.RADDR</i>]]</p><p><b>lsfd</b> hides raddr= if <i>UDP.RADDR</i> is 0.0.0.0 and <i>UDP.RPORT</i> is 0.</p> <p>UDP-LITE, UDPLITEv6</p>
<p>state=<i>SOCK.STATE</i>[ laddr=<i>UDPLITE.LADDR</i> [ raddr=<i>UDPLITE.RADDR</i>]]</p>
<p>UNIX-STREAM</p>
<p>state=<i>SOCK.STATE</i>[ path=<i>UNIX.PATH</i>]</p>
<p>UNIX</p>
<p>state=<i>SOCK.STATE</i>[ path=<i>UNIX.PATH</i>] type=<i>SOCK.TYPE</i></p> <p>Note that (deleted) markers are removed from this column. Refer to <i>KNAME</i>, <i>DELETED</i>, or <i>XMODE</i> to know the readability of the file from the file system. <br/>
</p> <p>NETLINK.GROUPS &lt;number&gt;</p>
<p>Netlink multicast groups.</p>
<p>NETLINK.LPORT &lt;number&gt;</p>
<p>Netlink local port id.</p>
<p>NETLINK.PROTOCOL &lt;string&gt;</p>
<p>Netlink protocol.</p>
<p>NLINK &lt;number&gt;</p>
<p>Link count.</p>
<p>NS.NAME &lt;string&gt;</p>
<p>Name (<i>NS.TYPE</i>:[<i>INODE</i>]) of the namespace specified with the file.</p>
<p>NS.TYPE &lt;string&gt;</p>
<p>Type of the namespace specified with the file. The type is mnt, cgroup, uts, ipc, user, pid, net, time, or unknown.</p>
<p>OWNER &lt;string&gt;</p>
<p>Owner of the file.</p>
<p>PACKET.IFACE &lt;string&gt;</p>
<p>Interface name associated with the packet socket.</p>
<p>PACKET.PROTOCOL &lt;string&gt;</p>
<p>L2 protocol name associated with the packet socket (decoded).</p>
<p>PACKET.PROTOCOL.RAW &lt;number&gt;</p>
<p>L2 protocol number associated with the packet socket (raw).</p>
<p>PARTITION &lt;string&gt;</p>
<p>Block device name resolved by /proc/partition.</p>
<p>PID &lt;number&gt;</p>
<p>PID of the process opening the file.</p>
<p>PIDFD.COMM &lt;string&gt;</p>
<p>Command of the process targeted by the pidfd.</p>
<p>PIDFD.NSPID &lt;string&gt;</p>
<p>Value of NSpid field in /proc/<i>pid</i>/fdinfo/<i>fd</i> of the pidfd.</p><p>Quoted from kernel/fork.c of Linux source tree:</p> <p>If pid namespaces are supported then this function will also print the pid of a given pidfd refers to for all descendant pid namespaces starting from the current pid namespace of the instance, i.e. the Pid field and the first entry in the NSpid field will be identical.</p>
<p>Note that this differs from the Pid and NSpid fields in /proc/&lt;pid&gt;/status where Pid and NSpid are always shown relative to the pid namespace of the procfs instance. <br/>
</p> <p>PIDFD.PID &lt;number&gt;</p>
<p>PID of the process targeted by the pidfd.</p>
<p>PING.ID &lt;`number`&gt;</p>
<p>ICMP echo request id used on the PING socket.</p>
<p>POS &lt;number&gt;</p>
<p>File position.</p>
<p>RAW.PROTOCOL &lt;string&gt;</p>
<p>Protocol name of the raw socket (decoded).</p>
<p><br/>
<b>Note</b></p><p>The data type of this column was &lt;number&gt; from v2.39 to v2.41.</p>
 <p>RAW.PROTOCOL.RAW &lt;number&gt;</p>
<p>Protocol number of the raw socket (raw).</p>
<p>RDEV &lt;string&gt;</p>
<p>Device ID (if special file).</p>
<p>SIGNALFD.MASK &lt;string&gt;</p>
<p>Masked signals.</p>
<p>SIZE &lt;number&gt;</p>
<p>File size.</p>
<p>SOCK.LISTENING &lt;boolean&gt;</p>
<p>Listening socket.</p>
<p>SOCK.NETS &lt;number&gt;</p>
<p>Inode identifying network namespace where the socket belongs.</p>
<p>SOCK.PROTONAME &lt;string&gt;</p>
<p>Protocol name.</p>
<p>SOCK.SHUTDOWN &lt;string&gt;</p>
<p>Shutdown state of socket.</p><p>[-r?]</p>
<p>If the first character is <i>r</i>, the receptions are allowed. If it is <i>-</i>, the receptions are disallowed. If it is <i>?</i>, the state is unknown.</p>
<p>[-w?]</p>
<p>If the second character is <i>w</i>, the transmissions are allowed. If it is <i>-</i>, the transmissions are disallowed. If it is <i>?</i>, the state is unknown.</p> <p>SOCK.STATE &lt;string&gt;</p>
<p>State of socket.</p>
<p>SOCK.TYPE &lt;string&gt;</p>
<p>Type of socket. Here type means the second parameter of socket system call:</p>
<p>•stream</p>

<p>•dgram</p>

<p>•raw</p>

<p>•rdm</p>

<p>•seqpacket</p>

<p>•dccp</p>

<p>•packet</p> <p>SOURCE &lt;string&gt;</p>
<p>File system, partition, or device containing the file. For the association having ERROR as the value for <i>TYPE</i> column, <b>lsfd</b> fills this column with <i>syscall</i>:_errno_.</p>
<p>STTYPE &lt;string&gt;</p>
<p>Raw file types returned from <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2): BLK, CHR, DIR, FIFO, LINK, REG, SOCK, or UNKN.</p>
<p>TCP.LADDR &lt;string&gt;</p>
<p>Local L3 (<i>INET.LADDR</i> or <i>INET6.LADDR</i>) address and local TCP port.</p>
<p>TCP.LPORT &lt;number&gt;</p>
<p>Local TCP port.</p>
<p>TCP.RADDR &lt;string&gt;</p>
<p>Remote L3 (<i>INET.RADDR</i> or <i>INET6.RADDR</i>) address and remote TCP port.</p>
<p>TCP.RPORT &lt;number&gt;</p>
<p>Remote TCP port.</p>
<p>TID &lt;number&gt;</p>
<p>Thread ID of the process opening the file.</p>
<p>TIMERFD.CLOCKID &lt;string&gt;</p>
<p>Clockid.</p>
<p>TIMERFD.INTERVAL &lt;number&gt;</p>
<p>Interval.</p>
<p>TIMERFD.REMAINING &lt;number&gt;</p>
<p>Remaining time.</p>
<p>PTMX.TTY-INDEX &lt;number&gt;</p>
<p>TTY index of the counterpart.</p>
<p>TUN.DEVNETNS &lt;number&gt;</p>
<p>Inode identifying network namespace where the device belongs.</p>
<p>TUN.IFACE &lt;string&gt;</p>
<p>Network interface behind the tun device.</p>
<p>TYPE &lt;string&gt;</p>
<p>Cooked version of <i>STTYPE</i>. It is same as <i>STTYPE</i> with exceptions. For <i>SOCK</i>, print the value for <i>SOCK.PROTONAME</i>. For <i>UNKN</i>, print the value for <i>AINODECLASS</i> if <i>SOURCE</i> is anon_inodefs.</p><p>If <b>lsfd</b> gets an error when calling a syscall to know about a target file descriptor, <b>lsfd</b> fills this column for it with ERROR.</p> <p>UDP.LADDR &lt;string&gt;</p>
<p>Local IP address and local UDP port.</p>
<p>UDP.LPORT &lt;number&gt;</p>
<p>Local UDP port.</p>
<p>UDP.RADDR &lt;string&gt;</p>
<p>Remote IP address and remote UDP port.</p>
<p>UDP.RPORT &lt;number&gt;</p>
<p>Remote UDP port.</p>
<p>UDPLITE.LADDR &lt;string&gt;</p>
<p>Local IP address and local UDPLite port.</p>
<p>UDPLITE.LPORT &lt;number&gt;</p>
<p>Local UDP port.</p>
<p>UDPLITE.RADDR &lt;string&gt;</p>
<p>Remote IP address and remote UDPLite port.</p>
<p>UDPLITE.RPORT &lt;number&gt;</p>
<p>Remote UDP port.</p>
<p>UID &lt;number&gt;</p>
<p>User ID number.</p>
<p>UNIX.IPEER &lt; number &gt;</p>
<p>Inode number for the peer of the UNIX domain socket.</p><p>If <b>lsfd</b> runs in a container, it may not fill <i>UNIX.IPEER</i> column. See the description of <i>UNIX</i> in <i>ENDPOINTS</i> column for more details.</p> <p>UNIX.PATH &lt;string&gt;</p>
<p>Filesystem pathname for UNIX domain socket.</p>
<p>USER &lt;string&gt;</p>
<p>User of the process.</p>
<p>VSOCK.LADDR &lt;string&gt;, VSOCK.RADDR &lt;string&gt;</p>
<p>Local VSOCK address. The format of the element is <i>VSOCK.LCID</i>:<i>VSOCK.LPORT</i>.</p><p>Well-known CIDs will be decoded: “*”, “hypervisor”, “local”, or “host”. Well-known ports will be decoded: “*”.</p> <p>VSOCK.LCID &lt;number&gt;, VSOCK.RCID &lt;number&gt;</p>
<p>Local and remote VSOCK context identifiers.</p>
<p>VSOCK.LPORT &lt;number&gt;, VSOCK.RPORT &lt;number&gt;</p>
<p>Local and remote VSOCK ports.</p>
<p>XMODE &lt;string&gt;</p>
<p>Extended version of <i>MODE</i>. This column may grow; new letters may be appended to <i>XMODE</i> when <b>lsfd</b> supports a new state of file descriptors and/or memory mappings.</p><p>[-r]</p>
<p>opened of mapped for reading. This is also in <i>MODE</i>.</p>
<p>[-w]</p>
<p>opened of mapped for writing. This is also in <i>MODE</i>.</p>
<p>[-x]</p>
<p>mapped for executing the code. This is also in <i>MODE</i>.</p>
<p>[-D]</p>
<p>deleted from the file system. See also <i>DELETED</i>.</p>
<p>[-Ll]</p>
<p>locked or leased. <i>l</i> represents a read, a shared lock or a read lease. <i>L</i> represents a write or an exclusive lock or a write lease. If both read/shared and write/exclusive locks or leases are taken by a file descriptor, <i>L</i> is used as the flag.</p>
<p>[-m]</p>
<p>Multiplexed. If the file descriptor is targeted by a eventpoll file or classical system calls for multiplexing (<b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), <b><a href="/docs/linux/man/2-poll/">poll</a></b>(2), and <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2)), this bit flag is set. Note that if an invocation of the classical system calls is interrupted, <b>lsfd</b> may fail to mark <i>m</i> on the file descriptors monitored by the invocation. See <b><a href="/docs/linux/man/2-restart_syscall/">restart_syscall</a></b>(2).</p> <h2>FILTER EXAMPLES</h2>
<p><b>lsfd</b> has few options for filtering. In most of cases, what you should know is <b>-Q</b> (or <b>--filter</b>) option. Combined with <b>-o</b> (or <b>--output</b>) option, you can customize the output as you want.</p>
<p>List files associated with PID 1 and PID 2 processes:</p>

 <pre># lsfd -Q '(PID == 1) or (PID == 2)'</pre> <p>Do the same in an alternative way:</p>

 <pre># lsfd -Q '(PID == 1) || (PID == 2)'</pre> <p>Do the same in a more efficient way:</p>

 <pre># lsfd --pid 1,2</pre> <p>Whitespaces can be used instead of a comma:</p>

 <pre># lsfd --pid '1 2'</pre> <p>Utilize <b><a href="/docs/linux/man/1-pidof/">pidof</a></b>(1) for list the files associated with &quot;firefox&quot;:</p>

 <pre># lsfd --pid &quot;$(pidof firefox)&quot;</pre> <p>List the 1st file descriptor opened by PID 1 process:</p>

 <pre># lsfd -Q '(PID == 1) and (FD == 1)'</pre> <p>Do the same in an alternative way:</p>

 <pre># lsfd -Q '(PID == 1) &amp;&amp; (FD == 1)'</pre> <p>List all running executables:</p>

 <pre># lsfd -Q 'ASSOC == &quot;exe&quot;'</pre> <p>Do the same in an alternative way:</p>

 <pre># lsfd -Q 'ASSOC eq &quot;exe&quot;'</pre> <p>Do the same but print only file names:</p>

 <pre># lsfd -o NAME -Q 'ASSOC eq &quot;exe&quot;' | sort -u</pre> <p>List deleted files associated to processes:</p>

 <pre># lsfd -Q 'DELETED'</pre> <p>List non-regular files:</p>

 <pre># lsfd -Q 'TYPE != &quot;REG&quot;'</pre> <p>List block devices:</p>

 <pre># lsfd -Q 'DEVTYPE == &quot;blk&quot;'</pre> <p>Do the same with TYPE column:</p>

 <pre># lsfd -Q 'TYPE == &quot;BLK&quot;'</pre> <p>List files including &quot;dconf&quot; directory in their names:</p>

 <pre># lsfd -Q 'NAME =~ &quot;.\*/dconf/.*&quot;'</pre> <p>List files opened in a QEMU virtual machine:</p>

 <pre># lsfd -Q '(COMMAND =~ &quot;.\*qemu.*&quot;) and (FD &gt;= 0)'</pre> <p>List timerfd files expired within 0.5 seconds:</p>

 <pre># lsfd -Q '(TIMERFD.remaining &lt; 0.5) and (TIMERFD.remaining &gt; 0.0)'</pre> <p>List processes communicating via unix stream sockets:</p>

 <pre># lsfd  -Q 'TYPE == &quot;UNIX-STREAM&quot; &amp;&amp; UNIX.PATH =~ &quot;.+&quot;' -oUNIX.PATH,PID,COMMAND,FD,SOCK.STATE,ENDPOINTS</pre> <p>List processes communicating via a specified unix stream socket:</p>

 <pre># lsfd  -Q 'TYPE == &quot;UNIX-STREAM&quot; &amp;&amp; UNIX.PATH == &quot;@/tmp/.X11-unix/X0&quot;' -oUNIX.PATH,PID,COMMAND,FD,SOCK.STATE,ENDPOINTS</pre> <h2>COUNTER EXAMPLES</h2>
<p>Report the numbers of netlink socket descriptors and unix socket descriptors:</p>

 <pre># lsfd --summary=only \
        -C 'netlink sockets':'(NAME =~ &quot;NETLINK:.*&quot;)' \
        -C 'unix sockets':'(NAME =~ &quot;UNIX:.*&quot;)'
VALUE COUNTER
   57 netlink sockets
 1552 unix sockets</pre> <p>Do the same but print in JSON format:</p>

 <pre># lsfd --summary=only --json \
        -C 'netlink sockets':'(NAME =~ &quot;NETLINK:.*&quot;)' \
        -C 'unix sockets':'(NAME =~ &quot;UNIX:.*&quot;)'
{
   &quot;lsfd-summary&quot;: [
      {
         &quot;value&quot;: 15,
         &quot;counter&quot;: &quot;netlink sockets&quot;
      },{
         &quot;value&quot;: 798,
         &quot;counter&quot;: &quot;unix sockets&quot;
      }
   ]
}</pre> <h2>HISTORY</h2>
<p>The <b>lsfd</b> command is part of the util-linux package since v2.38.</p> <h2>AUTHORS</h2>
<p><i>Masatake YAMATO</i> &lt;yamato@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b>bpftool</b>(8), <b>bps</b>(8), <b><a href="/docs/linux/man/8-lslocks/">lslocks</a></b>(8), <b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8), <b><a href="/docs/linux/man/1-pidof/">pidof</a></b>(1), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5), <b>scols-filter</b>(5), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/7-vsock/">vsock</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>lsfd</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
