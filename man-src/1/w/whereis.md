---

title: "whereis(1)"
name: "whereis"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whereis/"
description: "whereis – locate the binary, source, and manual page files for a command"
---

<p>whereis – locate the binary, source, and manual page files for a command</p> <h2>SYNOPSIS</h2>
<pre><code>whereis [options] [-BMS directory...
    -f] name...</code></pre><h2>DESCRIPTION</h2>
<p><b>whereis</b> locates the binary, source and manual files for the specified command names. The supplied names are <b>first stripped of leading pathname components</b>. Prefixes of <b>s.</b> resulting from use of source code control are also dealt with. <b>whereis</b> then attempts to locate the desired program in the standard Linux places, and in the places specified by <b>$PATH</b> and <b>$MANPATH</b>.</p>
<p>The search restrictions (options <b>-b</b>, <b>-m</b> and <b>-s</b>) are cumulative and apply to the subsequent <i>name</i> patterns on the command line. Any new search restriction resets the search mask. For example,</p> <p><b>whereis -bm ls tr -m gcc</b> <br/>
</p> <p>searches for &quot;ls&quot; and &quot;tr&quot; binaries and man pages, and for &quot;gcc&quot; man pages only.</p>
<p>The options <b>-B</b>, <b>-M</b> and <b>-S</b> reset search paths for the subsequent <i>name</i> patterns. For example,</p> <p><b>whereis -m ls -M /usr/share/man/man1 -f cal</b> <br/>
</p> <p>searches for &quot;<b>ls</b>&quot; man pages in all default paths, but for &quot;cal&quot; in the <i>/usr/share/man/man1</i> directory only.</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Search for binaries.</p>
<p><b>-m</b></p>
<p>Search for manuals.</p>
<p><b>-s</b></p>
<p>Search for sources.</p>
<p><b>-u</b></p>
<p>Only show the command names that have unusual entries. A command is said to be unusual if it does not have just one entry of each explicitly requested type. Thus '<b>whereis -m -u *</b>' asks for those files in the current directory which have no documentation file, or more than one.</p>
<p><b>-B</b> <i>list</i></p>
<p>Limit the places where <b>whereis</b> searches for binaries, by a whitespace-separated list of directories.</p>
<p><b>-M</b> <i>list</i></p>
<p>Limit the places where <b>whereis</b> searches for manuals and documentation in Info format, by a whitespace-separated list of directories.</p>
<p><b>-S</b> <i>list</i></p>
<p>Limit the places where <b>whereis</b> searches for sources, by a whitespace-separated list of directories.</p>
<p><b>-f</b></p>
<p>Terminates the directory list and signals the start of filenames. It <i>must</i> be used when any of the <b>-B</b>, <b>-M</b>, or <b>-S</b> options is used.</p>
<p><b>-l</b></p>
<p>Output the list of effective lookup paths that <b>whereis</b> is using. When none of <b>-B</b>, <b>-M</b>, or <b>-S</b> is specified, the option will output the hard-coded paths that the command was able to find on the system.</p>
<p><b>-g</b></p>
<p>Interpret the next names as a <b><a href="/docs/linux/man/7-glob/">glob</a>(7)</b> patterns. <b>whereis</b> always compares only filenames (aka basename) and never complete path. Using directory names in the pattern has no effect. Don’t forget that the shell interprets the pattern when specified on the command line without quotes. It’s necessary to use quotes for the <i>name</i>, for example:</p>  <pre>whereis -g 'find*'</pre>

<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILE SEARCH PATHS</h2>
<p>By default <b>whereis</b> tries to find files from hard-coded paths, which are defined with glob patterns. The command attempts to use the contents of <b>$PATH</b> and <b>$MANPATH</b> environment variables as default search path. The easiest way to know what paths are in use is to add the <b>-l</b> listing option. Effects of the <b>-B</b>, <b>-M</b>, and <b>-S</b> are displayed with <b>-l</b>.</p> <h2>ENVIRONMENT</h2>
<p><b>WHEREIS_DEBUG</b>=all</p>
<p>enables debug output.</p> <h2>EXAMPLES</h2>
<p>To find all files in <i>/usr/bin</i> which are not documented in <i>/usr/man/man1</i> or have no source in <i>/usr/src</i>:</p> <p><b>cd /usr/bin</b> <br/> <b>whereis -u -ms -M /usr/man/man1 -S /usr/src -f *</b> <br/>
</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>whereis</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
