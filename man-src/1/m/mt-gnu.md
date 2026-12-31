---

title: "mt-gnu(1)"
name: "mt-gnu"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mt-gnu/"
description: "mt – control magnetic tape drive operation"
---

<p>mt – control magnetic tape drive operation</p> <h2>SYNOPSIS</h2>
<pre><code>mt [-V] [-f device] [--file=device] [--rsh-command=command] [--version] operation [count]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the GNU version of <b>mt</b>. <b>mt</b> performs the given <i>operation</i>, which must be one of the tape operations listed below, on a tape drive.</p>
<p>The default tape device to operate on is taken from the file <b>/usr/include/sys/mtio.h</b> when <b>mt</b> is compiled. It can be overridden by giving a device file name in the environment variable <b>TAPE</b> or by a command line option (see below), which also overrides the environment variable.</p>
<p>The device must be either a character special file or a remote tape drive. To use a tape drive on another machine as the archive, use a filename that starts with `HOSTNAME:'. The hostname can be preceded by a username and an `@' to access the remote tape drive as that user, if you have permission to do so (typically an entry in that user's `~/.rhosts' file).</p>
<p>The available operations are listed below. Unique abbreviations are accepted. Not all operations are available on all systems, or work on all types of tape drives. Some operations optionally take a repeat count, which can be given after the operation name and defaults to 1.</p>
<dl> 
<dt><b>eof</b>, <b>weof</b></dt> 
<dd>Write <i>count</i> EOF marks at current position.</dd> 
<dt><b>fsf</b></dt> 
<dd>Forward space <i>count</i> files. The tape is positioned on the first block of the next file.</dd> 
<dt><b>bsf</b></dt> 
<dd>Backward space <i>count</i> files. The tape is positioned on the first block of the next file.</dd> 
<dt><b>fsr</b></dt> 
<dd>Forward space <i>count</i> records.</dd> 
<dt><b>bsr</b></dt> 
<dd>Backward space <i>count</i> records.</dd> 
<dt><b>bsfm</b></dt> 
<dd>Backward space <i>count</i> file marks. The tape is positioned on the beginning-of-the-tape side of the file mark.</dd> 
<dt><b>fsfm</b></dt> 
<dd>Forward space <i>count</i> file marks. The tape is positioned on the beginning-of-the-tape side of the file mark.</dd> 
<dt><b>asf</b></dt> 
<dd>Absolute space to file number <i>count</i>. Equivalent to rewind followed by fsf <i>count</i>.</dd> 
<dt><b>seek</b></dt> 
<dd>Seek to block number <i>count</i>.</dd> 
<dt><b>eom</b></dt> 
<dd>Space to the end of the recorded media on the tape (for appending files onto tapes).</dd> 
<dt><b>rewind</b></dt> 
<dd>Rewind the tape.</dd> 
<dt><b>offline</b>, <b>rewoffl</b></dt> 
<dd>Rewind the tape and, if applicable, unload the tape.</dd> 
<dt><b>status</b></dt> 
<dd>Print status information about the tape unit.</dd> 
<dt><b>retension</b></dt> 
<dd>Rewind the tape, then wind it to the end of the reel, then rewind it again.</dd> 
<dt><b>erase</b></dt> 
<dd>Perform long erase of tape. If <i>count</i> is 0, perform short erase of tape (some devices do not support this).</dd>
</dl>
<p><b>mt</b> exits with a status of 0 if the operation succeeded, 1 if the operation or device name given was invalid, or 2 if the operation failed.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-f</b>, <b>--file=</b><i>device</i></dt> 
<dd>Use <i>device</i> as the file name of the tape drive to operate on. To use a tape drive on another machine, use a filename that starts with `HOSTNAME:'. The hostname can be preceded by a username and an `@' to access the remote tape drive as that user, if you have permission to do so (typically an entry in that user's `~/.rhosts' file).</dd> 
<dt><b>--rsh-command=</b><i>command</i></dt> 
<dd>Notifies <b>mt</b> that it should use <i>command</i> to communicate with remote devices instead of <b>/usr/bin/ssh</b> or <b>/usr/bin/rsh</b>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the version number of <b>mt</b>.</dd>
</dl> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-cpio@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
