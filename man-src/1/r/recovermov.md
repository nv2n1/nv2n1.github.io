---
title: "recovermov(1)"
name: "recovermov"
section: "1"
letter: "r"
url: "/docs/linux/man/1-recovermov/"
description: "recovermov – recover movies from a filesystem image"
---

<p>recovermov – recover movies from a filesystem image</p> <h2>SYNOPSIS</h2>
<pre><code>recovermov [options] device</code></pre><h2>DESCRIPTION</h2>
<p>Recovermov tries to identify mov movies from a filesystem image. To achieve this goal, it scans the filesystem image and looks for a mov structure at blocks starting at 512 bytes boundaries.</p>
<p>recovermov stores the recovered movies into the current directory. If you want it to store them elsewhere, just go to the directory you want recovermov to save the movies into (using the cd command at the shell prompt) and start recovermov from there, or use the <i>-o</i> option.</p>
<p>Note that <i>device</i> is not necessarily a physical device. It may also be a file containing a copy of the faulty device in order to reduce the actual processing time and the stress imposed to an already defective hardware. <a href="/docs/linux/man/1-dd/">dd</a>(1) or <a href="/docs/linux/man/1-ddrescue/">ddrescue</a>(1) may be used to create such a working copy.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Display an help message.</dd> 
<dt>-b <i>blocksize</i></dt> 
<dd>Set the size of blocks in bytes. On most file systems, setting it to 512 (the default) will work fine as any large file will be stored on 512 bytes boundaries. Setting it to 1 maximize the chances of finding very small files if the filesystems aggregates them (UFS for example) at the expense of a much longer running time.</dd> 
<dt>-i <i>integerindex</i></dt> 
<dd>Set the initial index value for image numbering (default: 0).</dd> 
<dt>-n <i>basename</i></dt> 
<dd>Basename to use to create the salvaged files. Default is video_.</dd> 
<dt>-o <i>directory</i></dt> 
<dd>Change the working directory before restoring files. Use this option to restore files into a directory with enough space instead of the current directory. This option can be repeated.</dd> 
<dt>-V</dt> 
<dd>Display program version and exit.</dd>
</dl>
<p>All the sizes may be suffixed by a <i>k</i>, <i>m</i>, <i>g</i>, or <i>t</i> letter to indicate KiB, MiB, GiB, or TiB. For example, 6m correspond to 6 MiB (6291456 bytes).</p> <h2>EXAMPLES</h2>
<p>Recover as many movies as possible from the memory card located in /dev/sdc:</p>
<dl> 
 
<dd> <pre>recovermov /dev/sdc
    </pre> </dd>
</dl>
<p>Recover as many movies as possible from a crashed ReiserFS file system (which does not necessarily store files at block boundaries) in /dev/hdb1:</p>
<dl> 
 
<dd> <pre>recovermov -b 1 /dev/hdb1
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010-2016 Samuel Tardieu <a href="mailto:sam@rfc1149.net">sam@rfc1149.net</a> and Jan Funke <a href="mailto:jan.funke@inf.tu-dresden.de">jan.funke@inf.tu-dresden.de</a>. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>recoverjpeg(1)</p> <h2>AUTHORS</h2>
<p>Jan Funke <a href="mailto:jan.funke@inf.tu-dresden.de">jan.funke@inf.tu-dresden.de</a> and Samuel Tardieu <a href="mailto:sam@rfc1149.net">sam@rfc1149.net</a>.</p>
