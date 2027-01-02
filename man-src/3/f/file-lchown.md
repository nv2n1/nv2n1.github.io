---
title: "File::lchown(3)"
name: "file-lchown"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-lchown/"
description: "\"File::lchown\" – modify attributes of symlinks without dereferencing them"
---

<p>&quot;File::lchown&quot; – modify attributes of symlinks without dereferencing them</p> <h2>SYNOPSIS</h2>
<pre><code>   use File::lchown qw( lchown lutimes );
   lchown $uid, $gid, $linkpath or die "Cannot lchown() - $!";
   lutimes $atime, $mtime, $linkpath or die "Cannot lutimes() - $!";</code></pre><h2>DESCRIPTION</h2>
<p>The regular &quot;chown&quot; system call will dereference a symlink and apply ownership changes to the file at which it points. Some OSes provide system calls that do not dereference a symlink but instead apply their changes directly to the named path, even if that path is a symlink (in much the same way that &quot;lstat&quot; will return attributes of a symlink rather than the file at which it points).</p> <h2>FUNCTIONS</h2> <h3>lchown</h3>
<pre>   $count = lchown $uid, $gid, @paths;
</pre>
<p>Set the new user or group ownership of the specified paths, without dereferencing any symlinks. Passing the value -1 as either the $uid or $gid will leave that attribute unchanged. Returns the number of files successfully changed.</p> <h3>lutimes</h3>
<pre>   $count = lutimes $atime, $mtime, @paths;
</pre>
<p>Set the access and modification times on the specified paths, without dereferencing any symlinks. Passing &quot;undef&quot; as both $atime and $mtime will update the times to the current system time.</p>
<p>Note that for both &quot;lchown&quot; and &quot;lutimes&quot;, if more than one path is given, if later paths succeed after earlier failures, then the value of $! will not be reliable to indicate the nature of the failure. If you wish to use $! to report on failures, make sure only to pass one path at a time.</p>
<p><i>Since version 0.03</i> either time may be given as a fractional value, or as an ARRAY reference containing at least two elements. In the latter case, the &quot;[0]&quot; element should contain the integer seconds and &quot;[1]&quot; the microseconds part of it; in the same style as Time::HiRes.</p> <h2>SEE ALSO</h2>
<ul> <li><a href="/docs/linux/man/2-lchown/">lchown</a>(2) - change ownership of a file</li> <li><a href="/docs/linux/man/2-lutimes/">lutimes</a>(2) - change file timestamps</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
