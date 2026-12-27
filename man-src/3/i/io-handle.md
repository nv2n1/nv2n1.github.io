---
title: "IO::Handle(3)"
name: "io-handle"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-handle/"
description: "IO::Handle – supply object methods for I/O handles"
---

<p>IO::Handle – supply object methods for I/O handles</p> <h2>SYNOPSIS</h2>
<pre><code>    use IO::Handle;
    my $io = IO::Handle-&gt;new();
    if ($io-&gt;fdopen(fileno(STDIN),"r")) {
        print $io-&gt;getline;
        $io-&gt;close;
    }
    my $io = IO::Handle-&gt;new();
    if ($io-&gt;fdopen(fileno(STDOUT),"w")) {
        $io-&gt;print("Some text\n");
    }
    # setvbuf is not available by default on Perls 5.8.0 and later.
    use IO::Handle '_IOLBF';
    $io-&gt;setvbuf(my $buffer_var, _IOLBF, 1024);
    undef $io;       # automatically closes the file if it's open
    autoflush STDOUT 1;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;IO::Handle&quot; is the base class for all other IO handle classes. It is not intended that objects of &quot;IO::Handle&quot; would be created directly, but instead &quot;IO::Handle&quot; is inherited from by several other classes in the IO hierarchy.</p>
<p>If you are reading this documentation, looking for a replacement for the &quot;FileHandle&quot; package, then I suggest you read the documentation for &quot;IO::File&quot; too.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ()</dt> 
<dd>Creates a new &quot;IO::Handle&quot; object.</dd> 
<dt>new_from_fd ( FD, MODE )</dt> 
<dd>Creates an &quot;IO::Handle&quot; like &quot;new&quot; does. It requires two parameters, which are passed to the method &quot;fdopen&quot;; if the fdopen fails, the object is destroyed. Otherwise, it is returned to the caller.</dd>
</dl> <h2>METHODS</h2>
<p>See perlfunc for complete descriptions of each of the following supported &quot;IO::Handle&quot; methods, which are just front ends for the corresponding built-in functions:</p>

<pre>    $io-&gt;close
    $io-&gt;eof
    $io-&gt;fcntl( FUNCTION, SCALAR )
    $io-&gt;fileno
    $io-&gt;format_write( [FORMAT_NAME] )
    $io-&gt;getc
    $io-&gt;ioctl( FUNCTION, SCALAR )
    $io-&gt;read ( BUF, LEN, [OFFSET] )
    $io-&gt;print ( ARGS )
    $io-&gt;printf ( FMT, [ARGS] )
    $io-&gt;say ( ARGS )
    $io-&gt;stat
    $io-&gt;sysread ( BUF, LEN, [OFFSET] )
    $io-&gt;syswrite ( BUF, [LEN, [OFFSET]] )
    $io-&gt;truncate ( LEN )
</pre>
<p>See perlvar for complete descriptions of each of the following supported &quot;IO::Handle&quot; methods. All of them return the previous value of the attribute and takes an optional single argument that when given will set the value. If no argument is given the previous value is unchanged (except for $io-&gt;autoflush will actually turn ON autoflush by default).</p>

<pre>    $io-&gt;autoflush ( [BOOL] )                         $|
    $io-&gt;format_page_number( [NUM] )                  $%
    $io-&gt;format_lines_per_page( [NUM] )               $=
    $io-&gt;format_lines_left( [NUM] )                   $-
    $io-&gt;format_name( [STR] )                         $~
    $io-&gt;format_top_name( [STR] )                     $^
    $io-&gt;input_line_number( [NUM])                    $.
</pre>
<p>The following methods are not supported on a per-filehandle basis.</p>

<pre>    IO::Handle-&gt;format_line_break_characters( [STR] ) $:
    IO::Handle-&gt;format_formfeed( [STR])               $^L
    IO::Handle-&gt;output_field_separator( [STR] )       $,
    IO::Handle-&gt;output_record_separator( [STR] )      $\
    IO::Handle-&gt;input_record_separator( [STR] )       $/
</pre>
<p>Furthermore, for doing normal I/O you might need these:</p>
<dl> 
<dt>$io-&gt;fdopen ( FD, MODE )</dt> 
<dd>&quot;fdopen&quot; is like an ordinary &quot;open&quot; except that its first parameter is not a filename but rather a file handle name, an IO::Handle object, or a file descriptor number. (For the documentation of the &quot;open&quot; method, see IO::File.)</dd> 
<dt>$io-&gt;opened</dt> 
<dd>Returns true if the object is currently a valid file descriptor, false otherwise.</dd> 
<dt>$io-&gt;getline</dt> 
<dd>This works like &lt;$io&gt; described in &quot;I/O Operators&quot; in perlop except that it's more readable and can be safely called in a list context but still returns just one line. If used as the conditional within a &quot;while&quot; or C-style &quot;for&quot; loop, however, you will need to emulate the functionality of &lt;$io&gt; with &quot;defined($_ = $io-&gt;getline)&quot;.</dd> 
<dt>$io-&gt;getlines</dt> 
<dd>This works like &lt;$io&gt; when called in a list context to read all the remaining lines in a file, except that it's more readable. It will also <b>croak()</b> if accidentally called in a scalar context.</dd> 
<dt>$io-&gt;ungetc ( ORD )</dt> 
<dd>Pushes a character with the given ordinal value back onto the given handle's input stream. Only one character of pushback per handle is guaranteed.</dd> 
<dt>$io-&gt;write ( BUF, LEN [, OFFSET ] )</dt> 
<dd>This &quot;write&quot; is somewhat like &quot;write&quot; found in C, in that it is the opposite of read. The wrapper for the perl &quot;write&quot; function is called &quot;format_write&quot;. However, whilst the C &quot;write&quot; function returns the number of bytes written, this &quot;write&quot; function simply returns true if successful (like &quot;print&quot;). A more C-like &quot;write&quot; is &quot;syswrite&quot; (see above).</dd> 
<dt>$io-&gt;error</dt> 
<dd>Returns a true value if the given handle has experienced any errors since it was opened or since the last call to &quot;clearerr&quot;, or if the handle is invalid. It only returns false for a valid handle with no outstanding errors.</dd> 
<dt>$io-&gt;clearerr</dt> 
<dd>Clear the given handle's error indicator. Returns -1 if the handle is invalid, 0 otherwise.</dd> 
<dt>$io-&gt;sync</dt> 
<dd>&quot;sync&quot; synchronizes a file's in-memory state with that on the physical medium. &quot;sync&quot; does not operate at the perlio api level, but operates on the file descriptor (similar to sysread, sysseek and systell). This means that any data held at the perlio api level will not be synchronized. To synchronize data that is buffered at the perlio api level you must use the flush method. &quot;sync&quot; is not implemented on all platforms. Returns &quot;0 but true&quot; on success, &quot;undef&quot; on error, &quot;undef&quot; for an invalid handle. See <b><a href="/docs/linux/man/3-fsync/">fsync</a></b>(3c).</dd> 
<dt>$io-&gt;flush</dt> 
<dd>&quot;flush&quot; causes perl to flush any buffered data at the perlio api level. Any unread data in the buffer will be discarded, and any unwritten data will be written to the underlying file descriptor. Returns &quot;0 but true&quot; on success, &quot;undef&quot; on error.</dd> 
<dt>$io-&gt;printflush ( ARGS )</dt> 
<dd>Turns on autoflush, print ARGS and then restores the autoflush status of the &quot;IO::Handle&quot; object. Returns the return value from print.</dd> 
<dt>$io-&gt;blocking ( [ BOOL ] )</dt> 
<dd>If called with an argument &quot;blocking&quot; will turn on non-blocking IO if &quot;BOOL&quot; is false, and turn it off if &quot;BOOL&quot; is true. <p>&quot;blocking&quot; will return the value of the previous setting, or the current setting if &quot;BOOL&quot; is not given.</p> <p>If an error occurs &quot;blocking&quot; will return undef and $! will be set.</p> </dd> 
<dt>binmode( [LAYER] )</dt> 
<dd>&quot;binmode&quot; sets &quot;binmode&quot; on the underlying &quot;IO&quot; object, as documented in &quot;perldoc -f binmode&quot;. <p>&quot;binmode&quot; accepts one optional parameter, which is the layer to be passed on to the &quot;binmode&quot; call.</p> </dd>
</dl>
<p>If the C functions <b>setbuf()</b> and/or <b>setvbuf()</b> are available, then &quot;IO::Handle::setbuf&quot; and &quot;IO::Handle::setvbuf&quot; set the buffering policy for an IO::Handle. The calling sequences for the Perl functions are the same as their C counterparts--including the constants &quot;_IOFBF&quot;, &quot;_IOLBF&quot;, and &quot;_IONBF&quot; for <b>setvbuf()</b>--except that the buffer parameter specifies a scalar variable to use as a buffer. You should only change the buffer before any I/O, or immediately after calling flush.</p>
<p>WARNING: The <b>IO::Handle::setvbuf()</b> is not available by default on Perls 5.8.0 and later because <b>setvbuf()</b> is rather specific to using the stdio library, while Perl prefers the new perlio subsystem instead.</p>
<p>WARNING: A variable used as a buffer by &quot;setbuf&quot; or &quot;setvbuf&quot; <b>must not</b> <b>be modified</b> in any way until the IO::Handle is closed or &quot;setbuf&quot; or &quot;setvbuf&quot; is called again, or memory corruption may result! Remember that the order of global destruction is undefined, so even if your buffer variable remains in scope until program termination, it may be undefined before the file IO::Handle is closed. Note that you need to import the constants &quot;_IOFBF&quot;, &quot;_IOLBF&quot;, and &quot;_IONBF&quot; explicitly. Like C, setbuf returns nothing. setvbuf returns &quot;0 but true&quot;, on success, &quot;undef&quot; on failure.</p>
<p>Lastly, there is a special method for working under <b>-T</b> and setuid/gid scripts:</p>
<dl> 
<dt>$io-&gt;untaint</dt> 
<dd>Marks the object as taint-clean, and as such data read from it will also be considered taint-clean. Note that this is a very trusting action to take, and appropriate consideration for the data source and potential vulnerability should be kept in mind. Returns 0 on success, -1 if setting the taint-clean flag failed. (eg invalid handle)</dd>
</dl> <h2>NOTE</h2>
<p>An &quot;IO::Handle&quot; object is a reference to a symbol/GLOB reference (see the Symbol package). Some modules that inherit from &quot;IO::Handle&quot; may want to keep object related variables in the hash table part of the GLOB. In an attempt to prevent modules trampling on each other I propose the that any such module should prefix its variables with its own name separated by _'s. For example the IO::Socket module keeps a &quot;timeout&quot; variable in 'io_socket_timeout'.</p> <h2>SEE ALSO</h2>
<p>perlfunc, &quot;I/O Operators&quot; in perlop, IO::File</p> <h2>BUGS</h2>
<p>Due to backwards compatibility, all filehandles resemble objects of class &quot;IO::Handle&quot;, or actually classes derived from that class. They actually aren't. Which means you can't derive your own class from &quot;IO::Handle&quot; and inherit those methods.</p> <h2>HISTORY</h2>
<p>Derived from FileHandle.pm by Graham Barr &lt;<i>gbarr@pobox.com</i>&gt;</p>
