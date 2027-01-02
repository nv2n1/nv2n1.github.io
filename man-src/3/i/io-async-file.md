---
title: "IO::Async::File(3)"
name: "io-async-file"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-file/"
description: "\"IO::Async::File\" – watch a file for changes"
---

<p>&quot;IO::Async::File&quot; – watch a file for changes</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::File;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $file = IO::Async::File-&gt;new(
      filename =&gt; "config.ini",
      on_mtime_changed =&gt; sub {
         my ( $self ) = @_;
         print STDERR "Config file has changed\n";
         reload_config( $self-&gt;handle );
      }
   );
   $loop-&gt;add( $file );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier watches an open filehandle or named filesystem entity for changes in its stat() fields. It invokes various events when the values of these fields change. It is most often used to watch a file for size changes; for this task see also IO::Async::FileStream.</p>
<p>While called &quot;File&quot;, it is not required that the watched filehandle be a regular file. It is possible to watch anything that <a href="/docs/linux/man/2-stat/">stat</a>(2) may be called on, such as directories or other filesystem entities.</p>
<p><i>Since version 0.805</i> a named file does not necessarily need to exist. If it is not present, all its stat() fields are treated as undefined; events will be invoked when it becomes present or is removed, in addition to any changes.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters.</p> <h3>on_dev_changed $new_dev, $old_dev</h3> <h3>on_ino_changed $new_ino, $old_ino</h3> <h3>...</h3> <h3>on_ctime_changed $new_ctime, $old_ctime</h3>
<p>Invoked when each of the individual stat() fields have changed. All the stat() fields are supported apart from &quot;blocks&quot; and &quot;blksize&quot;. Each is passed the new and old values of the field. Either field may be &quot;undef&quot; if the file did not or currently does not exist.</p> <h3>on_devino_changed $new_stat, $old_stat</h3>
<p>Invoked when either of the &quot;dev&quot; or &quot;ino&quot; fields have changed. It is passed two File::stat instances containing the complete old and new stat() fields. This can be used to observe when a named file is renamed; it will not be observed to happen on opened filehandles.</p> <h3>on_stat_changed $new_stat, $old_stat</h3>
<p>Invoked when any of the stat() fields have changed. It is passed two File::stat instances containing the old and new stat() fields. Either value may be &quot;undef&quot; if the file did not or currently does not exist.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;.</p> <h3>handle =&gt; IO</h3>
<p>The opened filehandle to watch for stat() changes if &quot;filename&quot; is not supplied.</p> <h3>filename =&gt; STRING</h3>
<p>Optional. If supplied, watches the named file rather than the filehandle given in &quot;handle&quot;. The file will be opened for reading and then watched for renames. If the file is renamed, the new filename is opened and tracked similarly after closing the previous file.</p> <h3>interval =&gt; NUM</h3>
<p>Optional. The interval in seconds to poll the filehandle using <a href="/docs/linux/man/2-stat/">stat</a>(2) looking for size changes. A default of 2 seconds will be applied if not defined.</p> <h2>METHODS</h2> <h3>handle</h3>
<pre>   $handle = $file-&gt;handle;
</pre>
<p>Returns the filehandle currently associated with the instance; either the one passed to the &quot;handle&quot; parameter, or opened from the &quot;filename&quot; parameter.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
