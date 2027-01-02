---
title: "Test::MockFile::FileHandle(3)"
name: "test-mockfile-filehandle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile-filehandle/"
description: "Test::MockFile::FileHandle – Provides a class for Test::MockFile to tie to on open or sysopen."
---

<p>Test::MockFile::FileHandle – Provides a class for Test::MockFile to tie to on open or sysopen.</p> <h2>VERSION</h2>
<p>Version 0.039</p> <h2>SYNOPSIS</h2>
<p>This is a helper class for Test::MockFile. It leverages data in the Test::MockFile namespace but lives in its own package since it is the class that file handles are tied to when created in Test::MockFile</p><pre><code>    use Test::MockFile::FileHandle;
    tie *{ $_[0] }, 'Test::MockFile::FileHandle', $abs_path, $rw;</code></pre><h2>EXPORT</h2>
<p>No exports are provided by this module.</p> <h2>SUBROUTINES/METHODS</h2> <h3>TIEHANDLE</h3>
<p>Args: ($class, $file, $mode)</p>
<p>Returns a blessed object for Test::MockFile to tie against. There are no error conditions handled here.</p>
<p>One of the object variables tracked here is a pointer to the file contents in %Test::MockFile::files_being_mocked. In order to allow MockFiles to be DESTROYED when they go out of scope, we have to weaken this pointer.</p>
<p>See Test::MockFile for more info.</p> <h3>PRINT</h3>
<p>This method will be triggered every time the tied handle is printed to with the <b>print()</b> or <b>say()</b> functions. Beyond its self reference it also expects the list that was passed to the print function.</p>
<p>In append mode (&quot;&gt;&gt;&quot; or &quot;+&gt;&gt;&quot;), output is always written at the end of the file contents. In other write modes, output is written at the current tell position, overwriting existing bytes. The tell position advances by the number of bytes written.</p>
<p>If the file handle wasn't opened in a write mode, this call will set $! to EBADF and return.</p> <h3>PRINTF</h3>
<p>This method will be triggered every time the tied handle is printed to with the <b>printf()</b> function. Beyond its self reference it also expects the format and list that was passed to the printf function.</p>
<p>Per &quot;printf&quot; in perlfunc, &quot;printf&quot; does <b>not</b> append &quot;$\&quot; (the output record separator), unlike &quot;print&quot;. We therefore write directly via &quot;_write_bytes&quot; instead of delegating to &quot;PRINT&quot;.</p> <h3>WRITE</h3>
<p>This method will be called when the handle is written to via the syswrite function.</p>
<p>Arguments passed are:&quot;( $self, $buf, $len, $offset )&quot;</p>
<p>This is one of the more complicated functions to mimic properly because $len and $offset have to be taken into account. Reviewing how syswrite works reveals there are all sorts of weird corner cases.</p> <h3>READLINE</h3>
<p>This method is called when the handle is read via &lt;HANDLE&gt; or readline HANDLE.</p>
<p>Based on the numeric location we are in the file (tell), we read until the EOF separator ($/) is seen. tell is updated after the line is read. undef is returned if tell is already at EOF.</p> <h3>GETC</h3>
<p>This method will be called when the getc function is called. It reads 1 character out of contents and adds 1 to tell. The character is returned. Returns undef at EOF.</p> <h3>READ</h3>
<p>Arguments passed are:&quot;( $self, $file_handle, $len, $offset )&quot;</p>
<p>This method will be called when the handle is read from via the read or sysread functions. Based on $offset and $len, it's possible to end up with some really weird strings with null bytes in them.</p> <h3>CLOSE</h3>
<p>This method will be called when the handle is closed via the close function. The object is untied and the file contents (weak reference) is removed. Further calls to this object should fail.</p> <h3>UNTIE</h3>
<p>As with the other types of ties, this method will be called when untie happens. It may be appropriate to &quot;auto CLOSE&quot; when this occurs. See The untie Gotcha below.</p>
<p>What's strange about the development of this class is that we were unable to determine how to trigger this call. At the moment, the call is just redirected to CLOSE.</p> <h3>DESTROY</h3>
<p>As with the other types of ties, this method will be called when the tied handle is about to be destroyed. This is useful for debugging and possibly cleaning up.</p>
<p>At the moment, the call is just redirected to CLOSE.</p> <h3>EOF</h3>
<p>This method will be called when the eof function is called. Based on &quot;$self-&gt;{'tell'}&quot;, we determine if we're at EOF.</p> <h3>BINMODE</h3>
<p>Binmode does nothing as whatever format you put the data into the file as is how it will come out. Possibly we could decode the SV if this was done but then we'd have to do it every time contents are altered. Please open a ticket if you want this to do something.</p>
<p>No perldoc documentation &lt;http://perldoc.perl.org/perltie.html#Tying-FileHandles&gt; exists on this method.</p> <h3>OPEN</h3>
<p><b>UNIMPLEMENTED</b>: Open a ticket in github &lt;https://github.com/cpanel/Test-MockFile/issues&gt; if you need this feature.</p>
<p>No perldoc documentation &lt;http://perldoc.perl.org/perltie.html#Tying-FileHandles&gt; exists on this method.</p> <h3>FILENO</h3>
<p><b>UNIMPLEMENTED</b>: Open a ticket in github &lt;https://github.com/cpanel/Test-MockFile/issues&gt; if you need this feature.</p>
<p>No perldoc documentation &lt;http://perldoc.perl.org/perltie.html#Tying-FileHandles&gt; exists on this method.</p> <h3>SEEK</h3>
<p>Arguments passed are:&quot;( $self, $pos, $whence )&quot;</p>
<p>Moves the location of our current tell location.</p>
<p>$whence controls the seek origin:</p>
<dl> 
<dt>0 (SEEK_SET) - seek to $pos from start of file</dt> 
 
<dt>1 (SEEK_CUR) - seek to $pos relative to current position</dt> 
 
<dt>2 (SEEK_END) - seek to $pos relative to end of file</dt> 

</dl>
<p>No perldoc documentation &lt;http://perldoc.perl.org/perltie.html#Tying-FileHandles&gt; exists on this method.</p> <h3>TELL</h3>
<p>Returns the numeric location we are in the file. The &quot;TELL&quot; tells us where we are in the file contents.</p>
<p>No perldoc documentation &lt;http://perldoc.perl.org/perltie.html#Tying-FileHandles&gt; exists on this method.</p>
