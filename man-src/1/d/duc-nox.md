---
title: "duc-nox(1)"
name: "duc-nox"
section: "1"
letter: "d"
url: "/docs/linux/man/1-duc-nox/"
description: "duc – index, query and graph disk usage"
---

<p><b>duc</b> - index, query and graph disk usage</p> <h2>SYNOPSIS</h2>
<pre><code>duc subcommand options</code></pre><h2>DESCRIPTION</h2>
<p>Duc is a collection of tools for inspecting and visualizing disk usage.</p>
<p>Duc maintains an indexed database of accumulated sizes of directories of your file system, and allows you to query this database with some tools, or create fancy sunburst graphs to show you where your bytes are.</p>
<p>Duc scales quite well, it has been tested on systems with more then 500 million files and several petabytes of storage.</p> <h2>USAGE</h2>
<p>Duc comes with a command line tool called <b>duc</b>, which is used to create, maintain and query the disk usage database. run <b>duc help</b> to get a list of available commands. <b>duc help &lt;subcommand&gt;</b> describes the usage of a specific subcommand. Run <b>duc help --all</b> for an extensive list of all commands and their options.</p>
<p>Some commands might not be available on your system, depending on the exact configuration chosen when building Duc. (For example, the <b>duc gui</b> command is not available in the <b>duc-nox</b> package on Debian and Ubuntu)</p>
<p>Duc allows any option to be placed either on the command line or in a configuration file. Options on the command line are preceded by a double-leading-dash (<b>--option</b>), some options have a corresponding short option which can be used as well with a single leading dash. (<b>-o</b>)</p>
<p>At startup duc tries to read its configuration from three locations in this particular order: <b>/etc/ducrc</b>, <b>~/.config/duc/ducrc</b>, <b>~/.ducrc</b> and <b>./.ducrc</b>.</p>
<p>A configuration file consists of sections and parameters. The section names correspond to the duc subcommands for which the parameters in that section apply. A section begins with the name of the section in square brackets and continues until the next section begins. Sections contain parameters, one per line, which consist of a single option name for boolean flags, or an option name and a value for options which take a value. See the EXAMPLES section for an example of the configuration file format.</p> <h2>CREATING THE INDEX</h2>
<p>Duc needs an index file of the file system before it is able to show any information. To create the index, run the <b>duc index</b> command. For example, to create an index of your home directory run <b>duc index ~</b></p>
<dl> 
 
<dd> <pre>$ duc index /usr
Skipping lost+found: Permission denied
Indexed 333823 files and 48200 directories, (35.0GB total) in 1 seconds</pre> </dd> 
 

</dl>
<p>The default location of the database is <b>$HOME/.duc.db</b>. To use a different database location, use the DUC_DATABASE environment variable or specify the database location with the --database argument.</p>
<p>You can run <b>duc index</b> at any time later to rebuild the index.</p>
<p>By default Duc indexes all directories it encounters during file system traversal, including special file systems like /proc and /sys, and network file systems like NFS or Samba mounts. There are a few options to select what parts of your filesystem you want to include or exclude from the scan, check the documentation below for the options --one-file-system, --exclude, --fs-exclude and --fs-include for more details.</p> <h2>QUERYING THE INDEX</h2>
<p>Duc has various subcommands for querying or exploring the index: (Note that depending on your configuration, some of these commands might not be available)</p>
<dl> 
<dt>○</dt> 
<dd><b>duc info</b> shows a list of available directory trees in the database, and the time and date of the last scan.</dd> 
<dt>○</dt> 
<dd><b>duc ls</b> lists all files and directories under the given path on the console.</dd> 
<dt>○</dt> 
<dd><b>duc ui</b> runs a ncurses based console user interface for exploring the file system usage.</dd> 
<dt>○</dt> 
<dd><b>duc gui</b> starts a graphical (X11) interface representing the file system in a sunburst graph. Click on a directory to redraw the graph from the perspective of the selected directory. Click in the center of the graph to go up one directory in the tree.</dd> 
 

</dl> <h2>OPTIONS</h2>
<p>This section list all available subcommands and describes their usage and options.</p> <h3>Global options</h3>
<p>These options apply to all Duc subcommands:</p>
<dl> 
<dt><b>--debug</b></dt> 
<dd>increase verbosity to debug level</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>quiet mode, do not print any warning</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>duc help</h3>
<p>Options for command <b>duc help [options]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>show complete help for all commands</dd>
</dl> <h3>duc index</h3>
<p>The 'index' subcommand performs a recursive scan of the given paths on the filesystem and calculates the inclusive size of all directories. The results are written to the index, and can later be queried by one of the other duc tools.</p>
<p>Options for command <b>duc index [options] PATH ...</b>:</p>
<dl> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>use database file VAL</dd> 
<dt><b>-e</b>, <b>--exclude=VAL</b></dt> 
<dd>exclude files matching VAL</dd> 
<dt><b>-H</b>, <b>--check-hard-links</b></dt> 
<dd>count hard links only once. if two or more hard links point to the same file, only one of the hard links is displayed and counted</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>force writing in case of corrupted db</dd> 
<dt><b>--fs-exclude=VAL</b></dt> 
<dd>exclude file system type VAL during indexing. VAL is a comma separated list of file system types as found in your systems fstab, for example ext3,ext4,dosfs</dd> 
<dt><b>--fs-include=VAL</b></dt> 
<dd>include file system type VAL during indexing. VAL is a comma separated list of file system types as found in your systems fstab, for example ext3,ext4,dosfs</dd> 
<dt><b>--hide-file-names</b></dt> 
<dd>hide file names in index (privacy). the names of directories will be preserved, but the names of the individual files will be hidden</dd> 
<dt><b>-U</b>, <b>--uid=VAL</b></dt> 
<dd>limit index to only files/dirs owned by uid</dd> 
<dt><b>-u</b>, <b>--username=VAL</b></dt> 
<dd>limit index to only files/dirs owned by username</dd> 
<dt><b>-m</b>, <b>--max-depth=VAL</b></dt> 
<dd>limit directory names to given depth. when this option is given duc will traverse the complete file system, but will only the first VAL levels of directories in the database to reduce the size of the index</dd> 
<dt><b>-x</b>, <b>--one-file-system</b></dt> 
<dd>skip directories on different file systems</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>show progress during indexing</dd> 
<dt><b>--dry-run</b></dt> 
<dd>do not update database, just crawl</dd> 
<dt><b>--uncompressed</b></dt> 
<dd>do not use compression for database. Duc enables compression if the underlying database supports this. This reduces index size at the cost of slightly longer indexing time</dd>
</dl> <h3>duc info</h3>
<p>Options for command <b>duc info [options]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>show apparent instead of actual file size</dd> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd>
</dl> <h3>duc ls</h3>
<p>The 'ls' subcommand queries the duc database and lists the inclusive size of all files and directories on the given path. If no path is given the current working directory is listed.</p>
<p>Options for command <b>duc ls [options] [PATH]...</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>show apparent instead of actual file size</dd> 
<dt><b>--ascii</b></dt> 
<dd>use ASCII characters instead of UTF-8 to draw tree</dd> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>-F</b>, <b>--classify</b></dt> 
<dd>append file type indicator (one of */) to entries</dd> 
<dt><b>-c</b>, <b>--color</b></dt> 
<dd>colorize output (only on ttys)</dd> 
<dt><b>--count</b></dt> 
<dd>show number of files instead of file size</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>-D</b>, <b>--directory</b></dt> 
<dd>list directory itself, not its contents</dd> 
<dt><b>--dirs-only</b></dt> 
<dd>list only directories, skip individual files</dd> 
<dt><b>--full-path</b></dt> 
<dd>show full path instead of tree in recursive view</dd> 
<dt><b>-g</b>, <b>--graph</b></dt> 
<dd>draw graph with relative size for each entry</dd> 
<dt><b>-l</b>, <b>--levels=VAL</b></dt> 
<dd>traverse up to ARG levels deep [4]</dd> 
<dt><b>-n</b>, <b>--name-sort</b></dt> 
<dd>sort output by name instead of by size</dd> 
<dt><b>-R</b>, <b>--recursive</b></dt> 
<dd>recursively list subdirectories</dd>
</dl> <h3>duc xml</h3>
<p>Options for command <b>duc xml [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>interpret min_size/-s value as apparent size</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>-x</b>, <b>--exclude-files</b></dt> 
<dd>exclude file from xml output, only include directories</dd> 
<dt><b>-s</b>, <b>--min_size=VAL</b></dt> 
<dd>specify min size for files or directories</dd>
</dl> <h3>duc json</h3>
<p>Options for command <b>duc json [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>interpret min_size/-s value as apparent size</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>-x</b>, <b>--exclude-files</b></dt> 
<dd>exclude file from json output, only include directories</dd> 
<dt><b>-s</b>, <b>--min_size=VAL</b></dt> 
<dd>specify min size for files or directories</dd>
</dl> <h3>duc graph</h3>
<p>The 'graph' subcommand queries the duc database and generates a sunburst graph showing the disk usage of the given path. If no path is given a graph is created for the current working directory.</p>
<p>By default the graph is written to the file 'duc.png', which can be overridden by using the -o/--output option. The output can be sent to stdout by using the special file name '-'.</p>
<p>Options for command <b>duc graph [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>Show apparent instead of actual file size</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>--count</b></dt> 
<dd>show number of files instead of file size</dd> 
<dt><b>--dpi=VAL</b></dt> 
<dd>set destination resolution in DPI [96.0]</dd> 
<dt><b>-f</b>, <b>--format=VAL</b></dt> 
<dd>select output format <i>png|svg|pdf|html</i> [png]</dd> 
<dt><b>--fuzz=VAL</b></dt> 
<dd>use radius fuzz factor when drawing graph [0.7]</dd> 
<dt><b>--gradient</b></dt> 
<dd>draw graph with color gradient</dd> 
<dt><b>-l</b>, <b>--levels=VAL</b></dt> 
<dd>draw up to ARG levels deep [4]</dd> 
<dt><b>-o</b>, <b>--output=VAL</b></dt> 
<dd>output file name [duc.png]</dd> 
<dt><b>--palette=VAL</b></dt> 
<dd>select palette. available palettes are: size, rainbow, greyscale, monochrome, classic</dd> 
<dt><b>--ring-gap=VAL</b></dt> 
<dd>leave a gap of VAL pixels between rings</dd> 
<dt><b>-s</b>, <b>--size=VAL</b></dt> 
<dd>image size [800]</dd>
</dl> <h3>duc cgi</h3>
<p>Options for command <b>duc cgi [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>Show apparent instead of actual file size</dd> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>--count</b></dt> 
<dd>show number of files instead of file size</dd> 
<dt><b>--css-url=VAL</b></dt> 
<dd>url of CSS style sheet to use instead of default CSS</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>--dpi=VAL</b></dt> 
<dd>set destination resolution in DPI [96.0]</dd> 
<dt><b>--footer=VAL</b></dt> 
<dd>select HTML file to include as footer</dd> 
<dt><b>--fuzz=VAL</b></dt> 
<dd>use radius fuzz factor when drawing graph [0.7]</dd> 
<dt><b>--gradient</b></dt> 
<dd>draw graph with color gradient</dd> 
<dt><b>--header=VAL</b></dt> 
<dd>select HTML file to include as header</dd> 
<dt><b>-l</b>, <b>--levels=VAL</b></dt> 
<dd>draw up to ARG levels deep [4]</dd> 
<dt><b>--list</b></dt> 
<dd>generate table with file list</dd> 
<dt><b>--palette=VAL</b></dt> 
<dd>select palette. available palettes are: size, rainbow, greyscale, monochrome, classic</dd> 
<dt><b>--ring-gap=VAL</b></dt> 
<dd>leave a gap of VAL pixels between rings</dd> 
<dt><b>-s</b>, <b>--size=VAL</b></dt> 
<dd>image size [800]</dd> 
<dt><b>--tooltip</b></dt> 
<dd>enable tooltip when hovering over the graph. enabling the tooltip will cause an asynchronous HTTP request every time the mouse is moved and can greatly increase the HTTP traffic to the web server</dd>
</dl> <h3>duc gui</h3>
<p>The 'gui' subcommand queries the duc database and runs an interactive graphical utility for exploring the disk usage of the given path. If no path is given the current working directory is explored.</p>
<p>The following keys can be used to navigate and alter the graph:</p>
<dl> 
 
<dd> <pre>+           increase maximum graph depth
-           decrease maximum graph depth
0           Set default graph depth
a           Toggle between apparent and actual disk usage
b           Toggle between exact byte count and abbreviated sizes
c           Toggle between file size and file count
f           toggle graph fuzz
g           toggle graph gradient
p           toggle palettes
backspace   go up one directory</pre> </dd> 
 

</dl>
<p>Options for command <b>duc gui [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>show apparent instead of actual file size</dd> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>--count</b></dt> 
<dd>show number of files instead of file size</dd> 
<dt><b>--dark</b></dt> 
<dd>use dark background color</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>--fuzz=VAL</b></dt> 
<dd>use radius fuzz factor when drawing graph</dd> 
<dt><b>--gradient</b></dt> 
<dd>draw graph with color gradient</dd> 
<dt><b>-l</b>, <b>--levels=VAL</b></dt> 
<dd>draw up to VAL levels deep [4]</dd> 
<dt><b>--palette=VAL</b></dt> 
<dd>select palette. available palettes are: size, rainbow, greyscale, monochrome, classic</dd> 
<dt><b>--ring-gap=VAL</b></dt> 
<dd>leave a gap of VAL pixels between rings</dd>
</dl> <h3>duc ui</h3>
<p>The 'ui' subcommand queries the duc database and runs an interactive ncurses utility for exploring the disk usage of the given path. If no path is given the current working directory is explored.</p>
<p>The following keys can be used to navigate and alter the file system:</p>
<dl> 
 
<dd> <pre>up, pgup, j:     move cursor up
down, pgdn, k:   move cursor down
home, 0:         move cursor to top
end, $:          move cursor to bottom
left, backspace: go up to parent directory (..)
right, enter:    descent into selected directory
a:               toggle between actual and apparent disk usage
b:               toggle between exact and abbreviated sizes
c:               Toggle between file size and file count
h:               show help. press 'q' to return to the main screen
n:               toggle sort order between 'size' and 'name'
o:               try to open the file using xdg-open
q, escape:       quit</pre> </dd> 
 

</dl>
<p>Options for command <b>duc ui [options] [PATH]</b>:</p>
<dl> 
<dt><b>-a</b>, <b>--apparent</b></dt> 
<dd>show apparent instead of actual file size</dd> 
<dt><b>-b</b>, <b>--bytes</b></dt> 
<dd>show file size in exact number of bytes</dd> 
<dt><b>--count</b></dt> 
<dd>show number of files instead of file size</dd> 
<dt><b>-d</b>, <b>--database=VAL</b></dt> 
<dd>select database file to use [~/.duc.db]</dd> 
<dt><b>-n</b>, <b>--name-sort</b></dt> 
<dd>sort output by name instead of by size</dd> 
<dt><b>--no-color</b></dt> 
<dd>do not use colors on terminal output</dd>
</dl> <h2>CGI INTERFACING</h2>
<p>The <b>duc</b> binary has support for a rudimentary CGI interface, currently only tested with apache. The CGI interface generates a simple HTML page with a list of indexed directories, and shows a clickable graph for navigating the file system. If the option <b>--list</b> is given, a list of top sized files/dirs is also written.</p>
<p>Configuration is done by creating a simple shell script as .cgi in a directory which is configured for CGI execution by your web server (usually <b>/usr/lib/cgi-bin</b>). The shell script should simply start duc, and pass the location of the database to navigate.</p>
<p>An example duc.cgi script would be</p>
<dl> 
 
<dd> <pre>#!/bin/sh
/usr/local/bin/duc cgi -d /home/jenny/.duc.db</pre> </dd> 
 
 
<dt>○</dt> 
<dd>Make sure the database file is readable by the user (usually www-data)</dd> 
<dt>○</dt> 
<dd>Debugging is best done by inspecting the web server's error log</dd> 
<dt>○</dt> 
<dd>Make sure the .cgi script has execute permissions (<b>chmod +x duc.cgi</b>)</dd> 
 

</dl>
<p>Some notes:</p>
<dl> 
<dt>○</dt> 
<dd>The HTML page is generated with a simple embedded CSS style sheet. If the style is not to your liking you can provide an external CSS url with the --css-url option which will then be used instead of the embedded style definition.</dd> 
<dt>○</dt> 
<dd>Add the option --list to generate a table of top sized files and directories in the HTML page.</dd> 
<dt>○</dt> 
<dd>The options --header and --footer allow you to insert your own HTML code before and after the main.</dd> 
 

</dl>
<p>The current CGI configuration is not very flexible, nor secure. It is not advised to run the CGI from public reachable web servers, use at your own risk.</p> <h2>A NOTE ON FILE SIZE AND DISK USAGE</h2>
<p>The concepts of 'file size' and 'disk usage' can be a bit confusing. Files on disk have an apparent size, which indicates how much bytes are in the file from the users point of view; this is the size reported by tools like <b>ls -l</b>. The apparent size can be any number, from 0 bytes up to several TB. The actual number of bytes which are used on the filesystem to store the file can differ from this apparent size for a number of reasons: disks store data in blocks, which cause files to always take up a multiple of the block size, files can have holes ('sparse' files), and other technical reasons. This number is always a multiple of 512, which means that the actual size used for a file is almost always a bit more then its apparent size.</p>
<p>Duc has two modes for counting file sizes:</p>
<dl> 
<dt>○</dt> 
<dd><b>apparent size</b>: this is the size as reported by <b>ls</b>. This number indicates the file length, which is usually smaller then the actual disk usage.</dd> 
<dt>○</dt> 
<dd><b>actual size</b>: this is the size as reported by <b>du</b> and <b>df</b>. The actual file size tells you how much disk is actually used by a file, and is always a multiple of 512 bytes.</dd> 
 

</dl>
<p>The default mode used by duc is to use the 'actual size'. Most duc commands to report disk usage (<b>duc ls</b>, <b>duc graph</b>, <b>duc ui</b>, etc) have an option to change between these two modes (usually the <b>-a</b>), or use the 'a' key to toggle.</p> <h2>BUILDING from git</h2>
<p>If you use git clone to pull down the latest release, you will have to do the following:</p>
<p>git clone https://github.com/zevv/duc <br/> cd duc <br/> autoreconf -i</p>
<p>Then you can run the regular</p>
<p>./configure [ options ] <br/> make</p>
<p>to the regular build of the software.</p>
<p>A note for Redhat and derivates users. The package providing the development file for lmdb (lmdb-devel) does not include a lmdb.pc pkgconfig file. This could lead to errors during the configure phase:</p>
<p>checking for LMDB... no <br/> configure: error: Package requirements (lmdb) were not met:</p>
<p>To avoid the need to call pkg-config, you may set the environment variables <br/> LMDB_CFLAGS and LMDB_LIBS:</p>
<p>LMDB_CFLAGS=&quot; &quot; LMDB_LIBS=-llmdb ./configure --with-db-backend=lmdb [ options ]</p> <h2>EXAMPLES</h2>
<p>Index the /usr directory, writing to the default database location ~/.duc.db:</p>
<dl> 
 
<dd> <pre>$ duc index /usr</pre> </dd> 
 

</dl>
<p>List all files and directories under /usr/local, showing relative file sizes in a graph:</p>
<dl> 
 
<dd> <pre>$ duc ls -Fg /usr/local
  4.7G lib/                 [+++++++++++++++++++++++++++++++++++++++++++]
  3.1G share/               [++++++++++++++++++++++++++++               ]
  2.7G src/                 [++++++++++++++++++++++++                   ]
814.9M bin/                 [+++++++                                    ]
196.6M include/             [+                                          ]
 66.6M x86_64-w64-mingw32/  [                                           ]
 59.9M local/               [                                           ]
 38.8M i686-w64-mingw32/    [                                           ]
 20.3M sbin/                [                                           ]
 13.6M lib32/               [                                           ]
 13.3M libx32/              [                                           ]</pre> </dd> 
 

</dl>
<p>or use the -R options for the tree view:</p>
<dl> 
 
<dd> <pre>$ duc ls -RF /etc/logcheck
 24.0K `+- ignore.d.server/
  4.0K  |  `+- hddtemp
  4.0K  |   |- ntpdate
  4.0K  |   |- lirc
  4.0K  |   |- rsyslog
  4.0K  |   `- libsasl2-modules
  8.0K  |- ignore.d.workstation/
  4.0K  |   `- lirc
  8.0K  `- ignore.d.paranoid/
  4.0K      `- lirc</pre> </dd> 
 

</dl>
<p>Start the graphical interface to explore the file system using sunburst graphs:</p>
<dl> 
 
<dd> <pre>$ duc gui /usr</pre> </dd> 
 

</dl>
<p>Generate a graph of /usr/local in .png format:</p>
<dl> 
 
<dd> <pre>$ duc graph -o /tmp/usr.png /usr</pre> </dd> 
 

</dl>
<p>The following sample configuration file defines default parameters for the <b>duc ls</b> and <b>duc ui</b> commands and defines a global option to configure the database path which is used by all subcommands</p>
<dl> 
 
<dd> <pre>[global]
database /var/cache/duc.db
[ls]
recursive
classify
color
[ui]
no-color
apparent</pre> </dd> 
 

</dl> <h2>FREQUENTLY ASKED QUESTIONS</h2>
<dl> 
<dt>○</dt> 
<dd>What does the error 'Database version mismatch mean?'</dd> 
 
<dd>The layout of the index database sometimes changes when new features are implemented. When you get this error you have probably upgraded to a newer version. Just remove the old database file and rebuild the index.</dd> 
<dt>○</dt> 
<dd>Duc crashes with a segmentation fault, is it that buggy?</dd> 
 
<dd>By default Duc uses the Tokyocabinet database backend. Tokyocabinet is pretty fast, stores the database in a single file and has nice compression support to keep the database small. Unfortunately, it is not always robust and sometimes chokes on corrupt database files. Try to remove the database and rebuild the index. If the error persists contact the authors.</dd> 
<dt>○</dt> 
<dd>Some of the Duc subcommands like <b>duc gui</b> are not available on my system?</dd> 
 
<dd>Depending on the configuration that was chosen when building Duc, some options might or might not be available in the <b>duc</b> utility. For example, on Debian or Ubuntu Duc comes in two flavours: there is a full featured package called <b>duc</b>, or a package without dependencies on X-windows called <b>duc-nox</b>, for which the latter lacks the <b>duc gui</b> command.</dd> 
<dt>○</dt> 
<dd><b>duc index</b> is hogging my system and using a lot of CPU and I/O!</dd> 
 
<dd>Traversing a file system is hard work - which is the exact reason why Duc exists in the first place. You can use the default tools to make Duc behave nice towards other processes on your machine, use something like:</dd> 
 
<dd><b>nice 19 ionice -c 3 duc index [options]</b></dd> 
 
<dd>This makes <b>duc index</b> run with the lowest CPU and I/O scheduler priorities, which is nicer to all the other processes on your machine.</dd> 
 

</dl> <h2>FILES</h2>
<p>At startup duc tries to read its configuration from three locations in this particular order: <b>/etc/ducrc</b>, <b>~/.config/duc/ducrc</b>, <b>~/.ducrc</b> and <b>./.ducrc</b>.</p>
<p>Duc mainains an index of scanned directories, which defaults to ~/.duc.db. All tools take the -d/--database option to override the database path.</p> <h2>AUTHORS</h2>
<dl> 
<dt>○</dt> 
<dd>Ico Doornekamp <i>duc@zevv.nl</i></dd> 
<dt>○</dt> 
<dd>John Stoffel <i>john@stoffel.org</i></dd> 
 

</dl>
<p>Other contributors can be found in the Git log at GitHub.</p> <h2>LICENSE</h2>
<p>Duc is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 dated June, 1991. Duc is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
