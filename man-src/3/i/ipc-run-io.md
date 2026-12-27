---
title: "IPC::Run::IO(3)"
name: "ipc-run-io"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run-io/"
description: "IPC::Run::IO – I/O channels for IPC::Run."
---

<p>IPC::Run::IO -- I/O channels for IPC::Run.</p> <h2>SYNOPSIS</h2>
<p>NOT IMPLEMENTED YET ON Win32! Win32 does not allow select() on normal file descriptors; IPC::RUN::IO needs to use IPC::Run::Win32Helper to do this.</p><pre><code>   use IPC::Run qw( io );
   ## The sense of '&gt;' and '&lt;' is opposite of perl's open(),
   ## but agrees with IPC::Run.
   $io = io( "filename", '&gt;',  \$recv );
   $io = io( "filename", 'r',  \$recv );
   ## Append to $recv:
   $io = io( "filename", '&gt;&gt;', \$recv );
   $io = io( "filename", 'ra', \$recv );
   $io = io( "filename", '&lt;',  \$send );
   $io = io( "filename", 'w',  \$send );
   $io = io( "filename", '&lt;&lt;', \$send );
   $io = io( "filename", 'wa', \$send );
   ## Handles / IO objects that the caller opens:
   $io = io( \*HANDLE,   '&lt;',  \$send );
   $f = IO::Handle-&gt;new( ... ); # Any subclass of IO::Handle
   $io = io( $f, '&lt;', \$send );
   require IPC::Run::IO;
   $io = IPC::Run::IO-&gt;new( ... );
   ## Then run(), harness(), or start():
   run $io, ...;
   ## You can, of course, use io() or IPC::Run::IO-&gt;new() as an
   ## argument to run(), harness, or start():
   run io( ... );</code></pre><h2>DESCRIPTION</h2>
<p>This class and module allows filehandles and filenames to be harnessed for I/O when used IPC::Run, independent of anything else IPC::Run is doing (except that errors &amp; exceptions can affect all things that IPC::Run is doing).</p> <h2>SUBCLASSING</h2>
<p>INCOMPATIBLE CHANGE: due to the awkwardness introduced in ripping pseudohashes out of Perl, this class <i>no longer</i> uses the fields pragma.</p> <h2>SUBROUTINES</h2>
<dl> 
<dt>new</dt> 
<dd>I think it takes &gt;&gt; or &lt;&lt; along with some other data. <p>TODO: Needs more thorough documentation. Patches welcome.</p> </dd> 
<dt>filename</dt> 
<dd>Gets/sets the filename. Returns the value after the name change, if any.</dd> 
<dt>init</dt> 
<dd>Does initialization required before this can be run. This includes <b>open()</b>ing the file, if necessary, and clearing the destination scalar if necessary.</dd> 
<dt>open</dt> 
<dd>If a filename was passed in, opens it. Determines if the handle is open via <b>fileno()</b>. Throws an exception on error.</dd> 
<dt>open_pipe</dt> 
<dd>If this is a redirection IO object, this opens the pipe in a platform independent manner.</dd> 
<dt>close</dt> 
<dd>Closes the handle. Throws an exception on failure.</dd> 
<dt>fileno</dt> 
<dd>Returns the fileno of the handle. Throws an exception on failure.</dd> 
<dt>mode</dt> 
<dd>Returns the operator in terms of 'r', 'w', and 'a'. There is a state 'ra', unlike Perl's <b>open()</b>, which indicates that data read from the handle or file will be appended to the output if the output is a scalar. This is only meaningful if the output is a scalar, it has no effect if the output is a subroutine. <p>The redirection operators can be a little confusing, so here's a reference table:</p>  <pre>   &gt;      r      Read from handle in to process
   &lt;      w      Write from process out to handle
   &gt;&gt;     ra     Read from handle in to process, appending it to existing
                 data if the destination is a scalar.
   &lt;&lt;     wa     Write from process out to handle, appending to existing
                 data if IPC::Run::IO opened a named file.
    </pre> </dd> 
<dt>op</dt> 
<dd>Returns the operation: '&lt;', '&gt;', '&lt;&lt;', '&gt;&gt;'. See &quot;mode&quot; if you want to spell these 'r', 'w', etc.</dd> 
<dt>binmode</dt> 
<dd>Sets/gets whether this pipe is in binmode or not. No effect off of Win32 OSs, of course, and on Win32, no effect after the harness is <b>start()</b>ed.</dd> 
<dt>dir</dt> 
<dd>Returns the first character of $self-&gt;op. This is either &quot;&lt;&quot; or &quot;&gt;&quot;.</dd> 
<dt>poll</dt> 
<dd>TODO: Needs confirmation that this is correct. Was previously undocumented. <p>I believe this is polling the IO for new input and then returns undef if there will never be any more input, 0 if there is none now, but there might be in the future, and TRUE if more input was gotten.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>TODO</h2>
<p>Implement bidirectionality.</p>
