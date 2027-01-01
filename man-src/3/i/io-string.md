---
title: "IO::String(3)"
name: "io-string"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-string/"
description: "IO::String – Emulate file interface for in-core strings"
---

<p>IO::String – Emulate file interface for in-core strings</p> <h2>SYNOPSIS</h2>
<pre><code> use IO::String;
 $io = IO::String-&gt;new;
 $io = IO::String-&gt;new($var);
 tie *IO, 'IO::String';
 # read data
 &lt;$io&gt;;
 $io-&gt;getline;
 read($io, $buf, 100);
 # write data
 print $io "string\n";
 $io-&gt;print(@data);
 syswrite($io, $buf, 100);
 select $io;
 printf "Some text %s\n", $str;
 # seek
 $pos = $io-&gt;getpos;
 $io-&gt;setpos(0);        # rewind
 $io-&gt;seek(-30, -1);
 seek($io, 0, 0);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;IO::String&quot; module provides the &quot;IO::File&quot; interface for in-core strings. An &quot;IO::String&quot; object can be attached to a string, and makes it possible to use the normal file operations for reading or writing data, as well as for seeking to various locations of the string. This is useful when you want to use a library module that only provides an interface to file handles on data that you have in a string variable.</p>
<p>Note that perl-5.8 and better has built-in support for &quot;in memory&quot; files, which are set up by passing a reference instead of a filename to the <b>open()</b> call. The reason for using this module is that it makes the code backwards compatible with older versions of Perl.</p>
<p>The &quot;IO::String&quot; module provides an interface compatible with &quot;IO::File&quot; as distributed with <i>IO-1.20</i>, but the following methods are not available: new_from_fd, fdopen, format_write, format_page_number, format_lines_per_page, format_lines_left, format_name, format_top_name.</p>
<p>The following methods are specific to the &quot;IO::String&quot; class:</p>
<dl> 
<dt>$io = IO::String-&gt;new</dt> 
 
<dt>$io = IO::String-&gt;new( $string )</dt> 
<dd>The constructor returns a newly-created &quot;IO::String&quot; object. It takes an optional argument, which is the string to read from or write into. If no $string argument is given, then an internal buffer (initially empty) is allocated. <p>The &quot;IO::String&quot; object returned is tied to itself. This means that you can use most Perl I/O built-ins on it too: readline, &lt;&gt;, getc, print, printf, syswrite, sysread, close.</p> </dd> 
<dt>$io-&gt;open</dt> 
 
<dt>$io-&gt;open( $string )</dt> 
<dd>Attaches an existing IO::String object to some other $string, or allocates a new internal buffer (if no argument is given). The position is reset to 0.</dd> 
<dt>$io-&gt;string_ref</dt> 
<dd>Returns a reference to the string that is attached to the &quot;IO::String&quot; object. Most useful when you let the &quot;IO::String&quot; create an internal buffer to write into.</dd> 
<dt>$io-&gt;pad</dt> 
 
<dt>$io-&gt;pad( $char )</dt> 
<dd>Specifies the padding to use if the string is extended by either the <b>seek()</b> or <b>truncate()</b> methods. It is a single character and defaults to &quot;\0&quot;.</dd> 
<dt>$io-&gt;pos</dt> 
 
<dt>$io-&gt;pos( $newpos )</dt> 
<dd>Yet another interface for reading and setting the current read/write position within the string (the normal getpos/setpos/tell/seek methods are also available). The <b>pos()</b> method always returns the old position, and if you pass it an argument it sets the new position. <p>There is (deliberately) a difference between the <b>setpos()</b> and <b>seek()</b> methods in that <b>seek()</b> extends the string (with the specified padding) if you go to a location past the end, whereas <b>setpos()</b> just snaps back to the end. If <b>truncate()</b> is used to extend the string, then it works as <b>seek()</b>.</p> </dd>
</dl> <h2>BUGS</h2>
<p>In Perl versions &lt; 5.6, the TIEHANDLE interface was incomplete. If you use such a Perl, then <b>seek()</b>, <b>tell()</b>, <b>eof()</b>, <b>fileno()</b>, <b>binmode()</b> will not do anything on an &quot;IO::String&quot; handle. See perltie for details.</p> <h2>SEE ALSO</h2>
<p>IO::File, IO::Stringy, &quot;open&quot; in perlfunc</p> <h2>COPYRIGHT</h2>
<p>Copyright 1998-2005 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
