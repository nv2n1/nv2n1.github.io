---
title: "fsnotifywatch(1)"
name: "fsnotifywatch"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsnotifywatch/"
description: "inotifywatch, fsnotifywatch – gather filesystem access statistics using inotify or fanotify"
---

<p>inotifywatch, fsnotifywatch – gather filesystem access statistics using inotify or fanotify</p>
 <h2>SYNOPSIS</h2>
<p>inotifywatch [-hvzrPqfIFS] [-e &lt;event&gt; ] [-t &lt;seconds&gt; ] [-a &lt;event&gt; ] [-d &lt;event&gt; ] &lt;file&gt; [ ... ]</p><p>fsnotifywatch [-hvzrPqfIFS] [-e &lt;event&gt; ] [-t &lt;seconds&gt; ] [-a &lt;event&gt; ] [-d &lt;event&gt; ] &lt;file&gt; [ ... ]</p><h2>DESCRIPTION</h2>
<p><b>inotifywatch</b> listens for filesystem events using Linux's <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) interface by default, then outputs a summary count of the events received on each file or directory.</p>
<p><b>fsnotifywatch</b> is similar to <b>inotifywatch</b> but it is using Linux's <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) interface by default. If explicitly specified, it uses the <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) interface.</p>
 <h2>OUTPUT</h2>
<p><b>inotifywatch</b> and <b>fsnotifywatch</b> will output a table on standard out with one column for each type of event and one row for each watched file or directory. The table will show the amount of times each event occurred for each watched file or directory. Output can be sorted by a particular event using the <b>-a</b> or <b>-d</b> options.</p>
<p>Some diagnostic information will be output on standard error.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output some helpful usage information.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Output some extra information on standard error during execution.</dd> 
<dt><b>@&lt;file&gt;</b></dt> 
<dd>When watching a directory tree recursively, exclude the specified file from being watched. The file must be specified with a relative or absolute path according to whether a relative or absolute path is given for watched directories. If a specific path is explicitly both included and excluded, it will always be watched. <p><b>Note:</b> If you need to watch a directory or file whose name starts with @, give the absolute path.</p> </dd> 
<dt><b>--fromfile &lt;file&gt;</b></dt> 
<dd>Read filenames to watch or exclude from a file, one filename per line. If filenames begin with @ they are excluded as described above. If &lt;file&gt; is `-', filenames are read from standard input. Use this option if you need to watch too many files to pass in as command line arguments.</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>Output table rows and columns even if all elements are zero. By default, rows and columns are only output if they contain non-zero elements. Using this option when watching for every event on a lot of files can result in a <i>lot</i> of output!  </dd> 
<dt><b>--exclude &lt;pattern&gt;</b></dt> 
<dd>Do not process any events for the subset of files whose filenames match the specified POSIX regular expression, case sensitive.  </dd> 
<dt><b>--excludei &lt;pattern&gt;</b></dt> 
<dd>Do not process any events for the subset of files whose filenames match the specified POSIX regular expression, case insensitive.  </dd> 
<dt><b>--include &lt;pattern&gt;</b></dt> 
<dd>Process events only for the subset of files whose filenames match the specified POSIX regular expression, case sensitive.  </dd> 
<dt><b>--includei &lt;pattern&gt;</b></dt> 
<dd>Process events only for the subset of files whose filenames match the specified POSIX regular expression, case insensitive.  </dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>Watch all subdirectories of any directories passed as arguments. Watches will be set up recursively to an unlimited depth. Symbolic links are not traversed. If new directories are created within watched directories they will automatically be watched. <p><b>Warning:</b> If you use this option while watching the root directory of a large tree, it may take quite a while until all inotify watches are established, and events will not be received in this time. Also, since one inotify watch will be established per subdirectory, it is possible that the maximum amount of inotify watches per user will be reached. The default maximum is 8192; it can be increased by writing to <b>/proc/sys/fs/inotify/max_user_watches</b>.</p>  </dd> 
<dt><b>-P, --no-dereference</b></dt> 
<dd>Do not follow symlinks.  </dd> 
<dt><b>-t &lt;seconds&gt;, --timeout &lt;seconds&gt;</b></dt> 
<dd>Listen only for the specified amount of seconds. If not specified, inotifywatch will gather statistics until receiving an interrupt signal by (for example) pressing CONTROL-C at the console.  </dd> 
<dt><b>-e &lt;event&gt;, --event &lt;event&gt;</b></dt> 
<dd>Listen for specific event(s) only. The events which can be listened for are listed in the <b>EVENTS</b> section. This option can be specified more than once. If omitted, all events are listened for.  </dd> 
<dt><b>-a &lt;event&gt;, --ascending &lt;event&gt;</b></dt> 
<dd>Sort output ascending by event counts for the specified event. Sortable events include `total' and all the events listed in the <b>EVENTS</b> section except `move' and `close' (you must use `moved_to', `moved_from', `close_write' or `close_nowrite' instead). The default is to sort descending by `total'.  </dd> 
<dt><b>-d &lt;event&gt;, --descending &lt;event&gt;</b></dt> 
<dd>Sort output descending by event counts for the specified event. Sortable events include `total' and all the events listed in the <b>EVENTS</b> section except `move' and `close' (you must use `moved_to', `moved_from', `close_write' or `close_nowrite' instead). The default is to sort descending by `total'.  </dd> 
<dt><b>-I, --inotify</b></dt> 
<dd>Watch using inotify (default for <b>inotifywatch</b>).  </dd> 
<dt><b>-F, --fanotify</b></dt> 
<dd>Watch using fanotify (default for <b>fsnotifywatch</b>). fanotify support for reporting events with inotify compatible information was added in kernel v5.9. With older kernels the command will fail. As of kernel v5.12, fanotify requires admin privileges.  </dd> 
<dt><b>-S, --filesystem</b></dt> 
<dd>Watch entire filesystem of any directories passed as arguments using fanotify.  </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The program executed successfully.</dd> 
<dt><b>1</b></dt> 
<dd>An error occurred in execution of the program.  </dd>
</dl> <h2>EVENTS</h2>
<p>The following events are valid for use with the <b>-e</b> option:</p>

<dl> 
<dt><b>access</b></dt> 
<dd>A watched file or a file within a watched directory was read from.  </dd> 
<dt><b>modify</b></dt> 
<dd>A watched file or a file within a watched directory was written to.  </dd> 
<dt><b>attrib</b></dt> 
<dd>The metadata of a watched file or a file within a watched directory was modified. This includes timestamps, file permissions, extended attributes etc.  </dd> 
<dt><b>close_write</b></dt> 
<dd>A watched file or a file within a watched directory was closed, after being opened in writable mode. This does not necessarily imply the file was written to.  </dd> 
<dt><b>close_nowrite</b></dt> 
<dd>A watched file or a file within a watched directory was closed, after being opened in read-only mode.  </dd> 
<dt><b>close</b></dt> 
<dd>A watched file or a file within a watched directory was closed, regardless of how it was opened. Note that this is actually implemented simply by listening for both <b>close_write</b> and <b>close_nowrite,</b> hence all close events received will be output as one of these, not <b>CLOSE.</b>  </dd> 
<dt><b>open</b></dt> 
<dd>A watched file or a file within a watched directory was opened.  </dd> 
<dt><b>moved_to</b></dt> 
<dd>A file or directory was moved into a watched directory. This event occurs even if the file is simply moved from and to the same directory.  </dd> 
<dt><b>moved_from</b></dt> 
<dd>A file or directory was moved from a watched directory. This event occurs even if the file is simply moved from and to the same directory.  </dd> 
<dt><b>move</b></dt> 
<dd>A file or directory was moved from or to a watched directory. Note that this is actually implemented simply by listening for both <b>moved_to</b> and <b>moved_from,</b> hence all close events received will be output as one or both of these, not <b>MOVE.</b>  </dd> 
<dt><b>move_self</b></dt> 
<dd>A watched file or directory was moved. After this event, the file or directory is no longer being watched.  </dd> 
<dt><b>create</b></dt> 
<dd>A file or directory was created within a watched directory.  </dd> 
<dt><b>delete</b></dt> 
<dd>A file or directory within a watched directory was deleted.  </dd> 
<dt><b>delete_self</b></dt> 
<dd>A watched file or directory was deleted. After this event the file or directory is no longer being watched. Note that this event can occur even if it is not explicitly being listened for.  </dd> 
<dt><b>unmount</b></dt> 
<dd>The filesystem on which a watched file or directory resides was unmounted. After this event the file or directory is no longer being watched. Note that this event can occur even if it is not explicitly being listened to.   </dd>
</dl> <h2>EXAMPLE</h2>
<p>Watching the `~/.beagle' directory for 60 seconds:</p>

<pre>% inotifywatch -v -e access -e modify -t 60 -r ~/.beagle
Establishing watches...
Setting up watch(es) on /home/rohan/.beagle
OK, /home/rohan/.beagle is now being watched.
Total of 302 watches.
Finished establishing watches, now collecting statistics.
Will listen for events for 60 seconds.
total  access  modify  filename
1436   1074    362     /home/rohan/.beagle/Indexes/FileSystemIndex/PrimaryIndex/
1323   1053    270     /home/rohan/.beagle/Indexes/FileSystemIndex/SecondaryIndex/
303    116     187     /home/rohan/.beagle/Indexes/KMailIndex/PrimaryIndex/
261    74      187     /home/rohan/.beagle/TextCache/
206    0       206     /home/rohan/.beagle/Log/
42     0       42      /home/rohan/.beagle/Indexes/FileSystemIndex/Locks/
18     6       12      /home/rohan/.beagle/Indexes/FileSystemIndex/
12     0       12      /home/rohan/.beagle/Indexes/KMailIndex/Locks/
3      0       3       /home/rohan/.beagle/TextCache/54/
3      0       3       /home/rohan/.beagle/TextCache/bc/
3      0       3       /home/rohan/.beagle/TextCache/20/
3      0       3       /home/rohan/.beagle/TextCache/62/
2      2       0       /home/rohan/.beagle/Indexes/KMailIndex/SecondaryIndex/</pre>
 <h2>CAVEATS</h2>
<p>When using inotifywatch, the filename that is outputted is not guaranteed to be up to date after a move because it is the inode that is being monitored. Additionally, none of the observed operations are guaranteed to have been performed on the filename inotifywatch was instructed to monitor in cases when the file is known by several names in the filesystem.</p>
 <h2>BUGS</h2>
<p>There are race conditions in the recursive directory watching code which can cause events to be missed if they occur in a directory immediately after that directory is created. This is probably not fixable.</p>
<p>It is assumed the inotify event queue will never overflow.</p>
 <h2>AUTHORS</h2>
<p>inotifywatch was started by Rohan McGovern, and is currently maintained by Eric Curtin and Radu Voicilas. https://www.openhub.net/p/inotify-tools/contributors/summary gives you a more complete list of contributors.</p>
<p>inotifywatch is part of inotify-tools. The inotify-tools website is located at: <i>https://github.com/inotify-tools/inotify-tools/wiki</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-inotifywait/">inotifywait</a></b>(1), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
