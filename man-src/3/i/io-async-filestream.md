---
title: "IO::Async::FileStream(3)"
name: "io-async-filestream"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-filestream/"
description: "\"IO::Async::FileStream\" – read the tail of a file"
---

<p>&quot;IO::Async::FileStream&quot; – read the tail of a file</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::FileStream;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   open my $logh, "&lt;", "var/logs/daemon.log" or
      die "Cannot open logfile - $!";
   my $filestream = IO::Async::FileStream-&gt;new(
      read_handle =&gt; $logh,
      on_initial =&gt; sub {
         my ( $self ) = @_;
         $self-&gt;seek_to_last( "\n" );
      },
      on_read =&gt; sub {
         my ( $self, $buffref ) = @_;
         while( $$buffref =~ s/^(.*\n)// ) {
            print "Received a line $1";
         }
         return 0;
      },
   );
   $loop-&gt;add( $filestream );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Stream allows reading the end of a regular file which is being appended to by some other process. It invokes the &quot;on_read&quot; event when more data has been added to the file.</p>
<p>This class provides an API identical to IO::Async::Stream when given a &quot;read_handle&quot;; it should be treated similarly. In particular, it can be given an &quot;on_read&quot; handler, or subclassed to provide an &quot;on_read&quot; method, or even used as the &quot;transport&quot; for an IO::Async::Protocol::Stream object.</p>
<p>It will not support writing.</p>
<p>To watch a file, directory, or other filesystem entity for updates of other properties, such as &quot;mtime&quot;, see also IO::Async::File.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters.</p>
<p>Because this is a subclass of IO::Async::Stream in read-only mode, all the events supported by &quot;Stream&quot; relating to the read handle are supported here. This is not a full list; see also the documentation relating to IO::Async::Stream.</p> <h3>$ret = on_read \$buffer, $eof</h3>
<p>Invoked when more data is available in the internal receiving buffer.</p>
<p>Note that $eof only indicates that all the data currently available in the file has now been read; in contrast to a regular IO::Async::Stream, this object will not stop watching after this condition. Instead, it will continue watching the file for updates.</p> <h3>on_truncated</h3>
<p>Invoked when the file size shrinks. If this happens, it is presumed that the file content has been replaced. Reading will then commence from the start of the file.</p> <h3>on_initial $size</h3>
<p>Invoked the first time the file is looked at. It is passed the initial size of the file. The code implementing this method can use the &quot;seek&quot; or &quot;seek_to_last&quot; methods to set the initial read position in the file to skip over some initial content.</p>
<p>This method may be useful to skip initial content in the file, if the object should only respond to new content added after it was created.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;, in addition to the parameters relating to reading supported by IO::Async::Stream.</p> <h3>filename =&gt; STRING</h3>
<p>Optional. If supplied, watches the named file rather than the filehandle given in &quot;read_handle&quot;. The file will be opened by the constructor, and then watched for renames. If the file is renamed, the new filename is opened and tracked similarly after closing the previous file.</p> <h3>interval =&gt; NUM</h3>
<p>Optional. The interval in seconds to poll the filehandle using <a href="/docs/linux/man/2-stat/">stat</a>(2) looking for size changes. A default of 2 seconds will be applied if not defined.</p> <h2>METHODS</h2> <h3>seek</h3>
<pre>   $filestream-&gt;seek( $offset, $whence );
</pre>
<p>Callable only during the &quot;on_initial&quot; event. Moves the read position in the filehandle to the given offset. $whence is interpreted as for &quot;sysseek&quot;, should be either &quot;SEEK_SET&quot;, &quot;SEEK_CUR&quot; or &quot;SEEK_END&quot;. Will be set to &quot;SEEK_SET&quot; if not provided.</p>
<p>Normally this would be used to seek to the end of the file, for example</p>

<pre>   on_initial =&gt; sub {
      my ( $self, $filesize ) = @_;
      $self-&gt;seek( $filesize );
   }
</pre> <h3>seek_to_last</h3>
<pre>   $success = $filestream-&gt;seek_to_last( $str_pattern, %opts );
</pre>
<p>Callable only during the &quot;on_initial&quot; event. Attempts to move the read position in the filehandle to just after the last occurrence of a given match. $str_pattern may be a literal string or regexp pattern.</p>
<p>Returns a true value if the seek was successful, or false if not. Takes the following named arguments:</p>
<dl> 
<dt>blocksize =&gt; INT</dt> 
<dd>Optional. Read the file in blocks of this size. Will take a default of 8KiB if not defined.</dd> 
<dt>horizon =&gt; INT</dt> 
<dd>Optional. Give up looking for a match after this number of bytes. Will take a default value of 4 times the blocksize if not defined. <p>To force it to always search through the entire file contents, set this explicitly to 0.</p> </dd>
</dl>
<p>Because regular file reading happens synchronously, this entire method operates entirely synchronously. If the file is very large, it may take a while to read back through the entire contents. While this is happening no other events can be invoked in the process.</p>
<p>When looking for a string or regexp match, this method appends the previously-read buffer to each block read from the file, in case a match becomes split across two reads. If &quot;blocksize&quot; is reduced to a very small value, take care to ensure it isn't so small that a match may not be noticed.</p>
<p>This is most likely useful for seeking after the last complete line in a line-based log file, to commence reading from the end, while still managing to capture any partial content that isn't yet a complete line.</p>

<pre>   on_initial =&gt; sub {
      my $self = shift;
      $self-&gt;seek_to_last( &quot;\n&quot; );
   }
</pre> <h2>TODO</h2>
<ul> <li>Move the actual file update watching code into IO::Async::Loop, possibly as a new watch/unwatch method pair &quot;watch_file&quot;.</li> <li>Consider if a construction-time parameter of &quot;seek_to_end&quot; or &quot;seek_to_last&quot; might be neater than a small code block in &quot;on_initial&quot;, if that turns out to be the only or most common form of use.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
