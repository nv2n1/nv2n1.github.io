---

title: "progress(1)"
name: "progress"
section: "1"
letter: "p"
url: "/docs/linux/man/1-progress/"
description: "progress – Coreutils Progress Viewer"
---

<p>progress – Coreutils Progress Viewer</p> <h2>SYNOPSIS</h2>
<pre><code>progress [ -qdwmM ] [ -W secs ] [ -c command ] [ -a command ] [ -p pid ]
progress -v | --version
progress -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>progress</b> command.</p>
<p>This tool can be described as a Tiny, Dirty, C command that looks for coreutils basic commands (cp, mv, dd, tar, gzip/gunzip, cat, etc.) currently running on your system and displays the percentage of copied data.</p>
<p>It can now also estimate throughput (using flag <b>-w</b>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-q (--quiet)</b></dt> 
<dd>hides all messages</dd> 
<dt><b>-d (--debug)</b></dt> 
<dd>shows all warning/error messages</dd> 
<dt><b>-w (--wait)</b></dt> 
<dd>estimate I/O throughput and estimated remaining time (slower display)</dd> 
<dt><b>-W (--wait-delay secs)</b></dt> 
<dd>wait 'secs' seconds for I/O estimation (implies <b>-w</b>)</dd> 
<dt><b>-m (--monitor)</b></dt> 
<dd>loop while monitored processes are still running</dd> 
<dt><b>-M (--monitor-continuously)</b></dt> 
<dd>like monitor but never stop (similar to <b>watch progress</b>)</dd> 
<dt><b>-c (--command cmd)</b></dt> 
<dd>monitor only this command name (ex: firefox). This option can be used multiple times on the command line.</dd> 
<dt><b>-a (--additional-command cmd)</b></dt> 
<dd>add this command to the default list. This option can be used multiple times on the command line.</dd> 
<dt><b>-p (--pid id)</b></dt> 
<dd>monitor only this numeric process ID (ex: `pidof firefox`). This option can be used multiple times on the command line.</dd> 
<dt><b>-i (--ignore-file file)</b></dt> 
<dd>do not report a process for 'file'. If the file does not exist yet, you must give a full and clean absolute path. This option can be used multiple times on the command line.</dd> 
<dt><b>-o (--open-mode {r|w})</b></dt> 
<dd>report only files opened for read or write by the process. This option is useful when you want to monitor only output files (or input ones) of a process.</dd> 
<dt><b>-v (--version)</b></dt> 
<dd>show program version and exit</dd> 
<dt><b>-h (--help)</b></dt> 
<dd>display help message and exit  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>It's possible to give permanent options using PROGRESS_ARGS environment variable. See example below. Command line arguments take precedence over environment.</p>
 <h2>EXAMPLES</h2>
<p>Continuously monitor all current and upcoming instances of coreutils commands</p> <p><b>watch progress -q</b></p>
<p>See how your download is progressing</p><p><b>watch progress -wc firefox</b></p>
<p>Look at your Web server activity</p><p><b>progress -c httpd</b></p>
<p>Launch and monitor any heavy command using $!</p><p><b>cp bigfile newfile &amp; progress -mp $!</b></p>

<p>Use environment variable to set permanent (multiple) arguments</p><p><b>export PROGRESS_ARGS='-M --ignore-file ~/.xsession-errors'</b></p>
 <h2>BUGS</h2>
<p>Please report bugs at: http://github.com/Xfennec/progress/issues</p>
 <h2>HOMEPAGE</h2>
<p>http://github.com/Xfennec/progress</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Thomas Zimmermann &lt;bugs@vdm-design.de&gt;, for the openSUSE project (and may be used by others).</p>
