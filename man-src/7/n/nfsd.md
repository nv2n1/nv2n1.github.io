---
title: "nfsd(7)"
name: "nfsd"
section: "7"
letter: "n"
url: "/docs/linux/man/7-nfsd/"
description: "nfsd – special filesystem for controlling Linux NFS server"
---

<p>nfsd – special filesystem for controlling Linux NFS server</p> <h2>SYNPOSIS</h2>
<p><b>mount -t nfsd nfsd /proc/fs/nfsd</b></p> <h2>DESCRIPTION</h2>
<p>The <b>nfsd</b> filesystem is a special filesystem which provides access to the Linux NFS server. Writing to files in this filesystem can affect the server. Reading from them can provide information about the server.</p>
<p>As well as this filesystem, there are a collection of files in the <b>procfs</b> filesystem (normally mounted at <b>/proc</b>) which are used to control the NFS server. This manual page describes all of these files.</p>
<p>The <i>exportfs</i> and <i>mountd</i> programs (part of the nfs-utils package) expect to find this filesystem mounted at <b>/proc/fs/nfsd</b> or <b>/proc/fs/nfs</b>.</p> <h2>DETAILS</h2>
<p>Files in the <b>nfsd</b> filesystem include:</p>
<dl> 
<dt><b>exports</b></dt> 
<dd>This file contains a list of filesystems that are currently exported and clients that each filesystem is exported to, together with a list of export options for that client/filesystem pair. This is similar to the <b>/proc/fs/nfs/exports</b> file in 2.4. One difference is that a client doesn't necessarily correspond to just one host. It can respond to a large collection of hosts that are being treated identically. <p>Each line of the file contains a path name, a client name, and a number of options in parentheses. Any space, tab, newline or back-slash character in the path name or client name will be replaced by a backslash followed by the octal ASCII code for that character.</p>  </dd> 
<dt><b>threads</b></dt> 
<dd>This file represents the number of <b>nfsd</b> thread currently running. Reading it will show the number of threads. Writing an ASCII decimal number will cause the number of threads to be changed (increased or decreased as necessary) to achieve that number.  </dd> 
<dt><b>filehandle</b></dt> 
<dd>This is a somewhat unusual file in that what is read from it depends on what was just written to it. It provides a transactional interface where a program can open the file, write a request, and read a response. If two separate programs open, write, and read at the same time, their requests will not be mixed up. <p>The request written to <b>filehandle</b> should be a client name, a path name, and a number of bytes. This should be followed by a newline, with white-space separating the fields, and octal quoting of special characters.</p> <p>On writing this, the program will be able to read back a filehandle for that path as exported to the given client. The filehandle's length will be at most the number of bytes given.</p> <p>The filehandle will be represented in hex with a leading '\x'.</p>  </dd> 
<dt><b>clients/</b></dt> 
<dd>This directory contains a subdirectory for each NFSv4 client. Each file under that subdirectory gives some details about the client in YAML format. In addition, writing &quot;expire\n&quot; to the <b>ctl</b> file will force the server to immediately revoke all state held by that client.  </dd>
</dl>
<p>The directory <b>/proc/net/rpc</b> in the <b>procfs</b> filesystem contains a number of files and directories. The files contain statistics that can be display using the <i>nfsstat</i> program. The directories contain information about various caches that the NFS server maintains to keep track of access permissions that different clients have for different filesystems. The caches are:</p>

<dl> 
<dt><b>auth.unix.ip</b></dt> 
<dd>This cache contains a mapping from IP address to the name of the authentication domain that the ipaddress should be treated as part of.  </dd> 
<dt><b>nfsd.export</b></dt> 
<dd>This cache contains a mapping from directory and domain to export options.  </dd> 
<dt><b>nfsd.fh</b></dt> 
<dd>This cache contains a mapping from domain and a filesystem identifier to a directory. The filesystem identifier is stored in the filehandles and consists of a number indicating the type of identifier and a number of hex bytes indicating the content of the identifier.  </dd>
</dl>
<p>Each directory representing a cache can hold from 1 to 3 files. They are:</p>
<dl> 
<dt><b>flush</b></dt> 
<dd>When a number of seconds since epoch (1 Jan 1970) is written to this file, all entries in the cache that were last updated before that file become invalidated and will be flushed out. Writing a time in the future (in seconds since epoch) will flush everything. This is the only file that will always be present.  </dd> 
<dt><b>content</b></dt> 
<dd>This file, if present, contains a textual representation of ever entry in the cache, one per line. If an entry is still in the cache (because it is actively being used) but has expired or is otherwise invalid, it will be presented as a comment (with a leading hash character).  </dd> 
<dt><b>channel</b></dt> 
<dd>This file, if present, acts a channel for request from the kernel-based nfs server to be passed to a user-space program for handling. <p>When the kernel needs some information which isn't in the cache, it makes a line appear in the <b>channel</b> file giving the key for the information. A user-space program should read this, find the answer, and write a line containing the key, an expiry time, and the content. For example the kernel might make nfsd 127.0.0.1 <br/> appear in the <b>auth.unix.ip/content</b> file. The user-space program might then write nfsd 127.0.0.1 1057206953 localhost <br/> to indicate that 127.0.0.1 should map to localhost, at least for now.</p> <p>If the program uses <a href="/docs/linux/man/2-select/">select</a>(2) or <a href="/docs/linux/man/2-poll/">poll</a>(2) to discover if it can read from the <b>channel</b> then it will never see and end-of-file but when all requests have been answered, it will block until another request appears.</p>  </dd>
</dl>
<p>In the <b>/proc</b> filesystem there are 4 files that can be used to enabled extra tracing of nfsd and related code. They are: <br/> <b>/proc/sys/sunrpc/nfs_debug</b> <br/> <b>/proc/sys/sunrpc/nfsd_debug</b> <br/> <b>/proc/sys/sunrpc/nlm_debug</b> <br/> <b>/proc/sys/sunrpc/rpc_debug</b> <br/> <br/> They control tracing for the NFS client, the NFS server, the Network Lock Manager (lockd) and the underlying RPC layer respectively. Decimal numbers can be read from or written to these files. Each number represents a bit-pattern where bits that are set cause certain classes of tracing to be enabled. Consult the kernel header files to find out what number correspond to what tracing.</p>
 <h2>NOTES</h2>
<p>This file system is only available in Linux 2.6 and later series kernels (and in the later parts of the 2.5 development series leading up to 2.6). This man page does not apply to 2.4 and earlier.</p>
<p>Previously the nfsctl systemcall was used for communication between nfsd and user utilities. That systemcall was removed in kernel version 3.1. Older nfs-utils versions were able to fall back to nfsctl if necessary; that was removed from nfs-utils 1.3.5.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nfsd/">nfsd</a></b>(8), <b>rpc.nfsd</b>(8), <b><a href="/docs/linux/man/5-exports/">exports</a></b>(5), <b><a href="/docs/linux/man/8-nfsstat/">nfsstat</a></b>(8), <b><a href="/docs/linux/man/8-mountd/">mountd</a></b>(8) <b><a href="/docs/linux/man/8-exportfs/">exportfs</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>NeilBrown</p>
