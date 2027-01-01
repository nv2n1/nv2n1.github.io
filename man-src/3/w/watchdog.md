---
title: "watchdog(3)"
name: "watchdog"
section: "3"
letter: "w"
url: "/docs/linux/man/3-watchdog/"
description: "watchdog – watchdog Documentation"
---

<p>watchdog – watchdog Documentation</p>
<p>Python API library and shell utilities to monitor file system events.</p>
<p>Works on 3.9+.</p> <h2>DIRECTORY MONITORING MADE EASY WITH</h2> <ul> <li>A cross-platform API.</li> <li>A shell tool to run commands in response to directory changes.</li>
</ul><p>Get started quickly with a simple example in Quickstart.</p> <h2>EASY INSTALLATION</h2>
<p>You can use pip &lt;https://pypi.python.org/pypi/pip&gt; to install <b>watchdog</b> quickly and easily:</p> 
<pre>$ python -m pip install -U watchdog
</pre>
<p>Need more help with installing? See Installation.</p> <h2>INSTALLATION</h2>
<p><b>watchdog</b> requires 3.9+ to work. See a list of Dependencies.</p> <h3>Installing from PyPI using pip</h3> 
<pre>$ python -m pip install -U <b>watchdog</b>
# or to install the watchmedo utility:
$ python -m pip install -U '<b>watchdog</b>[watchmedo]'
</pre>
<h3>Installing from source tarballs</h3> 
<pre>$ wget -c &lt;https://pypi.python.org/packages/source/w/watchdog/watchdog&gt;-5.0.4.tar.gz
$ tar zxvf <b>watchdog</b>-5.0.4.tar.gz
$ cd <b>watchdog</b>-5.0.4
$ python -m pip install -e .
# or to install the watchmedo utility:
$ python -m pip install -e '.[watchmedo]'
</pre>
<h3>Installing from the code repository</h3> 
<pre>$ git clone --recursive git://github.com/gorakhargosh/watchdog.git
$ cd watchdog
$ python -m pip install -e .
# or to install the watchmedo utility:
$ python -m pip install -e '.[watchmedo]'
</pre>
<h3>Dependencies</h3>
<p><b>watchdog</b> depends on many libraries to do its job. The following is a list of dependencies you need based on the operating system you are using.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Operating system Dependency (row)</td> <td style="border-right-style: solid;">Windows</td> <td style="border-right-style: solid;">Linux 2.6</td> <td style="border-right-style: solid;">macOS Darwin</td> <td>BSD</td> </tr> <tr> <td style="border-right-style: solid;">XCode &lt;https://developer.apple.com/technologies/tools/xcode.html&gt;</td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">Yes</td> <td></td> </tr>
</table>
<p>The following is a list of dependencies you need based on the operating system you are using the <b>watchmedo</b> utility.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Operating system Dependency (row)</td> <td style="border-right-style: solid;">Windows</td> <td style="border-right-style: solid;">Linux 2.6</td> <td style="border-right-style: solid;">macOS Darwin</td> <td>BSD</td> </tr> <tr> <td style="border-right-style: solid;">PyYAML &lt;https://www.pyyaml.org/&gt;</td> <td style="border-right-style: solid;">Yes</td> <td style="border-right-style: solid;">Yes</td> <td style="border-right-style: solid;">Yes</td> <td>Yes</td> </tr>
</table> <h3>Supported Platforms (and Caveats)</h3>
<p><b>watchdog</b> uses native APIs as much as possible falling back to polling the disk periodically to compare directory snapshots only when it cannot use an API natively-provided by the underlying operating system. The following operating systems are currently supported:</p>
<p><b>Warning:</b></p> <p>Differences between behaviors of these native API are noted below.</p><dl> 
<dt><b>Linux 2.6+</b></dt> 
<dd>Linux kernel version 2.6 and later come with an API called inotify that programs can use to monitor file system events. <p><b>Note:</b></p> </dd>
</dl> <p>On most systems the maximum number of watches that can be created per user is limited to <b>8192</b>. <b>watchdog</b> needs one per directory to monitor. To change this limit, edit <b>/etc/sysctl.conf</b> and add:</p> 
<pre>fs.inotify.max_user_watches=16384
</pre>
<dl> 
<dt><b>macOS</b></dt> 
<dd>The Darwin kernel/OS X API maintains two ways to monitor directories for file system events:</dd>
</dl> <ul> <li>kqueue &lt;https://www.freebsd.org/cgi/man.cgi?query=kqueue&amp;sektion=2&gt;</li> <li>FSEvents &lt;https://developer.apple.com/library/mac/#documentation/Darwin/Conceptual/FSEvents_ProgGuide/Introduction/Introduction.html&gt;</li>
</ul>
<p><b>watchdog</b> can use whichever one is available, preferring FSEvents over <b><a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</b>. <b><a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</b> uses open file descriptors for monitoring and the current implementation uses macOS File System Monitoring Performance Guidelines &lt;https://developer.apple.com/library/ios/#documentation/Performance/Conceptual/FileSystem/Articles/TrackingChanges.html&gt; to open these file descriptors only to monitor events, thus allowing OS X to unmount volumes that are being watched without locking them.</p>
<p><b>Note:</b></p> <p>More information about how <b>watchdog</b> uses <b><a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</b> is noted in BSD Unix variants. Much of this information applies to macOS as well.</p><dl> 
<dt><b>BSD Unix variants</b></dt> 
<dd>BSD variants come with kqueue &lt;https://www.freebsd.org/cgi/man.cgi?query=kqueue&amp;sektion=2&gt; which programs can use to monitor changes to open file descriptors. Because of the way <b><a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</b> works, <b>watchdog</b> needs to open these files and directories in read-only non-blocking mode and keep books about them. <p><b>watchdog</b> will automatically open file descriptors for all new files/directories created and close those for which are deleted.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The maximum number of open file descriptor per process limit on your operating system can hinder <b>watchdog</b>'s ability to monitor files.</p><p>You should ensure this limit is set to at least <b>1024</b> (or a value suitable to your usage). The following command appended to your <b>~/.profile</b> configuration file does this for you:</p> 
<pre>ulimit -n 1024
</pre>
<dl> 
<dt><b>Windows Vista and later</b></dt> 
<dd>The Windows API provides the ReadDirectoryChangesW &lt;https://docs.microsoft.com/windows/win32/api/winbase/nf-winbase-readdirectorychangesw&gt;. <b>watchdog</b> currently contains implementation for a synchronous approach requiring additional API functionality only available in Windows Vista and later. <p><b>Note:</b></p> </dd>
</dl> <p>Since renaming is not the same operation as movement on Windows, <b>watchdog</b> tries hard to convert renames to movement events. Also, because the ReadDirectoryChangesW &lt;https://docs.microsoft.com/windows/win32/api/winbase/nf-winbase-readdirectorychangesw&gt; API function returns rename/movement events for directories even before the underlying I/O is complete, <b>watchdog</b> may not be able to completely scan the moved directory in order to successfully queue movement events for files and directories within it.</p><p><b>Note:</b></p> <p>Since the Windows API does not provide information about whether an object is a file or a directory, delete events for directories may be reported as a file deleted event.</p><dl> 
<dt><b>OS Independent Polling</b></dt> 
<dd><b>watchdog</b> also includes a fallback-implementation that polls watched directories for changes by periodically comparing snapshots of the directory tree.</dd>
</dl><h2>QUICKSTART</h2>
<p>Below we present a simple example that monitors the current directory recursively (which means, it will traverse any sub-directories) to detect changes. Here is what we will do with the API:</p> <dl> 
<dt>1.</dt> 
<dd>Create an instance of the <b>watchdog.observers.Observer</b> thread class.</dd> 
<dt>2.</dt> 
<dd>Implement a subclass of <b>watchdog.events.FileSystemEventHandler</b>.</dd> 
<dt>3.</dt> 
<dd>Schedule monitoring a few paths with the observer instance attaching the event handler.</dd> 
<dt>4.</dt> 
<dd>Start the observer thread and wait for it generate events without blocking our main thread.</dd>
</dl><p>By default, an <b>watchdog.observers.Observer</b> instance will not monitor sub-directories. By passing <b>recursive=True</b> in the call to <b>watchdog.observers.Observer.schedule()</b> monitoring entire directory trees is ensured.</p> <h3>A Simple Example</h3>
<p>The following example program will monitor the current directory recursively for file system changes and simply print them to the console:</p> 
<pre>import time
from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer
class MyEventHandler(FileSystemEventHandler):
    def on_any_event(self, event: FileSystemEvent) -&gt; None:
        print(event)
event_handler = MyEventHandler()
observer = Observer()
observer.schedule(event_handler, &quot;.&quot;, recursive=True)
observer.start()
try:
    while True:
        time.sleep(1)
finally:
    observer.stop()
    observer.join()
</pre>
<p>To stop the program, press Control-C.</p> <h3>Typing</h3>
<p>If you are using type annotations it is important to note that <b>watchdog.observers.Observer</b> is not actually a class; it is a variable that hold the &quot;best&quot; observer class available on your platform.</p>
<p>In order to correctly type your own code your should use <b>watchdog.observers.api.BaseObserver</b>. For example:</p> 
<pre>from watchdog.observers import Observer
from watchdog.observers.api import BaseObserver
def my_func(obs: BaseObserver) -&gt; None:
    # Do something with obs
    pass
observer: BaseObserver = Observer()
my_func(observer)
</pre>
<h2>API REFERENCE</h2> <h3><i>watchdog.events</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.events</dd> 
<dt><b>synopsis</b></dt> 
<dd>File system events and event handlers.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><h3>Event Classes</h3> <dl> 
<dt><b>class watchdog.events.FileSystemEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>object</b> <p>Immutable type that represents a file system event that is triggered when a change occurs on the monitored file system.</p> <p>All FileSystemEvent objects are required to be immutable and hence can be used as keys in dictionaries or be added to sets.</p> </dd>
</dl> <dl> 
<dt><b>is_directory: bool = False</b></dt> 
<dd>True if event was synthesized; False otherwise. These are events that weren't actually broadcast by the OS, but are presumed to have happened based on other, actual events.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.FileSystemMovedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing any kind of file system movement.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.FileMovedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemMovedEvent</b> <p>File system event representing file movement on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.DirMovedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemMovedEvent</b> <p>File system event representing directory movement on the file system.</p> </dd>
</dl> <dl> 
<dt><b>is_directory: bool = True</b></dt> 
<dd>True if event was synthesized; False otherwise. These are events that weren't actually broadcast by the OS, but are presumed to have happened based on other, actual events.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.FileModifiedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing file modification on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.DirModifiedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing directory modification on the file system.</p> </dd>
</dl> <dl> 
<dt><b>is_directory: bool = True</b></dt> 
<dd>True if event was synthesized; False otherwise. These are events that weren't actually broadcast by the OS, but are presumed to have happened based on other, actual events.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.FileCreatedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing file creation on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.FileClosedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing file close on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.FileClosedNoWriteEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing an unmodified file close on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.FileOpenedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing file close on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.DirCreatedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing directory creation on the file system.</p> </dd>
</dl> <dl> 
<dt><b>is_directory: bool = True</b></dt> 
<dd>True if event was synthesized; False otherwise. These are events that weren't actually broadcast by the OS, but are presumed to have happened based on other, actual events.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.FileDeletedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing file deletion on the file system.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.events.DirDeletedEvent(src_path: bytes | str, dest_path: bytes | str = '', is_synthetic: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEvent</b> <p>File system event representing directory deletion on the file system.</p> </dd>
</dl> <dl> 
<dt><b>is_directory: bool = True</b></dt> 
<dd>True if event was synthesized; False otherwise. These are events that weren't actually broadcast by the OS, but are presumed to have happened based on other, actual events.</dd>
</dl>
<h3>Event Handler Classes</h3> <dl> 
<dt><b>class watchdog.events.FileSystemEventHandler</b></dt> 
<dd>Bases: <b>object</b> <p>Base file system event handler that you can override methods from.</p> </dd>
</dl> <dl> 
<dt><b>dispatch(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Dispatches events to the appropriate methods.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>

<dl> 
<dt><b>on_any_event(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Catch-all event handler.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>

<dl> 
<dt><b>on_closed(event: FileClosedEvent) -&gt; None</b></dt> 
<dd>Called when a file opened for writing is closed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileClosedEvent</b>) -- Event representing file closing.</dd>
</dl>

<dl> 
<dt><b>on_closed_no_write(event: FileClosedNoWriteEvent) -&gt; None</b></dt> 
<dd>Called when a file opened for reading is closed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileClosedNoWriteEvent</b>) -- Event representing file closing.</dd>
</dl>

<dl> 
<dt><b>on_created(event: DirCreatedEvent | FileCreatedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is created.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirCreatedEvent</b> or <b>FileCreatedEvent</b>) -- Event representing file/directory creation.</dd>
</dl>

<dl> 
<dt><b>on_deleted(event: DirDeletedEvent | FileDeletedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is deleted.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirDeletedEvent</b> or <b>FileDeletedEvent</b>) -- Event representing file/directory deletion.</dd>
</dl>

<dl> 
<dt><b>on_modified(event: DirModifiedEvent | FileModifiedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is modified.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirModifiedEvent</b> or <b>FileModifiedEvent</b>) -- Event representing file/directory modification.</dd>
</dl>

<dl> 
<dt><b>on_moved(event: DirMovedEvent | FileMovedEvent) -&gt; None</b></dt> 
<dd>Called when a file or a directory is moved or renamed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirMovedEvent</b> or <b>FileMovedEvent</b>) -- Event representing file/directory movement.</dd>
</dl>

<dl> 
<dt><b>on_opened(event: FileOpenedEvent) -&gt; None</b></dt> 
<dd>Called when a file is opened.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileOpenedEvent</b>) -- Event representing file opening.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.PatternMatchingEventHandler(*, patterns: list[str] | None = None, ignore_patterns: list[str] | None = None, ignore_directories: bool = False, case_sensitive: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEventHandler</b> <p>Matches given patterns with file paths associated with occurring events. Uses pathlib's <i>PurePath.match()</i> method. <i>patterns</i> and <i>ignore_patterns</i> are expected to be a list of strings.</p> </dd>
</dl> <dl> 
<dt><b>property case_sensitive: bool</b></dt> 
<dd>(Read-only) <b>True</b> if path names should be matched sensitive to case; <b>False</b> otherwise.</dd>
</dl>

<dl> 
<dt><b>dispatch(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Dispatches events to the appropriate methods.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>

<dl> 
<dt><b>property ignore_directories: bool</b></dt> 
<dd>(Read-only) <b>True</b> if directories should be ignored; <b>False</b> otherwise.</dd>
</dl>

<dl> 
<dt><b>property ignore_patterns: list[str] | None</b></dt> 
<dd>(Read-only) Patterns to ignore matching event paths.</dd>
</dl>

<dl> 
<dt><b>property patterns: list[str] | None</b></dt> 
<dd>(Read-only) Patterns to allow matching event paths.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.RegexMatchingEventHandler(*, regexes: list[str] | None = None, ignore_regexes: list[str] | None = None, ignore_directories: bool = False, case_sensitive: bool = False)</b></dt> 
<dd>Bases: <b>FileSystemEventHandler</b> <p>Matches given regexes with file paths associated with occurring events. Uses the <i>re</i> module.</p> </dd>
</dl> <dl> 
<dt><b>property case_sensitive: bool</b></dt> 
<dd>(Read-only) <b>True</b> if path names should be matched sensitive to case; <b>False</b> otherwise.</dd>
</dl>

<dl> 
<dt><b>dispatch(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Dispatches events to the appropriate methods.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>

<dl> 
<dt><b>property ignore_directories: bool</b></dt> 
<dd>(Read-only) <b>True</b> if directories should be ignored; <b>False</b> otherwise.</dd>
</dl>

<dl> 
<dt><b>property ignore_regexes: list[Pattern[str]]</b></dt> 
<dd>(Read-only) Regexes to ignore matching event paths.</dd>
</dl>

<dl> 
<dt><b>property regexes: list[Pattern[str]]</b></dt> 
<dd>(Read-only) Regexes to allow matching event paths.</dd>
</dl>
<dl> 
<dt><b>class watchdog.events.LoggingEventHandler(*, logger: Logger | None = None)</b></dt> 
<dd>Bases: <b>FileSystemEventHandler</b> <p>Logs all the events captured.</p> </dd>
</dl> <dl> 
<dt><b>on_closed(event: FileClosedEvent) -&gt; None</b></dt> 
<dd>Called when a file opened for writing is closed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileClosedEvent</b>) -- Event representing file closing.</dd>
</dl>

<dl> 
<dt><b>on_closed_no_write(event: FileClosedNoWriteEvent) -&gt; None</b></dt> 
<dd>Called when a file opened for reading is closed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileClosedNoWriteEvent</b>) -- Event representing file closing.</dd>
</dl>

<dl> 
<dt><b>on_created(event: DirCreatedEvent | FileCreatedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is created.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirCreatedEvent</b> or <b>FileCreatedEvent</b>) -- Event representing file/directory creation.</dd>
</dl>

<dl> 
<dt><b>on_deleted(event: DirDeletedEvent | FileDeletedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is deleted.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirDeletedEvent</b> or <b>FileDeletedEvent</b>) -- Event representing file/directory deletion.</dd>
</dl>

<dl> 
<dt><b>on_modified(event: DirModifiedEvent | FileModifiedEvent) -&gt; None</b></dt> 
<dd>Called when a file or directory is modified.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirModifiedEvent</b> or <b>FileModifiedEvent</b>) -- Event representing file/directory modification.</dd>
</dl>

<dl> 
<dt><b>on_moved(event: DirMovedEvent | FileMovedEvent) -&gt; None</b></dt> 
<dd>Called when a file or a directory is moved or renamed.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>DirMovedEvent</b> or <b>FileMovedEvent</b>) -- Event representing file/directory movement.</dd>
</dl>

<dl> 
<dt><b>on_opened(event: FileOpenedEvent) -&gt; None</b></dt> 
<dd>Called when a file is opened.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileOpenedEvent</b>) -- Event representing file opening.</dd>
</dl>
<h3><i>watchdog.observers.api</i></h3> <h3>Immutables</h3> <dl> 
<dt><b>class watchdog.observers.api.ObservedWatch(path: str | Path, *, recursive: bool, event_filter: list[type[FileSystemEvent]] | None = None)</b></dt> 
<dd>Bases: <b>object</b> <p>An scheduled watch.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> -- Path string.</li> <li><b>recursive</b> -- <b>True</b> if watch is recursive; <b>False</b> otherwise.</li> <li><b>event_filter</b> -- Optional collection of <b>watchdog.events.FileSystemEvent</b> to watch</li>
</ul>

<dl> 
<dt><b>property event_filter: frozenset[type[FileSystemEvent]] | None</b></dt> 
<dd>Collection of event types watched for the path</dd>
</dl>

<dl> 
<dt><b>property is_recursive: bool</b></dt> 
<dd>Determines whether subdirectories are watched for the path.</dd>
</dl>

<dl> 
<dt><b>property path: str</b></dt> 
<dd>The path that this watch monitors.</dd>
</dl>
<h3>Collections</h3> <dl> 
<dt><b>class watchdog.observers.api.EventQueue(maxsize=0)</b></dt> 
<dd>Bases: <b>SkipRepeatsQueue</b> <p>Thread-safe event queue based on a special queue that skips adding the same event (<b>FileSystemEvent</b>) multiple times consecutively. Thus avoiding dispatching multiple event handling calls when multiple identical events are produced quicker than an observer can consume them.</p> </dd>
</dl><h3>Classes</h3> <dl> 
<dt><b>class watchdog.observers.api.EventEmitter(event_queue: EventQueue, watch: ObservedWatch, *, timeout: float = 1.0, event_filter: list[type[FileSystemEvent]] | None = None)</b></dt> 
<dd>Bases: <b>BaseThread</b> <p>Producer thread base class subclassed by event emitters that generate events and populate a queue with them.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>event_queue</b> (<b>watchdog.events.EventQueue</b>) -- The event queue to populate with generated events.</li> <li><b>watch</b> (<b>ObservedWatch</b>) -- The watch to observe and produce events for.</li> <li><b>timeout</b> (<b>float</b>) -- Timeout (in seconds) between successive attempts at reading events.</li> <li><b>event_filter</b> (Iterable[<b>watchdog.events.FileSystemEvent</b>] | None) -- Collection of event types to emit, or None for no filtering (default).</li>
</ul>

<dl> 
<dt><b>queue_event(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Queues a single event.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (An instance of <b>watchdog.events.FileSystemEvent</b> or a subclass.) -- Event to be queued.</dd>
</dl>

<dl> 
<dt><b>queue_events(timeout: float) -&gt; None</b></dt> 
<dd>Override this method to populate the event queue with events per interval period.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>timeout</b> (<b>float</b>) -- Timeout (in seconds) between successive attempts at reading events.</dd>
</dl>

<dl> 
<dt><b>run() -&gt; None</b></dt> 
<dd>Method representing the thread's activity. <p>You may override this method in a subclass. The standard run() method invokes the callable object passed to the object's constructor as the target argument, if any, with sequential and keyword arguments taken from the args and kwargs arguments, respectively.</p> </dd>
</dl>

<dl> 
<dt><b>property timeout: float</b></dt> 
<dd>Blocking timeout for reading events.</dd>
</dl>

<dl> 
<dt><b>property watch: ObservedWatch</b></dt> 
<dd>The watch associated with this emitter.</dd>
</dl>
<dl> 
<dt><b>class watchdog.observers.api.EventDispatcher(*, timeout: float = 1.0)</b></dt> 
<dd>Bases: <b>BaseThread</b> <p>Consumer thread base class subclassed by event observer threads that dispatch events from an event queue to appropriate event handlers.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>timeout</b> (<b>float</b>) -- Timeout value (in seconds) passed to emitters constructions in the child class BaseObserver.</dd>
</dl>

<dl> 
<dt><b>dispatch_events(event_queue: EventQueue) -&gt; None</b></dt> 
<dd>Override this method to consume events from an event queue, blocking on the queue for the specified timeout before raising <b>queue.Empty</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event_queue</b> (<b>EventQueue</b>) -- Event queue to populate with one set of events.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>queue.Empty</b></dd>
</dl>

<dl> 
<dt><b>property event_queue: EventQueue</b></dt> 
<dd>The event queue which is populated with file system events by emitters and from which events are dispatched by a dispatcher thread.</dd>
</dl>

<dl> 
<dt><b>run() -&gt; None</b></dt> 
<dd>Method representing the thread's activity. <p>You may override this method in a subclass. The standard run() method invokes the callable object passed to the object's constructor as the target argument, if any, with sequential and keyword arguments taken from the args and kwargs arguments, respectively.</p> </dd>
</dl>

<dl> 
<dt><b>stop() -&gt; None</b></dt> 
<dd>Signals the thread to stop.</dd>
</dl>

<dl> 
<dt><b>stop_event = &lt;object object&gt;</b></dt> 
<dd>Event inserted into the queue to signal a requested stop.</dd>
</dl>

<dl> 
<dt><b>property timeout: float</b></dt> 
<dd>Timeout value to construct emitters with.</dd>
</dl>
<dl> 
<dt><b>class watchdog.observers.api.BaseObserver(emitter_class: type[EventEmitter], *, timeout: float = 1.0)</b></dt> 
<dd>Bases: <b>EventDispatcher</b> <p>Base observer.</p> </dd>
</dl> <dl> 
<dt><b>add_handler_for_watch(event_handler: FileSystemEventHandler, watch: ObservedWatch) -&gt; None</b></dt> 
<dd>Adds a handler for the given watch.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>event_handler</b> (<b>watchdog.events.FileSystemEventHandler</b> or a subclass) -- An event handler instance that has appropriate event handling methods which will be called by the observer in response to file system events.</li> <li><b>watch</b> (An instance of <b>ObservedWatch</b> or a subclass of <b>ObservedWatch</b>) -- The watch to add a handler for.</li>
</ul>

<dl> 
<dt><b>dispatch_events(event_queue: EventQueue) -&gt; None</b></dt> 
<dd>Override this method to consume events from an event queue, blocking on the queue for the specified timeout before raising <b>queue.Empty</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event_queue</b> (<b>EventQueue</b>) -- Event queue to populate with one set of events.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>queue.Empty</b></dd>
</dl>

<dl> 
<dt><b>property emitters: set[EventEmitter]</b></dt> 
<dd>Returns event emitter created by this observer.</dd>
</dl>

<dl> 
<dt><b>on_thread_stop() -&gt; None</b></dt> 
<dd>Override this method instead of <b>stop()</b>. <b>stop()</b> calls this method. <p>This method is called immediately after the thread is signaled to stop.</p> </dd>
</dl>

<dl> 
<dt><b>remove_handler_for_watch(event_handler: FileSystemEventHandler, watch: ObservedWatch) -&gt; None</b></dt> 
<dd>Removes a handler for the given watch.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>event_handler</b> (<b>watchdog.events.FileSystemEventHandler</b> or a subclass) -- An event handler instance that has appropriate event handling methods which will be called by the observer in response to file system events.</li> <li><b>watch</b> (An instance of <b>ObservedWatch</b> or a subclass of <b>ObservedWatch</b>) -- The watch to remove a handler for.</li>
</ul>

<dl> 
<dt><b>schedule(event_handler: FileSystemEventHandler, path: str, *, recursive: bool = False, event_filter: list[type[FileSystemEvent]] | None = None) -&gt; ObservedWatch</b></dt> 
<dd>Schedules watching a path and calls appropriate methods specified in the given event handler in response to file system events.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>event_handler</b> (<b>watchdog.events.FileSystemEventHandler</b> or a subclass) -- An event handler instance that has appropriate event handling methods which will be called by the observer in response to file system events.</li> <li><b>path</b> (<b>str</b>) -- Directory path that will be monitored.</li> <li><b>recursive</b> (<b>bool</b>) -- <b>True</b> if events will be emitted for sub-directories traversed recursively; <b>False</b> otherwise.</li> <li><b>event_filter</b> (Iterable[<b>watchdog.events.FileSystemEvent</b>] | None) -- Collection of event types to emit, or None for no filtering (default).</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>An <b>ObservedWatch</b> object instance representing a watch.</dd>
</dl>

<dl> 
<dt><b>start() -&gt; None</b></dt> 
<dd>Start the thread's activity. <p>It must be called at most once per thread object. It arranges for the object's run() method to be invoked in a separate thread of control.</p> <p>This method will raise a RuntimeError if called more than once on the same thread object.</p> </dd>
</dl>

<dl> 
<dt><b>unschedule(watch: ObservedWatch) -&gt; None</b></dt> 
<dd>Unschedules a watch.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>watch</b> (An instance of <b>ObservedWatch</b> or a subclass of <b>ObservedWatch</b>) -- The watch to unschedule.</dd>
</dl>

<dl> 
<dt><b>unschedule_all() -&gt; None</b></dt> 
<dd>Unschedules all watches and detaches all associated event handlers.</dd>
</dl>
<h3><i>watchdog.observers</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.observers</dd> 
<dt><b>synopsis</b></dt> 
<dd>Observer that picks a native implementation if available.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><h3>Classes</h3> <dl> 
<dt><b>watchdog.observers.Observer</b></dt> 
<dd>alias of <b>InotifyObserver</b></dd>
</dl><p>Observer thread that schedules watching directories and dispatches calls to event handlers.</p>
<p>You can also import platform specific classes directly and use it instead of <b>Observer</b>. Here is a list of implemented observer classes.:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Class</td> <td style="border-right-style: solid;">Platforms</td> <td>Note</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>inotify.InotifyObserver</b></td> <td style="border-right-style: solid;">Linux 2.6.13+</td> <td><b><a href="/docs/linux/man/7-inotify/">inotify</a>(7)</b> based observer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>fsevents.FSEventsObserver</b></td> <td style="border-right-style: solid;">macOS</td> <td>FSEvents based observer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>kqueue.KqueueObserver</b></td> <td style="border-right-style: solid;">macOS and BSD with <a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</td> <td><b><a href="/docs/linux/man/2-kqueue/">kqueue</a>(2)</b> based observer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>read_directory_changes.WindowsApiObserver</b></td> <td style="border-right-style: solid;">Microsoft Windows</td> <td>Windows API-based observer</td> </tr> <tr> <td style="border-right-style: solid;"><b>polling.PollingObserver</b></td> <td style="border-right-style: solid;">Any</td> <td>fallback implementation</td> </tr>
</table> <h3><i>watchdog.observers.polling</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.observers.polling</dd> 
<dt><b>synopsis</b></dt> 
<dd>Polling emitter implementation.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><h3>Classes</h3> <dl> 
<dt><b>class watchdog.observers.polling.PollingObserver(*, timeout: float = 1.0)</b></dt> 
<dd>Bases: <b>BaseObserver</b> <p>Platform-independent observer that polls a directory to detect file system changes.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.observers.polling.PollingObserverVFS(stat: Callable[[str], os.stat_result], listdir: Callable[[str | None], Iterator[os.DirEntry]], *, polling_interval: int = 1)</b></dt> 
<dd>Bases: <b>BaseObserver</b> <p>File system independent observer that polls a directory to detect changes.</p> </dd>
</dl> <dl> 
<dt><b>__init__(stat: Callable[[str], os.stat_result], listdir: Callable[[str | None], Iterator[os.DirEntry]], *, polling_interval: int = 1) -&gt; None</b></dt> 

</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>stat</b> -- stat function. See <b>os.stat</b> for details.</li> <li><b>listdir</b> -- listdir function. See <b>os.scandir</b> for details.</li> <li><b>polling_interval</b> (<i>int</i>) -- interval in seconds between polling the file system.</li>
</ul>
<h3><i>watchdog.utils</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.utils</dd> 
<dt><b>synopsis</b></dt> 
<dd>Utility classes and functions.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><h3>Classes</h3> <dl> 
<dt><b>class watchdog.utils.BaseThread</b></dt> 
<dd>Bases: <b>Thread</b> <p>Convenience class for creating stoppable threads.</p> </dd>
</dl> <dl> 
<dt><b>property daemon</b></dt> 
<dd>A boolean value indicating whether this thread is a daemon thread. <p>This must be set before start() is called, otherwise RuntimeError is raised. Its initial value is inherited from the creating thread; the main thread is not a daemon thread and therefore all threads created in the main thread default to daemon = False.</p> <p>The entire Python program exits when only daemon threads are left.</p> </dd>
</dl>

<dl> 
<dt><b>getName()</b></dt> 
<dd>Return a string used for identification purposes only. <p>This method is deprecated, use the name attribute instead.</p> </dd>
</dl>

<dl> 
<dt><b>property ident</b></dt> 
<dd>Thread identifier of this thread or None if it has not been started. <p>This is a nonzero integer. See the get_ident() function. Thread identifiers may be recycled when a thread exits and another thread is created. The identifier is available even after the thread has exited.</p> </dd>
</dl>

<dl> 
<dt><b>isDaemon()</b></dt> 
<dd>Return whether this thread is a daemon. <p>This method is deprecated, use the daemon attribute instead.</p> </dd>
</dl>

<dl> 
<dt><b>is_alive()</b></dt> 
<dd>Return whether the thread is alive. <p>This method returns True just before the run() method starts until just after the run() method terminates. See also the module function enumerate().</p> </dd>
</dl>

<dl> 
<dt><b>join(timeout=None)</b></dt> 
<dd>Wait until the thread terminates. <p>This blocks the calling thread until the thread whose join() method is called terminates -- either normally or through an unhandled exception or until the optional timeout occurs.</p> <p>When the timeout argument is present and not None, it should be a floating-point number specifying a timeout for the operation in seconds (or fractions thereof). As join() always returns None, you must call is_alive() after join() to decide whether a timeout happened -- if the thread is still alive, the join() call timed out.</p> <p>When the timeout argument is not present or None, the operation will block until the thread terminates.</p> <p>A thread can be join()ed many times.</p> <p>join() raises a RuntimeError if an attempt is made to join the current thread as that would cause a deadlock. It is also an error to join() a thread before it has been started and attempts to do so raises the same exception.</p> </dd>
</dl>

<dl> 
<dt><b>property name</b></dt> 
<dd>A string used for identification purposes only. <p>It has no semantics. Multiple threads may be given the same name. The initial name is set by the constructor.</p> </dd>
</dl>

<dl> 
<dt><b>property native_id</b></dt> 
<dd>Native integral thread ID of this thread, or None if it has not been started. <p>This is a non-negative integer. See the get_native_id() function. This represents the Thread ID as reported by the kernel.</p> </dd>
</dl>

<dl> 
<dt><b>on_thread_start() -&gt; None</b></dt> 
<dd>Override this method instead of <b>start()</b>. <b>start()</b> calls this method. <p>This method is called right before this thread is started and this object's run() method is invoked.</p> </dd>
</dl>

<dl> 
<dt><b>on_thread_stop() -&gt; None</b></dt> 
<dd>Override this method instead of <b>stop()</b>. <b>stop()</b> calls this method. <p>This method is called immediately after the thread is signaled to stop.</p> </dd>
</dl>

<dl> 
<dt><b>run()</b></dt> 
<dd>Method representing the thread's activity. <p>You may override this method in a subclass. The standard run() method invokes the callable object passed to the object's constructor as the target argument, if any, with sequential and keyword arguments taken from the args and kwargs arguments, respectively.</p> </dd>
</dl>

<dl> 
<dt><b>setDaemon(daemonic)</b></dt> 
<dd>Set whether this thread is a daemon. <p>This method is deprecated, use the .daemon property instead.</p> </dd>
</dl>

<dl> 
<dt><b>setName(name)</b></dt> 
<dd>Set the name string for this thread. <p>This method is deprecated, use the name attribute instead.</p> </dd>
</dl>

<dl> 
<dt><b>should_keep_running() -&gt; bool</b></dt> 
<dd>Determines whether the thread should continue running.</dd>
</dl>

<dl> 
<dt><b>start() -&gt; None</b></dt> 
<dd>Start the thread's activity. <p>It must be called at most once per thread object. It arranges for the object's run() method to be invoked in a separate thread of control.</p> <p>This method will raise a RuntimeError if called more than once on the same thread object.</p> </dd>
</dl>

<dl> 
<dt><b>stop() -&gt; None</b></dt> 
<dd>Signals the thread to stop.</dd>
</dl>
<h3><i>watchdog.utils.dirsnapshot</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.utils.dirsnapshot</dd> 
<dt><b>synopsis</b></dt> 
<dd>Directory snapshots and comparison.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><dl> 
<dt>Where are the moved events? They 'disappeared'</dt> 
<dd> <p>This implementation does not take partition boundaries into consideration. It will only work when the directory tree is entirely on the same file system. More specifically, any part of the code that depends on inode numbers can break if partition boundaries are crossed. In these cases, the snapshot diff will represent file/directory movement as created and deleted events.</p> </dd>
</dl>
<h3>Classes</h3> <dl> 
<dt><b>class watchdog.utils.dirsnapshot.DirectorySnapshot(path: str, *, recursive: bool = True, stat: Callable[[str], os.stat_result] = &lt;built-in function stat&gt;, listdir: Callable[[str | None], Iterator[os.DirEntry]] = &lt;built-in function scandir&gt;)</b></dt> 
<dd>Bases: <b>object</b> <p>A snapshot of stat information of files in a directory.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<b>str</b>) -- The directory path for which a snapshot should be taken.</li> <li><b>recursive</b> (<b>bool</b>) -- <b>True</b> if the entire directory tree should be included in the snapshot; <b>False</b> otherwise.</li> <li><b>stat</b> -- <p>Use custom stat function that returns a stat structure for path. Currently only st_dev, st_ino, st_mode and st_mtime are needed.</p> <p>A function taking a <b>path</b> as argument which will be called for every entry in the directory tree.</p>  </li> <li><b>listdir</b> -- Use custom listdir function. For details see <b>os.scandir</b>.</li>
</ul>

<dl> 
<dt><b>inode(path: bytes | str) -&gt; tuple[int, int]</b></dt> 
<dd>Returns an id for path.</dd>
</dl>

<dl> 
<dt><b>path(uid: tuple[int, int]) -&gt; bytes | str | None</b></dt> 
<dd>Returns path for id. None if id is unknown to this snapshot.</dd>
</dl>

<dl> 
<dt><b>property paths: set[bytes | str]</b></dt> 
<dd>Set of file/directory paths in the snapshot.</dd>
</dl>

<dl> 
<dt><b>stat_info(path: bytes | str) -&gt; stat_result</b></dt> 
<dd>Returns a stat information object for the specified path from the snapshot. <p>Attached information is subject to change. Do not use unless you specify <i>stat</i> in constructor. Use <b>inode()</b>, <b>mtime()</b>, <b>isdir()</b> instead.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> -- The path for which stat information should be obtained from a snapshot.</dd>
</dl>
<dl> 
<dt><b>class watchdog.utils.dirsnapshot.DirectorySnapshotDiff(ref: DirectorySnapshot, snapshot: DirectorySnapshot, *, ignore_device: bool = False)</b></dt> 
<dd>Bases: <b>object</b> <p>Compares two directory snapshots and creates an object that represents the difference between the two snapshots.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ref</b> (<b>DirectorySnapshot</b>) -- The reference directory snapshot.</li> <li><b>snapshot</b> (<b>DirectorySnapshot</b>) -- The directory snapshot which will be compared with the reference snapshot.</li> <li><b>ignore_device</b> (<b>bool</b>) -- A boolean indicating whether to ignore the device id or not. By default, a file may be uniquely identified by a combination of its first inode and its device id. The problem is that the device id may (or may not) change between system boots. This problem would cause the DirectorySnapshotDiff to think a file has been deleted and created again but it would be the exact same file. Set to True only if you are sure you will always use the same device.</li>
</ul>

<dl> 
<dt><b>class ContextManager(path: str, *, recursive: bool = True, stat: Callable[[str], os.stat_result] = &lt;built-in function stat&gt;, listdir: Callable[[str | None], Iterator[os.DirEntry]] = &lt;built-in function scandir&gt;, ignore_device: bool = False)</b></dt> 
<dd>Bases: <b>object</b> <p>Context manager that creates two directory snapshots and a diff object that represents the difference between the two snapshots.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<b>str</b>) -- The directory path for which a snapshot should be taken.</li> <li><b>recursive</b> (<b>bool</b>) -- <b>True</b> if the entire directory tree should be included in the snapshot; <b>False</b> otherwise.</li> <li><b>stat</b> -- <p>Use custom stat function that returns a stat structure for path. Currently only st_dev, st_ino, st_mode and st_mtime are needed.</p> <p>A function taking a <b>path</b> as argument which will be called for every entry in the directory tree.</p>  </li> <li><b>listdir</b> -- Use custom listdir function. For details see <b>os.scandir</b>.</li> <li><b>ignore_device</b> (<b>bool</b>) -- A boolean indicating whether to ignore the device id or not. By default, a file may be uniquely identified by a combination of its first inode and its device id. The problem is that the device id may (or may not) change between system boots. This problem would cause the DirectorySnapshotDiff to think a file has been deleted and created again but it would be the exact same file. Set to True only if you are sure you will always use the same device.</li>
</ul>

<dl> 
<dt><b>property dirs_created: list[bytes | str]</b></dt> 
<dd>List of directories that were created.</dd>
</dl>

<dl> 
<dt><b>property dirs_deleted: list[bytes | str]</b></dt> 
<dd>List of directories that were deleted.</dd>
</dl>

<dl> 
<dt><b>property dirs_modified: list[bytes | str]</b></dt> 
<dd>List of directories that were modified.</dd>
</dl>

<dl> 
<dt><b>property dirs_moved: list[tuple[bytes | str, bytes | str]]</b></dt> 
<dd>List of directories that were moved. <p>Each event is a two-tuple the first item of which is the path that has been renamed to the second item in the tuple.</p> </dd>
</dl>

<dl> 
<dt><b>property files_created: list[bytes | str]</b></dt> 
<dd>List of files that were created.</dd>
</dl>

<dl> 
<dt><b>property files_deleted: list[bytes | str]</b></dt> 
<dd>List of files that were deleted.</dd>
</dl>

<dl> 
<dt><b>property files_modified: list[bytes | str]</b></dt> 
<dd>List of files that were modified.</dd>
</dl>

<dl> 
<dt><b>property files_moved: list[tuple[bytes | str, bytes | str]]</b></dt> 
<dd>List of files that were moved. <p>Each event is a two-tuple the first item of which is the path that has been renamed to the second item in the tuple.</p> </dd>
</dl>
<dl> 
<dt><b>class watchdog.utils.dirsnapshot.EmptyDirectorySnapshot</b></dt> 
<dd>Bases: <b>DirectorySnapshot</b> <p>Class to implement an empty snapshot. This is used together with DirectorySnapshot and DirectorySnapshotDiff in order to get all the files/folders in the directory as created.</p> </dd>
</dl> <dl> 
<dt><b>static path(_: Any) -&gt; None</b></dt> 
<dd>Mock up method to return the path of the received inode. As the snapshot is intended to be empty, it always returns None.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>None.</dd>
</dl>

<dl> 
<dt><b>property paths: set</b></dt> 
<dd>Mock up method to return a set of file/directory paths in the snapshot. As the snapshot is intended to be empty, it always returns an empty set.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>An empty set.</dd>
</dl>
<h3><i>watchdog.tricks</i></h3> <dl> 
<dt><b>module</b></dt> 
<dd>watchdog.tricks</dd> 
<dt><b>synopsis</b></dt> 
<dd>Utility event handlers.</dd> 
<dt><b>author</b></dt> 
<dd>&lt;yesudeep@google.com&gt; (Yesudeep Mangalapilly)</dd> 
<dt><b>author</b></dt> 
<dd>&lt;contact@tiger-222.fr&gt; (Mickaël Schoentgen)</dd>
</dl><h3>Classes</h3> <dl> 
<dt><b>class watchdog.tricks.Trick(*, patterns: list[str] | None = None, ignore_patterns: list[str] | None = None, ignore_directories: bool = False, case_sensitive: bool = False)</b></dt> 
<dd>Bases: <b>PatternMatchingEventHandler</b> <p>Your tricks should subclass this class.</p> </dd>
</dl><dl> 
<dt><b>class watchdog.tricks.LoggerTrick(*, patterns: list[str] | None = None, ignore_patterns: list[str] | None = None, ignore_directories: bool = False, case_sensitive: bool = False)</b></dt> 
<dd>Bases: <b>Trick</b> <p>A simple trick that does only logs events.</p> </dd>
</dl> <dl> 
<dt><b>on_any_event(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Catch-all event handler.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>
<dl> 
<dt><b>class watchdog.tricks.ShellCommandTrick(shell_command: str, *, patterns: list[str] | None = None, ignore_patterns: list[str] | None = None, ignore_directories: bool = False, wait_for_process: bool = False, drop_during_process: bool = False)</b></dt> 
<dd>Bases: <b>Trick</b> <p>Executes shell commands in response to matched events.</p> </dd>
</dl> <dl> 
<dt><b>on_any_event(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Catch-all event handler.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>
<dl> 
<dt><b>class watchdog.tricks.AutoRestartTrick(command: list[str], *, patterns: list[str] | None = None, ignore_patterns: list[str] | None = None, ignore_directories: bool = False, stop_signal: Signals | int = Signals.SIGINT, kill_after: int = 10, debounce_interval_seconds: int = 0, restart_on_command_exit: bool = True)</b></dt> 
<dd>Bases: <b>Trick</b> <p>Starts a long-running subprocess and restarts it on matched events.</p> <p>The command parameter is a list of command arguments, such as <i>['bin/myserver', '-c', 'etc/myconfig.ini']</i>.</p> <p>Call <i>start()</i> after creating the Trick. Call <i>stop()</i> when stopping the process.</p> </dd>
</dl> <dl> 
<dt><b>on_any_event(event: FileSystemEvent) -&gt; None</b></dt> 
<dd>Catch-all event handler.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>event</b> (<b>FileSystemEvent</b>) -- The event object representing the file system event.</dd>
</dl>
<h2>CONTRIBUTING</h2>
<p>Welcome hacker! So you have got something you would like to see in <b>watchdog</b>? Whee. This document will help you get started.</p> <h3>Important URLs</h3>
<p><b>watchdog</b> uses git &lt;https://git-scm.org/&gt; to track code history and hosts its code repository &lt;https://github.com/gorakhargosh/watchdog&gt; at github &lt;https://github.com/&gt;. The issue tracker &lt;https://github.com/gorakhargosh/watchdog/issues&gt; is where you can file bug reports and request features or enhancements to <b>watchdog</b>.</p> <h3>Before you start</h3>
<p>Ensure your system has the following programs and libraries installed before beginning to hack:</p> <dl> 
<dt>1.</dt> 
<dd>Python &lt;https://python.org&gt;</dd> 
<dt>2.</dt> 
<dd>git &lt;https://git-scm.org/&gt;</dd> 
<dt>3.</dt> 
<dd>XCode &lt;https://developer.apple.com/technologies/tools/xcode.html&gt; (on macOS)</dd>
</dl><h3>Setting up the Work Environment</h3>
<p>Steps to setting up a clean environment:</p> <dl> 
<dt>1.</dt> 
<dd>Fork the code repository &lt;https://github.com/gorakhargosh/watchdog&gt; into your github &lt;https://github.com/&gt; account.</dd> 
<dt>2.</dt> 
<dd>Clone fork and create virtual environment:</dd>
</dl>
<pre>$ git clone https://github.com/gorakhargosh/watchdog.git
$ cd watchdog
$ python -m venv venv
</pre>
<dl> 
<dt>3.</dt> 
<dd>Linux</dd>
</dl>
<pre>$ . venv/bin/activate
(venv)$ python -m pip instal -e '.'
</pre>
<dl> 
<dt>4.</dt> 
<dd>Windows</dd>
</dl>
<pre>&gt; venv\Scripts\activate
(venv)&gt; python -m pip instal -e '.'
</pre>
<p>That's it with the setup. Now you're ready to hack on <b>watchdog</b>.</p>
<p>Happy hacking!</p>
<p>Found a bug in or want a feature added to <b>watchdog</b>? You can fork the official code repository &lt;https://github.com/gorakhargosh/watchdog&gt; or file an issue ticket at the issue tracker &lt;https://github.com/gorakhargosh/watchdog/issues&gt;. You may also want to refer to Contributing for information about contributing code or documentation to <b>watchdog</b>.</p> <ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Yesudeep Mangalapilly, Mickaël Schoentgen, and contributors</p> <h2>Copyright</h2>
<p>2010-2024, Yesudeep Mangalapilly, Mickaël Schoentgen, and contributors</p>
