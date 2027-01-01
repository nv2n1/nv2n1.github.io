---
title: "nilfs-clean(8)"
name: "nilfs-clean"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs-clean/"
description: "nilfs-clean – run garbage collector on NILFS file system"
---

<p>nilfs-clean – run garbage collector on NILFS file system</p> <h2>SYNOPSIS</h2>
<pre><code>nilfs-clean [options] [device]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nilfs-clean</b> program communicates with <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) program and controls execution of garbage collection (GC) on NILFS2 file systems. It can be used to manually run garbage collection of a file system mounted on <i>device</i> to increase the free space.</p>
<p>If a GC command is specified by one of the following options (i.e. ´-c´,´-s´,´-r´, and ´-l´ options), the command is sent to and performed on the <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) program. If no commands are specified, <b>nilfs-clean</b> just triggers a one-pass cleaning.</p>
<p>When <i>device</i> is omitted, <b>nilfs-clean</b> selects an active NILFS2 file system in the system.</p>
<p>This command is valid only for mounted NILFS2 file systems, and will fail if the <i>device</i> has no active mounts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--break</b>, <b>--stop</b></dt> 
<dd>Stop garbage collection.</dd> 
<dt><b>-c</b>, <b>--reload</b>[=<i>conffile</i>]</dt> 
<dd>Request reloading config file to cleaner process. If an optional configuration file is given, the file is read by <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) program and cleaner configuration is reset to the information. If no argument is given, a configuration file selected by <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8) will be reloaded.</dd> 
<dt><b>-l</b>, <b>--status</b></dt> 
<dd>Display cleaner status.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-m</b>, <b>--min-reclaimable-blocks=</b><i>COUNT[%]</i></dt> 
<dd>Specify the minimum number of reclaimable blocks in a segment before it can be cleaned. If the argument is followed by a percent sign, it represents the ratio of blocks in a segment. This argument will only have an effect if the use_set_suinfo flag is set in the configuration file.</dd> 
<dt><b>-p</b>, <b>--protection-period=</b><i>interval</i></dt> 
<dd>Set protection period for a cleaner run. The <i>interval</i> parameter is an integer value and specifies the minimum time that deleted or overrode data will be preserved in the file system. Smaller values will increase free space made by garbage collection. Optionally, the <i>interval</i> parameter may be suffixed by one of the following units designators: ´s´, ´m´, ´h´, ´d´,´w´,´M´, or ´Y´, for seconds, minutes, hours, days, weeks, months, or years, respectively.</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>Shutdown cleaner daemon.</dd> 
<dt><b>-r</b>, <b>--resume</b></dt> 
<dd>Resume garbage collection.</dd> 
<dt><b>-s</b>, <b>--suspend</b></dt> 
<dd>Suspend garbage collection. Note that if users manually suspend garbage collection with this option, it will not restart automatically until user resumes the garbage collection.</dd> 
<dt><b>-S</b>, <b>--speed=</b><i>COUNT[/SECONDS]</i></dt> 
<dd>Set garbage collection speed for a cleaner run.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt;</p> <h2>AVAILABILITY</h2>
<p><b>nilfs-clean</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-nilfs_cleanerd/">nilfs_cleanerd</a></b>(8).</p>
