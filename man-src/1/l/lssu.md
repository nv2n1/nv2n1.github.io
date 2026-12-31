---

title: "lssu(1)"
name: "lssu"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lssu/"
description: "lssu – list usage state of NILFS2 segments"
---

<p>lssu – list usage state of NILFS2 segments</p> <h2>SYNOPSIS</h2>
<pre><code>lssu [options] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>lssu</b> is a utility for displaying usage state of NILFS2 segments in <i>device</i>, where a segment is contiguous lump of disk blocks and an allocation unit of NILFS2 disk space. When <i>device</i> is omitted, <i>/proc/mounts</i> is examined to find a NILFS2 file system.</p>
<p>This command will fail if the <i>device</i> has no active mounts of a NILFS2 file system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Do not hide clean segments.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-i </b><i>index</i>, <b>--index</b>=<i>index</i></dt> 
<dd>Skip <i>index</i> segments at start of input.</dd> 
<dt><b>-l</b>, <b>--latest-usage</b></dt> 
<dd>Print usage status of the moment.</dd> 
<dt><b>-n </b><i>lines</i>, <b>--lines</b>=<i>lines</i></dt> 
<dd>List only <i>lines</i> input segments.</dd> 
<dt><b>-p </b><i>period</i>, <b>--protection-period</b>=<i>period</i></dt> 
<dd>Specify protection period. This option is used when printing usage status of the moment (with <b>-l</b> option) to test if each block in segments is protected and is not reclaimable. Optionally, the <i>period</i> parameter may be suffixed by one of the following units designators: ´s´, ´m´, ´h´, ´d´,´w´,´M´, or ´Y´, for seconds, minutes, hours, days, weeks, months, or years, respectively.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>FIELD DESCRIPTION</h2>
<p>Every line of the <b>lssu</b> output consists of the following fields:</p>
<dl> 
<dt><b>SEGNUM</b></dt> 
<dd>Segment number.</dd> 
<dt><b>DATE</b></dt> 
<dd>Creation date.</dd> 
<dt><b>TIME</b></dt> 
<dd>Creation time.</dd> 
<dt><b>STAT</b></dt> 
<dd>State of the segment. It consists of the following flags:</dd>
</dl> <dl> 
<dt><b>a</b></dt> 
<dd>The segment is active, meaning that it is recently created and cannot be reclaimed by the garbage collector.</dd> 
<dt><b>d</b></dt> 
<dd>The segment is dirty, meaning that it is in use.</dd> 
<dt><b>e</b></dt> 
<dd>The segment is erroneous, meaning that it has once caused an I/O error. NILFS2 avoids allocating the segments with this flag.</dd> 
<dt><b>p (optional)</b></dt> 
<dd>The segment is protected, meaning that garbage collection for the segment is prevented for some reason, for instance, the protection period is not elapsed from its last modified time, the segment is pinned by the file system, or it is erroneous and unreclaimable, etc. This flag is displayed when <b>-l</b> option is specified.</dd>
</dl> <dl> 
<dt><b>NBLOCKS</b></dt> 
<dd>Number of in-use blocks of the segment.</dd> 
<dt><b>NLIVEBLOCKS (optional)</b></dt> 
<dd>Number and ratio of in-use blocks of the moment. This field is displayed when <b>-l</b> option is specified.</dd>
</dl> <h2>AUTHOR</h2>
<p>Koji Sato</p> <h2>AVAILABILITY</h2>
<p><b>lssu</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b><a href="/docs/linux/man/8-dumpseg/">dumpseg</a></b>(8).</p>
