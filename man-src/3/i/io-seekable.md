---
title: "IO::Seekable(3)"
name: "io-seekable"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-seekable/"
description: "IO::Seekable – supply seek based methods for I/O objects"
---

<p>IO::Seekable – supply seek based methods for I/O objects</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Seekable;
    package IO::Something;
    @ISA = qw(IO::Seekable);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Seekable&quot; does not have a constructor of its own as it is intended to be inherited by other &quot;IO::Handle&quot; based objects. It provides methods which allow seeking of the file descriptors.</p>
<dl> 
<dt>$io-&gt;getpos</dt> 
<dd>Returns an opaque value that represents the current position of the IO::File, or &quot;undef&quot; if this is not possible (eg an unseekable stream such as a terminal, pipe or socket). If the <b>fgetpos()</b> function is available in your C library it is used to implements getpos, else perl emulates getpos using C's <b>ftell()</b> function.</dd> 
<dt>$io-&gt;setpos</dt> 
<dd>Uses the value of a previous getpos call to return to a previously visited position. Returns &quot;0 but true&quot; on success, &quot;undef&quot; on failure.</dd>
</dl>
<p>See perlfunc for complete descriptions of each of the following supported &quot;IO::Seekable&quot; methods, which are just front ends for the corresponding built-in functions:</p>
<dl> 
<dt>$io-&gt;seek ( POS, WHENCE )</dt> 
<dd>Seek the IO::File to position POS, relative to WHENCE:</dd>
</dl> <dl> 
<dt>WHENCE=0 (SEEK_SET)</dt> 
<dd>POS is absolute position. (Seek relative to the start of the file)</dd> 
<dt>WHENCE=1 (SEEK_CUR)</dt> 
<dd>POS is an offset from the current position. (Seek relative to current)</dd> 
<dt>WHENCE=2 (SEEK_END)</dt> 
<dd>POS is an offset from the end of the file. (Seek relative to end)</dd>
</dl> <p>The SEEK_* constants can be imported from the &quot;Fcntl&quot; module if you don't wish to use the numbers 0 1 or 2 in your code.</p>
<p>Returns 1 upon success, 0 otherwise.</p> <dl> 
<dt>$io-&gt;sysseek( POS, WHENCE )</dt> 
<dd>Similar to $io-&gt;seek, but sets the IO::File's position using the system call <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) directly, so will confuse most perl IO operators except sysread and syswrite (see perlfunc for full details) <p>Returns the new position, or &quot;undef&quot; on failure. A position of zero is returned as the string &quot;0 but true&quot;</p> </dd> 
<dt>$io-&gt;tell</dt> 
<dd>Returns the IO::File's current position, or -1 on error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>perlfunc, &quot;I/O Operators&quot; in perlop, IO::Handle IO::File</p> <h2>HISTORY</h2>
<p>Derived from FileHandle.pm by Graham Barr &lt;gbarr@pobox.com&gt;</p>
