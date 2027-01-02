---
title: "tmpreaper(8)"
name: "tmpreaper"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tmpreaper/"
description: "tmpreaper – removes files which haven't been accessed for a period of time"
---

<p>tmpreaper – removes files which haven't been accessed for a period of time</p> <h2>SYNOPSIS</h2>
<pre><code>tmpreaper [-htvfmMsaT] [--help] [--test] [--verbose] [--force] [--delay=x] [--runtime=x] [--showdeleted] [--ctime] [--mtime] [--mtime-dir] [--symlinks] [--all] [[--protect '&lt;shell_pattern&gt;']...] &lt;time_spec&gt; &lt;dirs&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>tmpreaper</b> recursively searches for and removes files and empty directories which haven't been accessed for a given number of seconds. Normally, it's used to clean up directories which are used for temporary holding space, such as &quot;/tmp&quot;. Please read the <b>WARNINGS</b> section of this manual.</p>
<p>When changing directories, <b>tmpreaper</b> is very sensitive to possible race condition security exploits[1], and will exit with an error if one is detected. It does not follow symbolic links in the directories it's cleaning (even if a symbolic link is given as its argument), never performs <b>chdir(&quot;..&quot;)</b>, will not switch file systems, and only removes empty directories and regular files. Unless your machine is one with lots of relatively untrusted users, such as an ISP or school, you don't need this program; `find ... -exec rm ...' works just as well when you don't have to be concerned about people trying to exploit the race condition on you.</p>
<p><b>tmpreaper</b> will stop itself after almost one minute with an appropriate warning message, as attempts to keep it running long enough so that it runs in parallel with another instance of itself may also lead to possible vulnerabilities. Normally, <b>tmpreaper</b> won't need that amount of time. If your system is so slow that it does, try to configure things so that this doesn't happen. As a last resort, the <b>--runtime=x</b> option can be used to set the number of seconds after which the timeout occurs; the default setting is 55 seconds.</p>
<p><b>tmpreaper</b> dates files by their <i>atime</i>, not their <i>mtime</i>, unless you select the <b>--mtime</b> option. If files aren't being removed when <b>ls -l</b> implies they should be, use <b><a href="/docs/linux/man/1-stat/">stat</a>(1)</b> or <b>ls</b> <b>--time=access</b> to examine the file's <i>atime</i> and see if that helps to explain the problem.</p>
<p>Additionally, <b>tmpreaper</b> can be instructed to also check the <i>ctime</i> (inode change time, which is updated e.g. when the file is created or permissions are changed). This is primarily useful when <b>tmpreaper</b> is used to clean up directories that are accessible as a Samba share; DOS (and Windows) PCs preserve the <i>mtime</i> and the <i>atime</i> when copying to a new file, so that it appears that the newly created file is old. <b>tmpreaper</b> will remove such files if the <i>atime</i> is beyond the removal time, even though they were just created. This is avoided by using the <b>--ctime</b> option.</p>
<p>As testing the contents of subdirectories will update those directories' <i>atime</i>, empty directories won't be removed. To circumvent this problem you can use the <b>--mtime-dir</b> option, which will switch on <i>mtime</i> checking for directories only. Using <b>--mtime-dir</b> in addition to <b>--mtime</b> doesn't do anything useful.</p>
<p>The <i>&lt;time_spec&gt;</i> parameter defines the age threshold for removing files. If the file has not been accessed for <i>&lt;time_spec&gt;</i>, it becomes eligible for removal. The <i>&lt;time_spec&gt;</i> should be a number, defaulting to hours, optionally suffixed by one character: `d' for days, `h' for hours, `m' for minutes, or `s' for seconds. Following the time option, one or more directories must be given for <b>tmpreaper</b> to clean up.</p>
<p>On linux ext2/ext3/ext4 filesystems, no errors will be given when trying to remove files marked as immutable. A common situation for this was the ext3 .journal file. However, there may of course be other files marked as such by the system administrator.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;noargs&gt;, -h, --help</b></dt> 
<dd>Print a brief version, copyright, and usage statement on stderr, then exit with error status 1.  </dd> 
<dt><b>-t, --test</b></dt> 
<dd>Don't actually remove any files, but go through the motions, checking through the directory, then pretend to remove the eligible files.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print a verbose display. Two levels of verbosity are available---use this option twice to get the most verbose output. The <b>--test</b> option automaticly sets <b>--verbose</b> once. <br/> Higher numbers mean more output (max. is 3). <br/> To force normal verbosity after <b>--test</b>, use &quot;--verbose=0&quot;. This will generally only show error messages. Use &quot;--test --verbose=0 --showdeleted&quot; to give a shellscript-like list of actions that would have been done (see the <b>--showdeleted</b> description below).  </dd> 
<dt><b>--showdeleted</b></dt> 
<dd>Show what files and directories are deleted. The output is in the form of shell commands, i.e. &quot;rm /dir/dir2/file&quot; and &quot;rmdir /dir/dir2&quot;. <br/> When used together with --test, this option will still cause the &quot;shell commands&quot; to be printed, although nothing is really done. Note that this may show more than without --test, as problems removing the file won't be detected (e.g. immutable files).  </dd> 
<dt><b>-f, --force</b></dt> 
<dd>Remove files even if EUID doesn't have write access (<i>akin to </i><b>rm -f</b>). Normally, files owned by the current EUID, with no write bit set are not removed.  </dd> 
<dt><b>--delay=x</b></dt> 
<dd>Delay execution at the start for a random time, up to <i>x</i> seconds; if no value is specified, the default maximum time to delay is 256 seconds. This is an option useful in cron scripts to make the execution of tmpreaper less predictable, thus making things a little harder for those who would attempt to use tmpreaper to thwart security.  </dd> 
<dt><b>-T x, --runtime=x</b></dt> 
<dd>Execution of tmpreaper will aborted after <i>x</i> seconds; this is to prevent attacks that create many, many files. By default the timeout is set to 55 seconds. A value of 0 will disable this feature, which is not advised as this feature prevents possible race-conditions between different instances of <b>tmpreaper</b>.  </dd> 
<dt><b>-m, --mtime</b></dt> 
<dd>Base the decision of whether to remove the file on its <i>mtime</i>, rather than on its <i>atime</i>.  </dd> 
<dt><b>-M, --mtime-dir</b></dt> 
<dd>Base the decision of whether to remove the directory on its <i>mtime</i>, rather than on its <i>atime</i>.  </dd> 
<dt><b>-c, --ctime</b></dt> 
<dd>Base the decision of whether to remove the file on its <i>ctime</i>, <b>in addition to</b> its <i>atime</i>. Only applicable if the <b>--mtime</b> options is not given!  </dd> 
<dt><b>-s, --symlinks</b></dt> 
<dd>Remove symlinks too, not just regular files and directories.  </dd> 
<dt><b>-a, --all</b></dt> 
<dd>Remove all file types, not just regular files, symlinks, and directories.  </dd> 
<dt><b>--protect </b><i>'&lt;shell_pattern&gt;'</i></dt> 
<dd>Protect the files that match the <i>&lt;shell_pattern&gt;</i> from deletion. This option may be used more than once. It has no one letter abbreviation, you must spell out the full word &quot;protect&quot;. <p>If you do not enclose the <i>&lt;shell_pattern&gt;</i> in single quotes, the shell will perform the expansion before <b>tmpreaper</b> reads its argument array. The program does not support that syntax, so you <i>must</i> use single quotes around the glob pattern.</p> <p><b>tmpreaper</b> will <i><a href="/docs/linux/man/2-chdir/">chdir</a>(2)</i> into each of the directories you've specified for cleanup, and check for files matching the <i>&lt;shell_pattern&gt;</i> there. It then builds a list of them, and uses that to protect them from removal. For example:</p> <p><b>tmpreaper</b> --test --verbose --protect \ <br/> '.X*-{lock,unix,unix/*}' --protect '.ICE-{unix{/*,}}' \ <br/> 5d /tmp # 5 day grace period</p>  </dd>
</dl> <h2>TIPS</h2>
<p>As long as there are files present inside a subdirectory, it won't get removed. You can use a non-writable, self-owned file, perhaps named &quot;.tmpreaper&quot;, or, if you are su, a file that has the ext2fs <i>immutable</i> attribute set, to keep a subdirectory from being deleted. Of course, you could just as easily use use the <b>--protect</b> option to obtain the same result.</p>
<p>Because the command line argument processing is implemented with GNU <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a>(3)</b>[2], you may order the arguments thusly, if it pleases you:</p>
<p><b>tmpreaper</b> --test --verbose 5h \ <br/> --protect './tmp/{blah?,dir{/blah4,}}' ./tmp \ <br/> --protect '/tmp/.X*' /tmp</p>
<p> <br/> ... Note that if you use <b>--all</b> or <b>--symlinks</b>, it will have global effect. If you only want it turned on for one directory, you must use separate commands.</p>
 <h2>WARNINGS</h2>
<p><b>Please do not ever run </b><b>tmpreaper</b> on `/'!!! There are no safeguards against this built into the program, because that would make it difficult to use in a chrooted environment.</p>

 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-chattr/">chattr</a></i>(1) <i><a href="/docs/linux/man/2-chdir/">chdir</a></i>(2) <i><a href="/docs/linux/man/8-chroot/">chroot</a></i>(8) <i>cron</i>(1) <i><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></i>(3) <i><a href="/docs/linux/man/1-ls/">ls</a></i>(1) <i><a href="/docs/linux/man/1-lsattr/">lsattr</a></i>(1) <i><a href="/docs/linux/man/1-rm/">rm</a></i>(1) <i><a href="/docs/linux/man/1-stat/">stat</a></i>(1)</p>

<pre>[1]  http://seclists.org/lists/bugtraq/1996/May/0046.html or
     http://www.security-express.com/archives/bugtraq/1996_2/0054.html
     http://linuxgazette.net/18/tmp.html
     (formerly http://www.linuxgazette.com/issue18/tmp.html)
     http://linuxgazette.net/20/followup.html</pre>
<p>[2] info:(libc)Long Options</p>
 <h2>AUTHOR</h2>
<pre>    Karl M. Hegbloom &lt;karlheg@debian.org&gt;</pre>
<p>Mostly based on `tmpwatch-1.2/1.4', by:</p>
<pre>    Erik Troan &lt;ewt@redhat.com&gt;</pre>
<p>Now being maintained for Debian by:</p>
<pre>    Paul Slootman &lt;paul@debian.org&gt;</pre>
