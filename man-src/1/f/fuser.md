---

title: "fuser(1)"
name: "fuser"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fuser/"
description: "fuser – identify processes using files or sockets"
---

<p>fuser – identify processes using files or sockets</p> <h2>SYNOPSIS</h2>
<pre><code>fuser [-fuv] [-a|-s]
    [-4|-6] [-c|-m|-n space]
    [ -k [-i] [-M] [-w]
    [-SIGNAL] ] name ...
  
  fuser -l
  
  fuser -V</code></pre><h2>DESCRIPTION</h2>
<p><b>fuser</b> displays the PIDs of processes using the specified files or file systems. In the default display mode, each file name is followed by a letter denoting the type of access:</p>
 <dl> 
<dt><b>c</b></dt> 
<dd>current directory.</dd> 
<dt><b>e</b></dt> 
<dd>executable being run.</dd> 
<dt><b>f</b></dt> 
<dd>open file. <b>f</b> is omitted in default display mode.</dd> 
<dt><b>F</b></dt> 
<dd>open file for writing. <b>F</b> is omitted in default display mode.</dd> 
<dt><b>r</b></dt> 
<dd>root directory.</dd> 
<dt><b>m</b></dt> 
<dd>mmap'ed file or shared library.</dd> 
<dt><b>.</b></dt> 
<dd>Placeholder, omitted in default display mode.</dd>
</dl> <p><b>fuser</b> returns a non-zero return code if none of the specified files is accessed or in case of a fatal error. If at least one access has been found, <b>fuser</b> returns zero.</p>
<p>In order to look up processes using TCP and UDP sockets, the corresponding name space has to be selected with the <b>-n</b> option. By default <b>fuser</b> will look in both IPv6 and IPv4 sockets. To change the default behavior, use the <b>-4</b> and <b>-6</b> options. The socket(s) can be specified by the local and remote port, and the remote address. All fields are optional, but commas in front of missing fields must be present:</p>
<p>[<i>lcl_port</i>][,[<i>rmt_host</i>][,[<i>rmt_port</i>]]]</p>
<p>Either symbolic or numeric values can be used for IP addresses and port numbers.</p>
<p><b>fuser</b> outputs only the PIDs to stdout, everything else is sent to stderr.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Show all files specified on the command line. By default, only files that are accessed by at least one process are shown.</dd> 
<dt><b>-c</b></dt> 
<dd>Same as <b>-m</b> option, used for POSIX compatibility.</dd> 
<dt><b>-f</b></dt> 
<dd>Silently ignored, used for POSIX compatibility.</dd> 
<dt><b>-k</b>, <b>--kill</b></dt> 
<dd>Kill processes accessing the file. Unless changed with <b>-</b><i>SIGNAL</i>, SIGKILL is sent. An <b>fuser</b> process never kills itself, but may kill other <b>fuser</b> processes. The effective user ID of the process executing <b>fuser</b> is set to its real user ID before attempting to kill.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask the user for confirmation before killing a process. This option is silently ignored if <b>-k</b> is not present too.</dd> 
<dt><b>-I</b>, <b>--inode</b></dt> 
<dd>For the name space <b>file</b> let all comparisons be based on the inodes of the specified file(s) and never on the file names even on network based file systems.</dd> 
<dt><b>-l</b>, <b>--list-signals</b></dt> 
<dd>List all known signal names.</dd> 
<dt><b>-m</b><i> NAME, </i><b>--mount </b><i>NAME</i></dt> 
<dd><i>NAME</i> specifies a file on a mounted file system or a block device that is mounted. All processes accessing files on that file system are listed. If a directory is specified, it is automatically changed to <i>NAME</i>/ to use any file system that might be mounted on that directory.</dd> 
<dt><b>-M</b>, <b>--ismountpoint</b></dt> 
<dd>Request will be fulfilled only if <i>NAME</i> specifies a mountpoint. This is an invaluable seat belt which prevents you from killing the machine if <i>NAME</i> happens to not be a filesystem.</dd> 
<dt><b>-w</b></dt> 
<dd>Kill only processes which have write access. This option is silently ignored if <b>-k</b> is not present too.</dd> 
<dt><b>-n</b><i> NAMESPACE, </i><b>--namespace </b><i>NAMESPACE</i></dt> 
<dd>Select a different name space. The name spaces <b>file</b> (file names, the default), <b>udp</b> (local UDP ports), and <b>tcp</b> (local TCP ports) are supported. For ports, either the port number or the symbolic name can be specified. If there is no ambiguity, the shortcut notation <i>name</i><b>/</b><i>space</i> (e.g., <i>80</i><b>/</b><i>tcp</i><b>)</b> can be used.</dd> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>Silent operation. <b>-u</b> and <b>-v</b> are ignored in this mode. <b>-a</b> must not be used with <b>-s</b>.</dd> 
<dt><b>-</b><i>SIGNAL</i></dt> 
<dd>Use the specified signal instead of SIGKILL when killing processes. Signals can be specified either by name (e.g., <b>-HUP</b>) or by number (e.g., <b>-1</b>). This option is silently ignored if the <b>-k</b> option is not used.</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Append the user name of the process owner to each PID.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode. Processes are shown in a <b>ps</b>-like style. The fields PID, USER and COMMAND are similar to <b>ps</b>. ACCESS shows how the process accesses the file. Verbose mode will also show when a particular file is being accessed as a mount point, knfs export or swap file. In this case <b>kernel</b> is shown instead of the PID.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>Search only for IPv4 sockets. This option must not be used with the <b>-6</b> option and only has an effect with the tcp and udp namespaces.</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>Search only for IPv6 sockets. This option must not be used with the <b>-4</b> option and only has an effect with the tcp and udp namespaces.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/proc</dt> 
<dd>location of the proc file system</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>fuser -km /home</b></dt> 
<dd>kills all processes accessing the file system /home in any way.</dd> 
<dt><b>if fuser -s /dev/ttyS1; then :; else </b><i>command</i><b>; fi</b></dt> 
<dd>invokes <i>command</i> if no other process is using /dev/ttyS1.</dd> 
<dt><b>fuser telnet/tcp</b></dt> 
<dd>shows all processes at the (local) TELNET port.</dd>
</dl> <h2>RESTRICTIONS</h2>
<p>Processes accessing the same file or file system several times in the same way are only shown once.</p>
<p>If the same object is specified several times on the command line, some of those entries may be ignored.</p>
<p><b>fuser</b> may only be able to gather partial information unless run with privileges. As a consequence, files opened by processes belonging to other users may not be listed and executables may be classified as mapped only.</p>
<p><b>fuser</b> cannot report on any processes that it doesn't have permission to look at the file descriptor table for. The most common time this problem occurs is when looking for TCP or UDP sockets when running <b>fuser</b> as a non-root user. In this case <b>fuser</b> will report no access.</p>
<p>Installing <b>fuser</b> SUID root will avoid problems associated with partial information, but may be undesirable for security and privacy reasons.</p>
<p><b>udp</b> and <b>tcp</b> name spaces, and UNIX domain sockets can't be searched with kernels older than 1.3.78.</p>
<p>Accesses by the kernel are only shown with the <b>-v</b> option.</p>
<p>The <b>-k</b> option only works on processes. If the user is the kernel, <b>fuser</b> will print an advice, but take no action beyond that.</p>
<p><b>fuser</b> will not see block devices mounted by processes in a different mount namespace. This is due to the device ID shown in the process' file descriptor table being from the process namespace, not fuser's; meaning it won't match.</p> <h2>BUGS</h2>
<p><b>fuser -m /dev/sgX</b> will show (or kill with the <b>-k</b> flag) all processes, even if you don't have that device configured. There may be other devices it does this for too.</p>
<p>The mount <b>-m</b> option will match any file within the same device as the specified file, use the <b>-M</b> option as well if you mean to specify only the mount point.</p>
<p><b>fuser</b> will not match mapped files, such as a process' shared libraries if they are on a <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5) filesystem due to the device IDs being different for <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2) and <i>/proc/&lt;PID&gt;/maps</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-killall/">killall</a></b>(1), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2), <b><a href="/docs/linux/man/5-btrfs/">btrfs</a></b>(5), <b><a href="/docs/linux/man/8-lsof/">lsof</a></b>(8), <b><a href="/docs/linux/man/7-mount_namespaces/">mount_namespaces</a></b>(7), <b><a href="/docs/linux/man/1-pkill/">pkill</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2).</p>
