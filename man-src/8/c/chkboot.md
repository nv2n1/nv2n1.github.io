---
title: "chkboot(8)"
name: "chkboot"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chkboot/"
description: "chkboot – checks for unwanted modification on unencrypted /boot partition"
---

<p>chkboot - checks for unwanted modification on unencrypted /boot partition</p> <h2>SYNOPSIS</h2>
<pre><code>chkboot [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Checks for any modification to your boot files since last run.</p> <dl> 
<dt><b>--update<b>,</b><b> -u</b></b></dt> 
<dd>Mark changes as valid. Next run of <b>chkboot</b> will not warn about differences.</dd> 
<dt><b>--help<b>,</b><b> -h</b></b></dt> 
<dd>Show this help message and exit.</dd>
</dl><p><b>chkboot</b> runs at system startup to check for boot files modifications. User will be warn upon login if any are found.</p>
<p>Kernel upgrade are automatically marked as valid.</p>
<p>Configurations, such as boot partition, can be edited in:</p> <p><b>/etc/default/chkboot</b></p><h2>EXAMPLES</h2>
<p>Acknowledge a detected changed after <b>chkboot</b> have displayed a warning:</p> <p><b>chkboot</b></p><p>Clear valid modifications made by users:</p> <p><b>chkboot -u</b></p><h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd><b>man chkboot-check</b> and <b>man chkboot-desktopalert</b></dd>
</dl><h2>BUGS</h2> <dl> 
<dt>•</dt> 
<dd>GPT partitions are not supported. As chkboot will continue to work, it <b>will</b> <b>not report changes in GPT headers</b> (only protective MBR).</dd>
</dl><h2>Author</h2>
<p>Ju &lt;ju@heisec.de&gt;, Giancarlo Razzolini &lt;grazzolini@gmail.com&gt;, Chris Warner &lt;inhies@gmail.com&gt; and Kevin MacMartin &lt;prurigro@gmail.com&gt;</p> <h2>Copyright</h2>
<p>GPL-2</p>
