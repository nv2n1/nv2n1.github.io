---
title: "fsnotifywait(1)"
name: "fsnotifywait"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsnotifywait/"
description: "inotifywait, fsnotifywait – wait for changes to files using inotify or fanotify"
---

<p>inotifywait, fsnotifywait – wait for changes to files using inotify or fanotify</p>
 <h2>SYNOPSIS</h2>
<p>inotifywait [-hcmrPqIFS] [-e &lt;event&gt; ] [-t &lt;seconds&gt; ] [--format &lt;fmt&gt; ] [--timefmt &lt;fmt&gt; ] &lt;file&gt; [ ... ]</p><p>fsnotifywait [-hcmrPqIFS] [-e &lt;event&gt; ] [-t &lt;seconds&gt; ] [--format &lt;fmt&gt; ] [--timefmt &lt;fmt&gt; ] &lt;file&gt; [ ... ]</p><h2>DESCRIPTION</h2>
<p><b>inotifywait</b> efficiently waits for changes to files using Linux's <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) interface by default. It is suitable for waiting for changes to files from shell scripts. It can either exit once an event occurs, or continually execute and output events as they occur.</p>
<p><b>fsnotifywait</b> is similar to <b>inotifywait</b> but it is using Linux's <b><a href="/docs/linux/man/7-fanotify/">fanotify</a></b>(7) interface by default. If explicitly specified, it uses the <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7) interface.</p>
 <h2>OUTPUT</h2>
<p><b>inotifywait</b> and <b>fsnotifywait</b> will output diagnostic information on standard error and event information on standard output. The event output can be configured, but by default it consists of lines of the following form:</p>
<p><b>watched_filename EVENT_NAMES event_filename</b></p>

<dl> 
<dt><b>watched_filename</b></dt> 
<dd>is the name of the file on which the event occurred. If the file is a directory, a trailing slash is output.</dd> 
<dt><b>EVENT_NAMES</b></dt> 
<dd>are the names of the inotify events which occurred, separated by commas.</dd> 
<dt><b>event_filename</b></dt> 
<dd>is output only when the event occurred on a directory, and in this case the name of the file within the directory which caused this event is output. <p>By default, any special characters in filenames are not escaped in any way. This can make the output of inotifywait difficult to parse in awk scripts or similar. The <b>--csv</b> and <b>--format</b> options will be helpful in this case.</p>  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output some helpful usage information.</dd> 
<dt><b>@&lt;file&gt;</b></dt> 
<dd>When watching a directory tree recursively, exclude the specified file from being watched. The file must be specified with a relative or absolute path according to whether a relative or absolute path is given for watched directories. If a specific path is explicitly both included and excluded, it will always be watched. <p><b>Note:</b> If you need to watch a directory or file whose name starts with @, give the absolute path.</p> </dd> 
<dt><b>--fromfile &lt;file&gt;</b></dt> 
<dd>Read filenames to watch or exclude from a file, one filename per line. If filenames begin with @ they are excluded as described above. If &lt;file&gt; is `-', filenames are read from standard input. Use this option if you need to watch too many files to pass in as command line arguments.</dd> 
<dt><b>-m, --monitor</b></dt> 
<dd>Instead of exiting after receiving a single event, execute indefinitely. The default behaviour is to exit after the first event occurs.</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Same as --monitor, except run in the background logging events to a file that must be specified by --outfile. Implies --syslog.</dd> 
<dt><b>-o, --outfile &lt;file&gt;</b></dt> 
<dd>Output events to &lt;file&gt; rather than stdout.</dd> 
<dt><b>-s, --syslog</b></dt> 
<dd>Output errors to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) system log module rather than stderr.</dd> 
<dt><b>-P, --no-dereference</b></dt> 
<dd>Do not follow symlinks.</dd> 
<dt><b>-r, --recursive</b></dt> 
<dd>Watch all subdirectories of any directories passed as arguments. Watches will be set up recursively to an unlimited depth. Symbolic links are not traversed. Newly created subdirectories will also be watched. <p><b>Warning:</b> If you use this option while watching the root directory of a large tree, it may take quite a while until all inotify watches are established, and events will not be received in this time. Also, since one inotify watch will be established per subdirectory, it is possible that the maximum amount of inotify watches per user will be reached. The default maximum is 8192; it can be increased by writing to <b>/proc/sys/fs/inotify/max_user_watches</b>.</p>  </dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>If specified once, the program will be less verbose. Specifically, it will not state when it has completed establishing all inotify watches. <p>If specified twice, the program will output nothing at all, except in the case of fatal errors.</p>  </dd> 
<dt><b>--exclude &lt;pattern&gt;</b></dt> 
<dd>Do not process any events for the subset of files whose filenames match the specified POSIX regular expression, case sensitive.  </dd> 
<dt><b>--excludei &lt;pattern&gt;</b></dt> 
<dd>Do not process any events for the subset of files whose filenames match the specified POSIX regular expression, case insensitive.  </dd> 
<dt><b>--include &lt;pattern&gt;</b></dt> 
<dd>Process events only for the subset of files whose filenames match the specified POSIX regular expression, case sensitive. When used with --recursive, events will still be generated for matching files inside newly created directories, even if the directory names themselves do not match the pattern.  </dd> 
<dt><b>--includei &lt;pattern&gt;</b></dt> 
<dd>Process events only for the subset of files whose filenames match the specified POSIX regular expression, case insensitive.  </dd> 
<dt><b>-t &lt;seconds&gt;, --timeout &lt;seconds&gt;</b></dt> 
<dd>Exit if an appropriate event has not occurred within &lt;seconds&gt; seconds. If &lt;seconds&gt; is zero (the default), wait indefinitely for an event.  </dd> 
<dt><b>-e &lt;event&gt;, --event &lt;event&gt;</b></dt> 
<dd>Listen for specific event(s) only. The events which can be listened for are listed in the <b>EVENTS</b> section. This option can be specified more than once. If omitted, all events are listened for.  </dd> 
<dt><b>-c, --csv</b></dt> 
<dd>Output in CSV (comma-separated values) format. This is useful when filenames may contain spaces, since in this case it is not safe to simply split the output at each space character.  </dd> 
<dt><b>--timefmt &lt;fmt&gt;</b></dt> 
<dd>Set a time format string as accepted by <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for use with the `%T' conversion in the --format option.  </dd> 
<dt><b>--no-newline</b></dt> 
<dd>Don't print newline symbol after user-specified format in the --format option.  </dd> 
<dt><b>--format &lt;fmt&gt;</b></dt> 
<dd>Output in a user-specified format, using printf-like syntax. The event strings output are limited to around 4000 characters and will be truncated to this length. The following conversions are supported:  </dd> 
<dt>%w</dt> 
<dd>This will be replaced with the name of the Watched file on which an event occurred. When an event occurs within a Watched directory or when watching with fanotify, this will be replaced with the name of the Directory in which the event occurred.  </dd> 
<dt>%f</dt> 
<dd>When an event occurs within a Watched directory or when watching with fanotify, this will be replaced with the name of the File which caused the event to occur. Otherwise, this will be replaced with an empty string.  </dd> 
<dt>%e</dt> 
<dd>Replaced with the Event(s) which occurred, comma-separated.  </dd> 
<dt>%Xe</dt> 
<dd>Replaced with the Event(s) which occurred, separated by whichever character is in the place of `X'.  </dd> 
<dt>%T</dt> 
<dd>Replaced with the current Time in the format specified by the --timefmt option, which should be a format string suitable for passing to <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3).  </dd> 
<dt>%0</dt> 
<dd>Replaced with NUL.  </dd> 
<dt>%n</dt> 
<dd>Replaced with Line Feed.  </dd> 
<dt><b>-I, --inotify</b></dt> 
<dd>Watch using inotify (default for <b>inotifywait</b>).  </dd> 
<dt><b>-F, --fanotify</b></dt> 
<dd>Watch using fanotify (default for <b>fsnotifywait</b>). fanotify support for reporting events with inotify compatible information was added in kernel v5.9. With older kernels the command will fail. As of kernel v5.12, fanotify requires admin privileges.  </dd> 
<dt><b>-S, --filesystem</b></dt> 
<dd>Watch entire filesystem of any directories passed as arguments using fanotify.    </dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>The program executed successfully, and an event occurred which was being listened for.</dd> 
<dt><b>1</b></dt> 
<dd>An error occurred in execution of the program, or an event occurred which was not being listened for. The latter generally occurs if something happens which forcibly removes the inotify watch, such as a watched file being deleted or the filesystem containing a watched file being unmounted.</dd> 
<dt><b>2</b></dt> 
<dd>The <b>-t</b> option was used and an event did not occur in the specified interval of time.  </dd>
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
<dd>A file or directory was moved from or to a watched directory. Note that this is actually implemented simply by listening for both <b>moved_to</b> and <b>moved_from,</b> hence all move events received will be output as one or both of these, not <b>MOVE.</b>  </dd> 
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
</dl> <h2>EXAMPLES</h2> <h3>Example 1</h3>
<p>Running inotifywait at the command-line to wait for any file in the `test' directory to be accessed. After running inotifywait, `cat test/foo' is run in a separate console.</p>

<pre>% inotifywait test
Setting up watches.
Watches established.
test/ ACCESS foo</pre>
 <h3>Example 2</h3>
<p>A short shell script to efficiently wait for httpd-related log messages and do something appropriate.</p>

<pre>#!/bin/sh
while ! inotifywait -e modify /var/log/messages; do
  if tail -n1 /var/log/messages | grep httpd; then
    kdialog --msgbox &quot;Apache needs love!&quot;
  fi
done</pre>
 <h3>Example 3</h3>
<p>A custom output format is used to watch `~/test'. Meanwhile, someone runs `touch ~/test/badfile; touch ~/test/goodfile; rm ~/test/badfile' in another console.</p>

<pre>% inotifywait -m -r --format '%:e %f' ~/test
Setting up watches.  Beware: since -r was given, this may take a while!
Watches established.
CREATE badfile
OPEN badfile
ATTRIB badfile
CLOSE_WRITE:CLOSE badfile
CREATE goodfile
OPEN goodfile
ATTRIB goodfile
CLOSE_WRITE:CLOSE goodfile
DELETE badfile</pre>
 <h3>Example 4</h3>
<p>Enforce file permissions in directory `~/test'</p>

<pre>inotifywait -qmr -e 'moved_to,create' --format '%w%f%0' --no-newline ~/test |\
    while IFS= read -r -d '' file
    do
	  chmod -v a+rX &quot;$file&quot;
    done</pre>
 <h2>CAVEATS</h2>
<p>When using inotifywait, the filename that is outputted is not guaranteed to be up to date after a move because it is the inode that is being monitored. Additionally, none of the observed operations are guaranteed to have been performed on the filename inotifywait was instructed to monitor in cases when the file is known by several names in the filesystem.</p>
 <h2>BUGS</h2>
<p>There are race conditions in the recursive directory watching code which can cause events to be missed if they occur in a directory immediately after that directory is created. This is probably not fixable.</p>
<p>It is assumed the inotify event queue will never overflow.</p>
 <h2>AUTHORS</h2>
<p>inotifywait was started by Rohan McGovern, and is currently maintained by Eric Curtin and Radu Voicilas. https://www.openhub.net/p/inotify-tools/contributors/summary gives you a more complete list of contributors.</p>
<p>inotifywait is part of inotify-tools. The inotify-tools website is located at: <i>https://github.com/inotify-tools/inotify-tools/wiki</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-inotifywatch/">inotifywatch</a></b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7)</p>
