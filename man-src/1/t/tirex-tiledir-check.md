---
title: "tirex-tiledir-check(1)"
name: "tirex-tiledir-check"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-tiledir-check/"
description: "tirex-tiledir-check – check tile dir"
---

<p>tirex-tiledir-check – check tile dir</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-tiledir-check [OPTIONS] MAP</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd> 
<dt><b>-l</b>, <b>--list=FILE</b></dt> 
<dd>Write list of tiles to FILE. See below for format.</dd> 
<dt><b>-s</b>, <b>--stats=FILE</b></dt> 
<dd>Write stats about tiles to FILE. See below for format.</dd> 
<dt><b>-z</b>, <b>--minz=i</b></dt> 
<dd>Start processing at min. zoom level i (default=0)</dd> 
<dt><b>-Z</b>, <b>--maxz=i</b></dt> 
<dd>Stop processing at max. zoom level i (default=19)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Walks recursively through the tiles directory for the given MAP and checks for wrong directory or file names or files that can't be accessed. If problems are found, messages are written to STDERR.</p>
<p>When the --list and/or --stats options are given, it outputs information about each tile and/or generates statistics, respectively. The list and stats are written to the filenames given, if you give '-' as the filename STDOUT is used. You can only use STDOUT for either the list file or the stats file.</p>
<p>Caution: This command will go through all metatiles on your disk and stat each file. On a lightly loaded machine with lots of RAM this can go pretty quick, but under high IO loads it might take a long time. Take this into account if you want to run it regularly from cron or similar.</p> <h2>LIST FILE FORMAT</h2>
<p>The list file is in CSV format with one line per metatile. The fields are:</p>
<dl> 
<dt>age</dt> 
<dd>Age of metatile in seconds.</dd> 
<dt>size</dt> 
<dd>Size in bytes of the metatile.</dd> 
<dt>blocks</dt> 
<dd>Number of blocks used for this metatile.</dd> 
<dt>metatile</dt> 
<dd>Description of metatile. Format: map=foo x=8 y=0 z=10</dd>
</dl>
<p>This data can be read with other programs to create statistics etc.</p> <h2>STATS FILE FORMAT</h2>
<p>The stats file is in JSON format. It contains a hash with the names of all maps as keys and a list of zoom levels as their values. For each zoom level there is a nested hash containing the statistics:</p>
<dl> 
<dt>count - Number of tiles</dt> 
 
<dt>maxage - Maximum age in seconds</dt> 
 
<dt>maxblocks - Maximum number of blocks</dt> 
 
<dt>maxsize - Maximum file size in bytes</dt> 
 
<dt>minage - Minimum age in seconds</dt> 
 
<dt>minblocks - Minimum number of blocks</dt> 
 
<dt>minsize - Minimum file size in bytes</dt> 
 
<dt>sumage - Sum of ages in seconds</dt> 
 
<dt>sumblocks - Sum of number of blocks</dt> 
 
<dt>sumsize - Sum of file size in bytes</dt> 

</dl>
<p>The sumage, sumblocks, and sumsize values can be divided by count to get the average.</p>
<p>This file can be displayed on a human readable format with the Program tirex-tiledir-stat. It is also read by several Munin plugins.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Returns 0 if no errors were found or 1 if there were errors. If there were errors parsing the command line 2 is returned.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
