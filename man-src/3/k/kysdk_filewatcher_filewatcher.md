---
title: "KYSDK_FILEWATCHER_FileWatcher(3)"
name: "kysdk_filewatcher_filewatcher"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_filewatcher_filewatcher/"
description: "FileWatcher – File watcher class"
---

<p>FileWatcher – File watcher class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfilewatcher.hpp&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>FileWatcher</b> class is mainly used to add file paths that need to be monitored, add file lists that need to be monitored, remove specified files from the monitoring list, clear the monitoring list, pause file monitoring, and resume file monitoring.</p>
<p>This class belongs to the <b>KYSDK_FILEWATCHER</b> namespace.</p> <h2>MEMBER FUNCTIONS</h2>
<p><b>QStringList addWatchTargetRecursive (QString url, FileWatcherType type = PERIODIC, int attr = OPEN|CLOSE|MODIFY|DELETE, int maxdepth = 5, int recurType = DIR|REGULAR)</b></p> <p>Add a file path that needs to be monitored. For directories, recursive monitoring of subdirectories is enabled by default.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>url</b></dt> 
<dd>File path</dd> 
<dt><b>type</b></dt> 
<dd>File monitoring type</dd> 
<dt><b>attr</b></dt> 
<dd>File monitoring attributes</dd> 
<dt><b>maxdepth</b></dt> 
<dd>Specify the maximum depth for traversal search</dd> 
<dt><b>recurType</b></dt> 
<dd>Recursive type</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>List of successfully added monitoring target paths</dd>
</dl> <p><b>QStringList addWatchTargetListRecursive (QStringList urlList, FileWatcherType type = PERIODIC, int attr = OPEN|CLOSE|MODIFY|DELETE, int maxdepth = 5, int recurType = DIR|REGULAR)</b></p> <p>Add a list of files that need to be monitored.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>urlList</b></dt> 
<dd>List of files to be monitored</dd> 
<dt><b>type</b></dt> 
<dd>File monitoring type</dd> 
<dt><b>attr</b></dt> 
<dd>File monitoring attributes</dd> 
<dt><b>maxdepth</b></dt> 
<dd>Specify the maximum depth for traversal search</dd> 
<dt><b>recurType</b></dt> 
<dd>Recursive type</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>List of successfully added monitoring target paths</dd>
</dl> <p><b>QStringList removeWatchTargetRecursive (QString url, int maxdepth = 5, int recurType = ALLFILE)</b></p> <p>Remove the specified file from the monitoring list.</p>
<p><b>Parameters:</b></p> <dl> 
<dt><b>url</b></dt> 
<dd>Path of the specified file</dd> 
<dt><b>maxdepth</b></dt> 
<dd>Specify the maximum depth for traversal search</dd> 
<dt><b>recurType</b></dt> 
<dd>Recursive type</dd>
</dl> <p><b>Return value:</b></p> <dl> 
<dt><b>QStringList</b></dt> 
<dd>List of successfully removed monitoring target paths</dd>
</dl> <p><b>void clearWatchList ()</b></p> <p>Clear the monitoring list.</p> <p><b>void pauseWatcher ()</b></p> <p>Pause file monitoring.</p> <p><b>void restartWatcher ()</b></p> <p>Resume file monitoring.</p> <h2>ENUMERATIONS</h2>
<p><b>FileWatcherType</b></p> 
<pre>ONESHOT = 0
PERIODIC
NEVER</pre> <p><b>FileWatcherAttribute</b></p> 
<pre>ACCESS = IN_ACCESS
CREATE = IN_CREATE
MODIFY = IN_MODIFY
DELETE = IN_DELETE | IN_DELETE_SELF
ATTRIB = IN_ATTRIB
MOVE = IN_MOVE | IN_MOVE_SELF
OPEN = IN_OPEN
CLOSE = IN_CLOSE
ALL = IN_ALL_EVENTS</pre> <p><b>RecursiveType</b></p> 
<pre>DIR = 1 &lt;&lt; 0
REGULAR = 1 &lt;&lt; 1
HIDDEN = 1 &lt;&lt; 2
TMPFILE = 1 &lt;&lt; 3
ALLFILE = HIDDEN | TMPFILE | DIR | REGULAR</pre> <h2>CONFORMING TO</h2>
<p>These functions conform to the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>addWatchTargetRecursive</b>(), <b>addWatchTargetListRecursive</b>(), <b>removeWatchTargetRecursive</b>(), <b>clearWatchList</b>(), <b>pauseWatcher</b>() and <b>restartWatcher</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-inotify/">inotify</a></b>(7), <b>libkyfilewatcher</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated automatically by Doxygen for libkyfilewatcher.hpp from the source code.</p>
