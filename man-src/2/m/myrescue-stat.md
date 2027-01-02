---
title: "myrescue-stat(2)"
name: "myrescue-stat"
section: "2"
letter: "m"
url: "/docs/linux/man/2-myrescue-stat/"
description: "myrescue-stat – Block bitmap statistics for myrescue"
---

<p>myrescue-stat – Block bitmap statistics for myrescue</p> <h2>SYNOPSIS</h2>
<pre><code>myrescue-stat bitmap-file</code></pre><h2>DESCRIPTION</h2>
<p>myrescue-stat reads a block bitmap from myrescue(1) and prints the number and percentage of blocks for the different conditions.</p>
<p>Possible conditions are:</p>
<dl> 
<dt>0 = Block has not yet been handled.</dt> 
 
<dt>1 = Block was successfully copied.</dt> 
 
<dt>2 = Block was successfully copied, but took a long time to read.</dt> 
<dd>(This usually indicates that the block is almost dead.)</dd> 
<dt>Negative values = Attempts to read the block have so far failed.</dt> 
<dd>The absolute value indicate the number of failed read attempts.</dd>
</dl> <h2>AUTHORS</h2>
<p>Kristof Koehler &lt;kristofk@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>myrescue(1)</b></p>
<p>http://myrescue.sourceforge.net/</p>
