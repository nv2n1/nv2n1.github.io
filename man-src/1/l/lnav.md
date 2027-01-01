---

title: "lnav(1)"
name: "lnav"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lnav/"
description: "lnav – log file viewer for the terminal"
---

<p>lnav – log file viewer for the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>lnav [options] [logfile1 logfile2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>The Logfile Navigator, lnav, is a log file viewer for the terminal. Given a set of files/directories, lnav will:</p>
<dl> 
<dt>- decompress as needed;</dt> 
 
<dt>- detect their format;</dt> 
 
<dt>- merge the files together by time into a single view;</dt> 
 
<dt>- tail the files, follow renames, find new files in directories;</dt> 
 
<dt>- build an index of errors and warnings;</dt> 
 
<dt>- pretty-print JSON-lines.</dt> 

</dl> <h2>KEY BINDINGS</h2>
<dl> 
<dt>?</dt> 
<dd>View/leave the online help text.</dd> 
<dt>q</dt> 
<dd>Quit the program.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>-H</b></dt> 
<dd>Display the internal help text.</dd> 
<dt><b>-I</b> path</dt> 
<dd>Add the given configuration directory to the search path.</dd> 
<dt><b>-W</b></dt> 
<dd>Print warnings related to lnav's configuration.</dd> 
<dt><b>-u</b></dt> 
<dd>Update formats installed from git repositories.</dd> 
<dt><b>-d</b> file</dt> 
<dd>Write debug messages to the given file.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-r</b></dt> 
<dd>Recursively load files from the given directories.</dd> 
<dt><b>-R</b></dt> 
<dd>Load older rotated log files as well.</dd> 
<dt><b>-c</b> cmd</dt> 
<dd>Execute a command after the files have been loaded.</dd> 
<dt><b>-f</b> path</dt> 
<dd>Execute the commands in the given file.</dd> 
<dt><b>-e</b> cmd</dt> 
<dd>Execute a shell command-line.</dd> 
<dt><b>-t</b></dt> 
<dd>Prepend timestamps to the lines of data being read in on the standard input.</dd> 
<dt><b>-n</b></dt> 
<dd>Run without the curses UI. (headless mode)</dd> 
<dt><b>-N</b></dt> 
<dd>Do not open the default syslog file if no files are given.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Do not print the log messages after executing all of the commands.</dd>
</dl> <h3>Optional arguments:</h3>
<dl> 
<dt>logfile1</dt> 
<dd>The log files or directories to view. If a directory is given, all of the files in the directory will be loaded.</dd>
</dl> <h2>MANAGEMENT-MODE OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Install the given format files in the $HOME/.lnav/formats/installed directory and exit.</dd> 
<dt><b>-m</b></dt> 
<dd>Switch to the management command-line mode. This mode is used to work with lnav's configuration.</dd> 
<dt><b>-C</b></dt> 
<dd>Check the configuration and exit. The log format files will be loaded and checked. Any files given on the command-line will be loaded checked to make sure they match a log format.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To load and follow the syslog file:</p>

<pre>    lnav
</pre>
<p>To load all of the files in /var/log:</p>

<pre>    lnav /var/log
</pre>
<p>To watch the output of make with timestamps prepended:</p>

<pre>    make 2&gt;&amp;1 | lnav -t
</pre> <h2>AUTHOR</h2>
<p>This manual page was written by Salvatore Bonaccorso &lt;carnil@debian.org&gt; for the Debian system (but may be used by others).</p>
