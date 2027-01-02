---
title: "AFS::ukernel(3)"
name: "afs-ukernel"
section: "3"
letter: "a"
url: "/docs/linux/man/3-afs-ukernel/"
description: "AFS::ukernel – Usermode cache manager for AFS"
---

<p>AFS::ukernel – Usermode cache manager for AFS</p> <h2>SYNOPSIS</h2>
<pre><code>  use AFS::ukernel;
  use POSIX;
  AFS::ukernel::uafs_Setup("/afs");
  AFS::ukernel::uafs_ParseArgs($args);
  AFS::ukernel::uafs_Run();
  $fd = AFS::ukernel::uafs_open($path, POSIX::O_RDONLY);</code></pre><h2>DESCRIPTION</h2>
<p>AFS::ukernel contains the Perl bindings for libuafs. It allows Perl scripts to access files in AFS just like a normal AFS client would (including cache management and all), without the need of a kernel module.</p>
<p>This documentation does not cover all subroutines in AFS::ukernel. It just serves to provide documentation on semantics or functionality that is specific to the AFS::ukernel, or differs from the semantics or functionality of libuafs proper in some way. See the libuafs API or documentation for the rest of the subroutines, as they will behave the same here as in libuafs.</p> <h2>SUBROUTINES</h2>
<p>Any subroutine that returns an error should set errno. This is easily accessible in Perl for error messages via the $! variable, which expands to the human-readable error string corresponding to the current value of errno.</p>
<dl> 
<dt>$code = AFS::ukernel::uafs_ParseArgs($args)</dt> 
<dd>Call this after <b>uafs_Setup()</b> but before <b>uafs_Run()</b>. $args is a single string of whitespace-separated arguments. The arguments accepted are the same as those accepted by the <b>afsd</b>(8) program, and have the same meaning. <p>The $args string is broken into individual arguments by libcmd, according to the normal shell-like quoting and whitespace rules.</p> <p><b>uafs_ParseArgs()</b> returns 0 on success, and nonzero otherwise.</p> </dd> 
<dt>$fd = AFS::ukernel::uafs_open($path, $flags[, $mode])</dt> 
<dd>Opens $path using open flags $flags. The passed $flags are interpreted just like <b><a href="/docs/linux/man/2-open/">open</a></b>(2)'s flags; symbolic constants can be found in the POSIX module, for example &quot;POSIX::O_RDONLY&quot;. <p>$mode is the mode the specified $path will be created with if you are creating a new file. If it is unspecified, it defaults to 0. If it is specified and the call does not create a new file, it is ignored.</p> <p>Returns a nonnegative file descriptor on success, and -1 on error.</p> </dd> 
<dt>($code, $data) = AFS::ukernel::uafs_read($fd, $len)</dt> 
 
<dt>($code, $data) = AFS::ukernel::uafs_pread($fd, $len, $offset)</dt> 
<dd>Reads at most $len bytes from the file correcponding to the file descriptor $fd. On success, returns $data as the string of data read, and $code as the number of bytes read. On error, returns $data as an empty string, and $code as -1. <p>uafs_pread reads starting from the offset $offset.</p> </dd> 
<dt>($code, @stats) = AFS::ukernel::uafs_stat($path)</dt> 
 
<dt>($code, @stats) = AFS::ukernel::uafs_lstat($path)</dt> 
 
<dt>($code, @stats) = AFS::ukernel::uafs_fstat($fd)</dt> 
<dd><b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)s, <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2)s, or <b><a href="/docs/linux/man/2-fstat/">fstat</a></b>(2)s a file. On success, $code is 0, and @stats is a 13-element list that contains the stat information for the file. The order and meaning of the elements in @stats is the same as those returned by the builtin Perl stat function. On error, $code is nonzero.</dd> 
<dt>($code, $link) = AFS::ukernel::uafs_readlink($path, $len)</dt> 
<dd>Reads the contents of the link in the symlink $path. On success, $code is 0, and the link data is returned in the string $link, which will be at most $len bytes long. On error, $code is nonzero, and $link is the empty string.</dd> 
<dt>($name, $ino, $off, $reclen) = AFS::ukernel::uafs_readdir($dir)</dt> 
<dd>Reads a directory entry from the directory represented by the directory pointer $dir. On success, the returned $name is the name of the file entry, $ino is the inode number, $off is the offset of the entry, and $reclen is the length of the entry name. On error, $name is the empty string, and all other returned values are 0.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Here is a small program to read the first 4096 bytes of /afs/localcell/user/adeason/file, and print them out:</p>

<pre>  use strict;
  use AFS::ukernel;
  use POSIX;
  my $path = &quot;/afs/localcell/user/adeason/afile&quot;;
  my $str;
  my $code;
  my $fd;
  $code = AFS::ukernel::uafs_Setup(&quot;/afs&quot;);
  $code == 0 or die(&quot;uafs_Setup: $!\n&quot;);
  $code = AFS::ukernel::uafs_ParseArgs(&quot;-afsdb -cachedir /tmp/mycache&quot;);
  $code == 0 or die(&quot;uafs_ParseArgs: $!\n&quot;);
  $code = AFS::ukernel::uafs_Run();
  $code == 0 or due(&quot;uafs_Run: $!\n&quot;);
  $fd = AFS::ukernel::uafs_open($path, POSIX::O_RDONLY);
  $fd &gt;=0 or die(&quot;uafs_open: $fname: $!\n&quot;);
  ($code, $str) = AFS::ukernel::uafs_read($fd, 4096);
  $code &gt;= 0 or die(&quot;uafs_read: $!\n&quot;);
  $code = AFS::ukernel::uafs_close($fd);
  $code == 0 or die(&quot;uafs_close: $!\n&quot;);
  print &quot;The first 4096 bytes of $path are:\n$str\n&quot;;
  AFS::ukernel::uafs_Shutdown();
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Sine Nomine Associates &lt;http://www.sinenomine.net/&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>
