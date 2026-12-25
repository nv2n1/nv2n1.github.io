---

title: "ncdu(1)"
name: "ncdu"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncdu/"
description: "ncdu – NCurses Disk Usage"
---

<p><code>ncdu</code> – NCurses Disk Usage</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ncdu</code></td> <td>[<code>-f</code> <var>file</var>] [<code>-o</code> <var>file</var>] [<code>-e</code>, <code>--extended</code>, <code>--no-extended</code>] [<code>--ignore-config</code>] [<code>-x</code>, <code>--one-file-system</code>, <code>--cross-file-system</code>] [<code>--exclude</code> <var>pattern</var>] [<code>-X</code>, <code>--exclude-from</code> <var>file</var>] [<code>--include-caches</code>, <code>--exclude-caches</code>] [<code>-L</code>, <code>--follow-symlinks</code>, <code>--no-follow-symlinks</code>] [<code>--include-kernfs</code>, <code>--exclude-kernfs</code>] [<code>--exclude-firmlinks</code>, <code>--follow-firmlinks</code>] [<code>-0</code>, <code>-1</code>, <code>-2</code>] [<code>-q</code>, <code>--slow-ui-updates</code>, <code>--fast-ui-updates</code>] [<code>--enable-shell</code>, <code>--disable-shell</code>] [<code>--enable-delete</code>, <code>--disable-delete</code>] [<code>--enable-refresh</code>, <code>--disable-refresh</code>] [<code>-r</code>] [<code>--si</code>, <code>--no-si</code>] [<code>--disk-usage</code>, <code>--apparent-size</code>] [<code>--show-hidden</code>, <code>--hide-hidden</code>] [<code>--show-itemcount</code>, <code>--hide-itemcount</code>] [<code>--show-mtime</code>, <code>--hide-mtime</code>] [<code>--show-graph</code>, <code>--hide-graph</code>] [<code>--show-percent</code>, <code>--hide-percent</code>] [<code>--graph-style</code> <var>hash</var> | <var>half-block</var> | <var>eighth-block</var>] [<code>--sort</code> <var>column</var>] [<code>--enable-natsort</code>, <code>--disable-natsort</code>] [<code>--group-directories-first</code>, <code>--no-group-directories-first</code>] [<code>--confirm-quit</code>, <code>--no-confirm-quit</code>] [<code>--confirm-delete</code>, <code>--no-confirm-delete</code>] [<code>--color</code> <var>off</var> | <var>dark</var> | <var>dark-bg</var>] [<var>path</var>]</td> </tr>
</table><table> <tr> <td><code>ncdu</code></td> <td>[<code>-h</code>, <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>ncdu</code></td> <td>[<code>-v</code>, <code>-V</code>, <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ncdu</code> (NCurses Disk Usage) is an interactive curses-based version of the well-known <a href="/docs/linux/man/1-du/">du</a>(1), and provides a fast way to see what directories are using your disk space.</p> <h2>OPTIONS</h2> <h3>Mode Selection</h3>
<dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print a short help message and quit.</dd> 
<dt><code>-v</code>, <code>-V</code>, <code>--version</code></dt> 
<dd>Print version and quit.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>Load the given file, which has earlier been created with the <code>-o</code> flag. If <var>file</var> is equivalent to '-', the file is read from standard input. <p>For the sake of preventing a screw-up, the current version of <code>ncdu</code> will assume that the directory information in the imported file does not represent the filesystem on which the file is being imported. That is, the refresh, file deletion and shell spawning options in the browser will be disabled.</p> </dd> 
<dt><var>dir</var></dt> 
<dd>Scan the given directory.</dd> 
<dt><code>-o</code> <var>file</var></dt> 
<dd>Export all necessary information to <var>file</var> instead of opening the browser interface. If <var>file</var> is '-', the data is written to standard output. See the examples section below for some handy use cases. <p>Be warned that the exported data may grow quite large when exporting a directory with many files. 10.000 files will get you an export in the order of 600 to 700 KiB uncompressed, or a little over 100 KiB when compressed with gzip. This scales linearly, so be prepared to handle a few tens of megabytes when dealing with millions of files.</p> </dd> 
<dt><code>-e</code>, <code>--extended</code>, <code>--no-extended</code></dt> 
<dd>Enable/disable extended information mode. This will, in addition to the usual file information, also read the ownership, permissions and last modification time for each file. This will result in higher memory usage (by roughly ~30%) and in a larger output file when exporting. <p>When using the file export/import function, this flag should be added both when exporting (to make sure the information is added to the export) and when importing (to read this extra information in memory). This flag has no effect when importing a file that has been exported without the extended information.</p> <p>This enables viewing and sorting by the latest child mtime, or modified time, using 'm' and 'M', respectively.</p> </dd> 
<dt><code>--ignore-config</code></dt> 
<dd>Do not attempt to load any configuration files.</dd>
</dl> <h3>Scan Options</h3>
<p>These options affect the scanning progress, they have no effect when importing directory information from a file.</p>
<dl> 
<dt><code>-x</code>, <code>--one-file-system</code></dt> 
<dd>Do not cross filesystem boundaries, i.e. only count files and directories on the same filesystem as the directory being scanned.</dd> 
<dt><code>--cross-file-system</code></dt> 
<dd>Do cross filesystem boundaries. This is the default, but can be specified to overrule a previously configured <code>-x</code>.</dd> 
<dt><code>--exclude</code> <var>pattern</var></dt> 
<dd>Exclude files that match <var>pattern</var>. The files are still displayed by default, but are not counted towards the disk usage statistics. This argument can be added multiple times to add more patterns.</dd> 
<dt><code>-X</code>, <code>--exclude-from</code> <var>file</var></dt> 
<dd>Exclude files that match any pattern in <var>file</var>. Patterns should be separated by a newline.</dd> 
<dt><code>--include-caches</code>, <code>--exclude-caches</code></dt> 
<dd>Include (default) or exclude directories containing CACHEDIR.TAG. Excluded cache directories are still displayed, but their contents will not be scanned or counted towards the disk usage statistics. <a href="https://bford.info/cachedir/">https://bford.info/cachedir/</a></dd> 
<dt><code>-L</code>, <code>--follow-symlinks</code>, <code>--no-follow-symlinks</code></dt> 
<dd>Follow (or not) symlinks and count the size of the file they point to. This option does not follow symlinks to directories and will cause each symlinked file to count as a unique file. This is different from how hard links are handled. The exact counting behavior of this flag is subject to change in the future.</dd> 
<dt><code>--include-kernfs</code>, <code>--exclude-kernfs</code></dt> 
<dd>(Linux only) Include (default) or exclude Linux pseudo filesystems such as /proc (procfs) and /sys (sysfs). <p>The complete list of currently known pseudo filesystems is: binfmt, bpf, cgroup, cgroup2, debug, devpts, proc, pstore, security, selinux, sys, trace.</p> </dd> 
<dt><code>--exclude-firmlinks</code>, <code>--follow-firmlinks</code></dt> 
<dd>(MacOS only) Exclude or follow firmlinks.</dd>
</dl> <h3>Interface Options</h3>
<dl> 
<dt><code>-0</code></dt> 
<dd>Don't give any feedback while scanning a directory or importing a file, except when a fatal error occurs. Ncurses will not be initialized until the scan is complete. When exporting the data with <code>-o</code>, ncurses will not be initialized at all. This option is the default when exporting to standard output.</dd> 
<dt><code>-1</code></dt> 
<dd>Write progress information to the terminal, but don't open a full-screen ncurses interface. This option is the default when exporting to a file. <p>In some cases, the ncurses browser interface which you'll see after the scan/import is complete may look garbled when using this option. If you're not exporting to a file, <code>-2</code> is usually a better choice.</p> </dd> 
<dt><code>-2</code></dt> 
<dd>Show a full-screen ncurses interface while scanning a directory or importing a file. This is the only interface that provides feedback on any non-fatal errors while scanning.</dd> 
<dt><code>-q</code>, <code>--slow-ui-updates</code>, <code>--fast-ui-updates</code></dt> 
<dd>Change the UI update interval while scanning or importing. <code>ncdu</code> updates the screen 10 times a second by default (with <code>--fast-ui-updates</code> ), this can be decreased to once every 2 seconds with <code>-q</code> or <code>--slow-ui-updates</code>. This option can be used to save bandwidth over remote connections. This option has no effect in combination with <code>-0</code>.</dd> 
<dt><code>--enable-shell</code>, <code>--disable-shell</code></dt> 
<dd>Enable or disable shell spawning from the file browser. This feature is enabled by default when scanning a live directory and disabled when importing from file.</dd> 
<dt><code>--enable-delete</code>, <code>--disable-delete</code></dt> 
<dd>Enable or disable the built-in file deletion feature. This feature is enabled by default when scanning a live directory and disabled when importing from file. Explicitly disabling the deletion feature can work as a safeguard to prevent accidental data loss.</dd> 
<dt><code>--enable-refresh</code>, <code>--disable-refresh</code></dt> 
<dd>Enable or disable directory refreshing from the file browser. This feature is enabled by default when scanning a live directory and disabled when importing from file.</dd> 
<dt><code>-r</code></dt> 
<dd>Read-only mode. When given once, this is an alias for <code>--disable-delete</code>, when given twice it will also add <code>--disable-shell</code>, thus ensuring that there is no way to modify the file system from within <code>ncdu</code>.</dd> 
<dt><code>--si</code>, <code>--no-si</code></dt> 
<dd>List sizes using base 10 prefixes, that is, powers of 1000 (kB, MB, etc), as defined in the International System of Units (SI), instead of the usual base 2 prefixes (KiB, MiB, etc).</dd> 
<dt><code>--disk-usage</code>, <code>--apparent-size</code></dt> 
<dd>Select whether to display disk usage (default) or apparent sizes. Can also be toggled in the file browser with the 'a' key.</dd> 
<dt><code>--show-hidden</code>, <code>--hide-hidden</code></dt> 
<dd>Show (default) or hide &quot;hidden&quot; and excluded files. Can also be toggled in the file browser with the 'e' key.</dd> 
<dt><code>--show-itemcount</code>, <code>--hide-itemcount</code></dt> 
<dd>Show or hide (default) the item counts column. Can also be toggled in the file browser with the 'c' key.</dd> 
<dt><code>--show-mtime</code>, <code>--hide-mtime</code></dt> 
<dd>Show or hide (default) the last modification time column. Can also be toggled in the file browser with the 'm' key. This option is ignored when not in extended mode, see <code>-e</code>.</dd> 
<dt><code>--show-graph</code>, <code>--hide-graph</code></dt> 
<dd>Show (default) or hide the relative size bar column. Can also be toggled in the file browser with the 'g' key.</dd> 
<dt><code>--show-percent</code>, <code>--hide-percent</code></dt> 
<dd>Show (default) or hide the relative size percent column. Can also be toggled in the file browser with the 'g' key.</dd> 
<dt><code>--graph-style</code> <var>hash</var> | <var>half-block</var> | <var>eighth-block</var></dt> 
<dd>Change the way that the relative size bar column is drawn. Recognized values are <var>hash</var> to draw ASCII '#' characters (default and most portable), <var>half-block</var> to use half-block drawing characters or <var>eighth-block</var> to use eighth-block drawing characters. Eighth-block characters are the most precise but may not render correctly in all terminals.</dd> 
<dt><code>--sort</code> <var>column</var></dt> 
<dd>Change the default column to sort on. Accepted values are <var>disk-usage</var> (the default), <var>name</var>, <var>apparent-size</var>, <var>itemcount</var> or <var>mtime</var>. The latter only makes sense in extended mode, see <code>-e</code>. <p>The column name can be suffixed with <code>-asc</code> or <code>-desc</code> to change the order to ascending or descending, respectively. For example, <code>--sort=name-desc</code> to sort by name in descending order.</p> </dd> 
<dt><code>--enable-natsort</code>, <code>--disable-natsort</code></dt> 
<dd>Enable (default) or disable natural sort when sorting by file name.</dd> 
<dt><code>--group-directories-first</code>, <code>--no-group-directories-first</code></dt> 
<dd>Sort (or not) directories before files.</dd> 
<dt><code>--confirm-quit</code>, <code>--no-confirm-quit</code></dt> 
<dd>Require a confirmation before quitting ncdu. Can be helpful when you accidentally press 'q' during or after a very long scan.</dd> 
<dt><code>--confirm-delete</code>, <code>--no-confirm-delete</code></dt> 
<dd>Require a confirmation before deleting a file or directory. Enabled by default, but can be disabled if you're absolutely sure you won't accidentally press 'd'.</dd> 
<dt><code>--color</code> <var>off</var> | <var>dark</var> | <var>dark-bg</var></dt> 
<dd>Set the color scheme. The following schemes are recognized: <var>off</var> to disable colors, <var>dark</var> for a color scheme intended for dark backgrounds and <var>dark-bg</var> for a variation of the <var>dark</var> color scheme that also works in terminals with a light background. <p>The default is <var>off</var>.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p><code>ncdu</code> can be configured by placing command-line options in /etc/ncdu.conf or $HOME/.config/ncdu/config. If both files exist, the system configuration will be loaded before the user configuration, allowing users to override options set in the system configuration. Options given on the command line will override options set in the configuration files. The files will not be read at all when <code>--ignore-config</code> is given on the command line.</p>
<p>The configuration file format is simply one command line option per line. Lines starting with '#' are ignored. A line can be prefixed with '@' to suppress errors while parsing the option. Example configuration file:</p> <pre># Always enable extended mode
-e

# Disable file deletion
--disable-delete

# Exclude .git directories
--exclude .git

# Read excludes from ~/.ncduexcludes, ignore error if the file does not exist
@--exclude-from ~/.ncduexcludes</pre> <h2>KEYS</h2>
<dl> 
<dt>?</dt> 
<dd>Open help + keys + about screen</dd> 
<dt>up, down, j, k</dt> 
<dd>Cycle through the items</dd> 
<dt>right, enter, l</dt> 
<dd>Open selected directory</dd> 
<dt>left, &lt;, h</dt> 
<dd>Go to parent directory</dd> 
<dt>n</dt> 
<dd>Order by filename (press again for descending order)</dd> 
<dt>s</dt> 
<dd>Order by filesize (press again for descending order)</dd> 
<dt>C</dt> 
<dd>Order by number of items (press again for descending order)</dd> 
<dt>a</dt> 
<dd>Toggle between showing disk usage and showing apparent size.</dd> 
<dt>M</dt> 
<dd>Order by latest child mtime, or modified time (press again for descending order). Requires the <code>-e</code> flag.</dd> 
<dt>d</dt> 
<dd>Delete the selected file or directory. An error message will be shown when the contents of the directory do not match or do not exist anymore on the filesystem.</dd> 
<dt>t</dt> 
<dd>Toggle dirs before files when sorting.</dd> 
<dt>g</dt> 
<dd>Toggle between showing percentage, graph, both, or none. Percentage is relative to the size of the current directory, graph is relative to the largest item in the current directory.</dd> 
<dt>c</dt> 
<dd>Toggle display of child item counts.</dd> 
<dt>m</dt> 
<dd>Toggle display of latest child mtime, or modified time. Requires the <code>-e</code> flag.</dd> 
<dt>e</dt> 
<dd>Show/hide 'hidden' or 'excluded' files and directories. Be aware that even if you can't see the hidden files and directories, they are still there and they are still included in the directory sizes. If you suspect that the totals shown at the bottom of the screen are not correct, make sure you haven't enabled this option.</dd> 
<dt>i</dt> 
<dd>Show information about the current selected item.</dd> 
<dt>r</dt> 
<dd>Refresh/recalculate the current directory.</dd> 
<dt>b</dt> 
<dd>Spawn shell in current directory. <p><code>ncdu</code> determines your preferred shell from the <code>NCDU_SHELL</code> or <code>SHELL</code> environment variable (in that order), or calls /bin/sh if neither are set. This allows you to also configure another command to be run when he 'b' key is pressed. For example, to spawn the vifm(1) file manager instead of a shell, run <code>ncdu</code> as follows:</p> <p><code>NCDU_SHELL=vifm ncdu</code></p> The <code>NCDU_LEVEL</code> environment variable is set or incremented before spawning the shell, allowing you to detect if your shell is running from within <code>ncdu</code>. This can be useful to avoid nesting multiple instances, although <code>ncdu</code> itself does not (currently) warn about or prevent this situation.</dd> 
<dt>q</dt> 
<dd>Quit</dd>
</dl> <h2>FILE FLAGS</h2>
<p>Entries in the browser interface may be prefixed by a one-character flag. These flags have the following meaning:</p>
<dl> 
<dt>!</dt> 
<dd>An error occurred while reading this directory.</dd> 
<dt>.</dt> 
<dd>An error occurred while reading a subdirectory, so the indicated size may not be correct.</dd> 
<dt>&lt;</dt> 
<dd>File or directory is excluded from the statistics by using exclude patterns.</dd> 
<dt>&gt;</dt> 
<dd>Directory is on another filesystem.</dd> 
<dt>^</dt> 
<dd>Directory is excluded from the statistics due to being a Linux pseudo filesystem.</dd> 
<dt>@</dt> 
<dd>This is neither a file nor a folder (symlink, socket, ...).</dd> 
<dt>H</dt> 
<dd>Same file was already counted (hard link).</dd> 
<dt>e</dt> 
<dd>Empty directory.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To scan and browse the directory you're currently in, all you need is a simple:</p>
<p><code>ncdu</code></p><p>To scan a full filesystem, for example your root filesystem, you'll want to use <code>-x</code>:</p><p><code>ncdu -x /</code></p>
<p>Since scanning a large directory may take a while, you can scan a directory and export the results for later viewing:</p> <pre>ncdu -1xo- / | gzip &gt;export.gz
# ...some time later:
zcat export.gz | ncdu -f-</pre><p>To export from a cron job, make sure to replace <code>-1</code> with <code>-0</code> to suppress unnecessary progress output.</p><p>You can also export a directory and browse it once scanning is done:</p>
<p><code>ncdu -o- | tee export.file | ./ncdu -f-</code></p><p>The same is possible with gzip compression, but is a bit kludgey:</p><p><code>ncdu -o- | gzip | tee export.gz | gunzip | ./ncdu -f-</code></p>
<p>To scan a system remotely, but browse through the files locally:</p>
<p><code>ssh -C user@system ncdu -o- / | ./ncdu -f-</code></p><p>The <code>-C</code> option to ssh enables compression, which will be very useful over slow links. Remote scanning and local viewing has two major advantages when compared to running <code>ncdu</code> directly on the remote system: You can browse through the scanned directory on the local system without any network latency, and <code>ncdu</code> does not keep the entire directory structure in memory when exporting, so this won't consume much memory on the remote system.</p><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-du/">du</a>(1), <a href="/docs/linux/man/1-tree/">tree</a>(1).</p>
<p><code>ncdu</code> has a website: <a href="https://dev.yorhel.nl/ncdu">https://dev.yorhel.nl/ncdu</a></p> <h2>AUTHORS</h2>
<p>Written by Yorhel &lt;<a href="mailto:projects@yorhel.nl">projects@yorhel.nl</a>&gt;</p> <h2>BUGS</h2>
<p>Directory hard links are not supported. They are not detected as being hard links, and will thus get scanned and counted multiple times.</p>
<p>Some minor glitches may appear when displaying filenames that contain multibyte or multicolumn characters.</p>
<p>All sizes are internally represented as a signed 64bit integer. If you have a directory larger than 8 EiB minus one byte, ncdu will clip its size to 8 EiB minus one byte. When deleting or refreshing items in a directory with a clipped size, the resulting sizes will be incorrect. Item counts are stored in a 32-bit integer without overflow detection. If you have a directory with more than 2 billion files, quite literally anything can happen.</p>
<p>On macOS 10.15 and later, running ncdu on the root directory without <code>--exclude-firmlinks</code> may cause directories to be scanned and counted multiple times. Firmlink cycles are not detected, so it may also cause <code>ncdu</code> to get stuck in an infinite loop and eventually run out of memory.</p>
<p>Please report any other bugs you may find at the bug tracker, which can be found on the web site at <a href="https://dev.yorhel.nl/ncdu">https://dev.yorhel.nl/ncdu</a></p>
