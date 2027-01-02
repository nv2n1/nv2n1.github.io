---
title: "tirex-batch(1)"
name: "tirex-batch"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tirex-batch/"
description: "tirex-batch – send rendering requests to tirex master"
---

<p>tirex-batch – send rendering requests to tirex master</p> <h2>SYNOPSIS</h2>
<pre><code>tirex-batch [OPTIONS] [INIT]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run in debug mode. You'll see the actual messages sent and received.</dd> 
<dt><b>-c</b>, <b>--config=DIR</b></dt> 
<dd>Use the config directory DIR instead of /etc/tirex.</dd> 
<dt><b>-n</b>, <b>--num=NUM</b></dt> 
<dd>Try to keep the number of jobs in the queue below this number (Only checked once per second). Disable with NUM=0.</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>Quit if the number of jobs in the queue is higher than the number given with -n. Without -q, tirex-batch would wait, and continue to fill the queue once it has gone below the threshold.</dd> 
<dt><b>-p</b>, <b>--prio=PRIO</b></dt> 
<dd>Priority for requests.</dd> 
<dt><b>-e</b>, <b>--expire=TIME</b></dt> 
<dd>Expire time (seconds since epoch) for jobs. If it starts with '+', number of seconds added to current time.</dd> 
<dt><b>-f</b>, <b>--filter</b></dt> 
<dd>Add filters to metatile selection, see section FILTERS.</dd> 
<dt><b>--remove</b></dt> 
<dd>Send remove request instead of rendering request. Jobs will be removed from the queue.</dd> 
<dt><b>--count-only</b></dt> 
<dd>Only count how many metatiles would be rendered, do not actually send the requests. This will take the filters into account, so it will possibly check the disk for thousands of files!</dd>
</dl> <h2>DESCRIPTION</h2>
<p>INIT is a string describing a range of tiles. If no INIT string is given on the command line, tirex-batch reads init strings from STDIN, one per line.</p>
<p>Several different ways of describing the tiles are allowed:</p>
<p>Single metatile: <br/> map=foo x=4 y=7 z=15 (coordinates will be rounded to metatile numbers)</p>
<p>Multiple metatiles: <br/> map=foo x=0-32 y=16-32 z=15</p>
<p>Using longitude and latitude ranges (8 to 9 degrees longitude, 48 to 49 degrees latitude) <br/> map=foo lon=8,9 lat=48,49 z=15-17</p>
<p>Using a bounding box (8 to 9 degrees longitude, 48 to 49 degrees latitude) <br/> map=foo bbox=8,48,9,49 z=15-17</p>
<p>Multiple maps are allowed, too: <br/> map=foo,bar</p>
<p>You can use a z range (z=10-15). This does not work together with x and y ranges, but works with lon/lat ranges.</p>
<p>Ranges of x, y, and z numbers are written as &quot;MIN,MAX&quot; or &quot;MIN-MAX&quot;. Ranges of lon and lat are written as &quot;MIN,MAX&quot; (lon and lat can be negative, so range with &quot;-&quot; is problematic).</p>
<p>You can also just give a pathname of a metatile file as INIT string. It has to start with './' or '/'. The first directory component must be the name of the map.</p> <h2>FILTERS</h2>
<p>FILTER is a ;-separated list of filter options. Metatiles not matching the filter are skipped.</p>
<p>Filter Options:</p>
<dl> 
<dt><b>exists</b></dt> 
<dd>Matches if the meta tile exists on disk.</dd> 
<dt><b>not-exists</b></dt> 
<dd>Matches if the meta tile does not exist on disk.</dd> 
<dt><b>older(time)</b></dt> 
<dd>Matches if the meta tile's last modification time is before the given Unix time stamp (seconds since the epoch, 1970-01-01 00:00:00). Also matches if the meta tile does not exist on disk. If you want to match only files older than the given date which do actually exist, add the <i>exists</i> filter.</dd> 
<dt><b>older(filename)</b></dt> 
<dd>Instead of the time in seconds since the epoch you can also enter a filename here. The mtime (last modified) of this file will be used. tirex-batch will exit with return code 2 if the file does not exist.</dd> 
<dt><b>newer(time)</b></dt> 
<dd>Matches if the meta tile's last modification time is after the given Unix time stamp (seconds since the epoch, 1970-01-01 00:00:00). Also matches if the meta tile does not exist on disk. If you want to match only files newer than the given date which do actually exist, add the <i>exists</i> filter.</dd> 
<dt><b>newer(filename)</b></dt> 
<dd>Instead of the time in seconds since the epoch you can also enter a filename here. The mtime (last modified) of this file will be used. tirex-batch will exit with return code 2 if the file does not exist.</dd> 
<dt><b>multi(count,num)</b></dt> 
<dd>A magic filter that divides all meta tiles up in <i>count</i> classes, and matches only if the current meta tile is in class <i>num</i> of these. Hence the allowed range for <i>num</i> is always 0..<i>count</i>-1. Currently only <i>count</i>=2 is supported. This filter can be used to distribute rendering requests among different tile servers (which may or may not then use <i>tirex-syncd</i> to share resulting tiles).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tirex/tirex.conf</i></dt> 
<dd>The configuration file.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Returns 0 on success, 1 if there was a problem sending the request and 2 if there was a problem parsing the command line or init string.</p> <h2>SEE ALSO</h2>
<p>&lt;http://wiki.openstreetmap.org/wiki/Tirex&gt;</p> <h2>AUTHORS</h2>
<p>Frederik Ramm &lt;frederik.ramm@geofabrik.de&gt;, Jochen Topf &lt;jochen.topf@geofabrik.de&gt; and possibly others.</p>
