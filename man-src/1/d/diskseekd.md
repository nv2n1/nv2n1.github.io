---
title: "diskseekd(1)"
name: "diskseekd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diskseekd/"
description: "diskseek, diskseekd – disk seek daemon; simulates Messy Dos' drive cleaning effect"
---

<p>diskseek, diskseekd - disk seek daemon; simulates Messy Dos' drive cleaning effect</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<p>Several people have noticed that Linux has a bad tendency of killing floppy drives. These failures remained completely mysterious, until somebody noticed that they were due to huge layers of dust accumulating in the floppy drives. This cannot happen under Messy Dos, because this excuse for an operating system is so unstable that it crashes roughly every 20 minutes (actually less if you are running Windows). When rebooting, the BIOS seeks the drive, and by doing this, it shakes the dust out of the drive mechanism. diskseekd simulates this effect by seeking the drive periodically. If it is called as diskseek, the drive is sought only once.</p> <h2>Options</h2>
<p>The syntax for diskseekd is as follows:</p>

<pre>diskseekd [-d <i>drive</i>] [-i <i>interval</i>] [-p <i>pidfile</i>]</pre>
<dl> 
<dt>-d <i>drive</i> </dt> 
<dd>Selects the drive to seek. By default, drive 0 (`/dev/fd0') is sought.</dd> 
<dt>-i <i>interval</i> </dt> 
<dd>Selects the cleaning interval, in seconds. If the interval is 0, a single seek is done. This is useful when calling diskseek from a crontab. The default is 1000 seconds (about 16 minutes) for diskseekd and 0 for diskseek.</dd> 
<dt>-p <i>pidfile</i> </dt> 
<dd>Stores the process id of the diskseekd daemon into <i>pidfile</i> instead of the default `/var/run/diskseekd.pid'.</dd>
</dl> <h2>Bugs</h2>
<dl> 
<dt>1. </dt> 
<dd>Other aspects of Messy Dos' flakiness are not simulated.</dd> 
<dt>2. </dt> 
<dd>This section lacks a few smileys.</dd>
</dl> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
