---
title: "diskd(1)"
name: "diskd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diskd/"
description: "diskd – disk daemon; wait for disk to be inserted"
---

<p>diskd - disk daemon; wait for disk to be inserted</p>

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
<p>The diskd command has the following syntax:</p>

<pre>diskd [-d <i>drive</i>] [-i <i>interval</i>] [-e <i>command</i>]</pre>
<p>Diskd waits for a disk to be inserted into a given <i>drive</i>, and then either executes the <i>command</i> or exits. This program can be used to automatically mount a disk as soon as it is inserted.</p> <h2>Warning</h2>
<p>This program works by switching the motor on for a very short interval, and then seeking to track -1. This might damage hardware in the long run. Amigas, which also use these techniques, are known for having problems with their disk drives no longer spinning up properly after a few month of usage.</p> <h2>Options</h2>
<dl> 
<dt>-d <i>drive</i> </dt> 
<dd>Selects the drive to observe for disk insertion. By default, drive 0 (/dev/fd0) is observed.</dd> 
<dt>-i <i>interval</i> </dt> 
<dd>Selects the polling interval. The interval is given in tenths of seconds. Default is 10 (one second).</dd> 
<dt>-e <i>command</i> </dt> 
<dd>Gives the command to be executed when a disk is inserted. If no command is given the program simply exits. Typically, the command mounts the disk. It can be a shell scripts which probes for several filesystems and disk geometries until it succeeds.</dd>
</dl> <h2>Bugs</h2>
<dl> 
<dt>*   </dt> 
<dd>Automatic unmounting cannot yet be handled. It is indeed not enough to scan for disk removal, because when the disk is removed, it is already too late: There might be some buffers needing flushing. However, the fdmountd program allows automatic unmounting by using the SYNC mount options, which switches off write buffering (see section fdmount).</dd> 
<dt>*   </dt> 
<dd>The drive motor is running all the time, and on some computers, the drive led flickers at each time the drive is polled.</dd>
</dl> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
