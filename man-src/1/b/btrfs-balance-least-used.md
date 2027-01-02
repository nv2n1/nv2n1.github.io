---
title: "btrfs-balance-least-used(1)"
name: "btrfs-balance-least-used"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btrfs-balance-least-used/"
description: "btrfs-balance-least-used – Feed least used data block groups to btrfs balance first."
---

<p>btrfs-balance-least-used – Feed least used data block groups to btrfs balance first.</p>
 <h2>SYNOPSIS</h2>
<pre><code>btrfs-balance-least-used [args] mountpoint</code></pre><h2>DESCRIPTION</h2>
<p>The <b>btrfs-balance-least-used</b> program is an example of a user space defined way to implement btrfs balance filters. It looks at the data block groups present in the file system and asks btrfs to empty them in order of actual usage, lowest usage first.</p>
<p>In most cases (when not being in the process of conversion between block group profiles) this will result in the most optimal and quickest way to reclaim physical disk space because data will be rewritten into empty space into already existing block groups.</p>
<p>What btrfs balance effectively does is just taking the data and feeding it back to the allocator of the filesystem as new writes, blacklisting their current location. Implementing user space balance filters can result in a highly optimized workflow to reclaim physical space, or to minimize the amount of data that has to be rewritten to rebalance complex filesystems with multiple devices.</p>
<p>Usage of <b>btrfs-balance-least-used</b> can replace repeated invocations of <b>btrfs balance</b> with increased usage values. Additionally, the program will show live progress of the balance operation.</p>
<p>Because the needed information is retrieved using the btrfs kernel API, and because btrfs balance is a privileged operation, it has to be run as root.</p>
<p>Example output:</p>
<p> <br/> -# balance_least_used.py -u 40 / <br/> Loading block group objects with used_pct &lt;= 40 ... found 20 <br/> Balance block group vaddr 603497431040 used_pct 19 ... duration 2 sec total 212 <br/> Balance block group vaddr 488607055872 used_pct 21 ... duration 2 sec total 211 <br/> Balance block group vaddr 576653885440 used_pct 21 ... duration 3 sec total 210 <br/> [...] <br/> Postponing block group vaddr 659332005888 used_pct changed 24 -&gt; 36 <br/> Balance block group vaddr 560547758080 used_pct 25 ... duration 3 sec total 206 <br/> [...] <br/> Ignoring block group vaddr 606718656512 used_pct changed 34 -&gt; 63 <br/> Balance block group vaddr 714126393344 used_pct 35 ... duration 3 sec total 196</p>
<p>This clearly shows that balance packs data into existing other block groups, since the total amount of block groups is going down all the time.</p>
<p>Also, along the way we see that usage of block groups we found when starting has gone up, so if they're still in the usage range, we just postpone them again, throwing them back into the work queue. If their usage has gone up above the usage limit, ignore them.</p>
<p>When there's nothing to do, the output reports the lowest used_pct found:</p>
<p> <br/> -# balance_least_used.py -u 10 / <br/> Loading block group objects with used_pct &lt;= 10 ... found 0 <br/> Nothing to do, least used block group has used_pct 12</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help message and exit.</dd> 
<dt><b>-u</b>, <b>--usage </b><i>USAGE</i></dt> 
<dd>Only consider block groups with usage less than or equal to this percentage.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>This program is an example of what can be done using the python-btrfs library.</p>
<p>Source and documentation on github: https://github.com/knorrie/python-btrfs</p>
