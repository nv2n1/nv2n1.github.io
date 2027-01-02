---
title: "dbuck(1)"
name: "dbuck"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbuck/"
description: "dbuck – format output from pdsh command or similar"
---

<p>dbuck – format output from pdsh command or similar</p>
 <h2>SYNOPSIS</h2>
<pre><code>dbuck [OPTIONS] &lt;DATA
dbuck [OPTIONS] --previous</code></pre><h2>DESCRIPTION</h2>
<p>Reads data from stdin (or cache file if --previous is given) and outputs a human readable report on stdout.</p>
<p>dbuck is similar to dshbak but is targeted at numerical data such as temperatures, power consumption, loadavg etc. Output is a bucket sorted table, a sort of histogram.</p>
<p>Data is assumed to be N lines of column wise space separated integers or decimal numbers. By default dbuck will autodetect the column to use (picking the first valid one) and sort everything into five (linear) buckets. Any line missing numerical data at the targeted column will be ignored. A complete copy of the data will also be saved for future use (see --previous).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message</dd> 
<dt><b>-a, --anonymous</b></dt> 
<dd>Anonymous data, only handle data (implies --bars and allows -k to be any value including zero). See example 2 below.</dd> 
<dt><b>-b, --bars</b></dt> 
<dd>Draw histogram style bars instead of list of keys. Can be scaled down to fit terminal with -S,--chop-long-lines.</dd> 
<dt><b>--color=</b><i>WHEN</i></dt> 
<dd>Allow colors in output; WHEN can be 'always', 'never', 'auto' (default: 'auto')</dd> 
<dt><b>--no-cache</b></dt> 
<dd>Do not save a copy of the data in a cache file. By default dbuck will save data in a per user per session cache file for later use with --previous.</dd> 
<dt><b>--highlight=</b><i>HOSTLIST</i><b>,--highlight-hostlist=</b><i>HOSTLIST</i></dt> 
<dd>Highlight the specified HOSTLIST in the output table using colors.</dd> 
<dt><b>-r </b><i>LOW-HI</i><b>, --range=</b><i>LOW-HI</i></dt> 
<dd>Explicitly specify a range from minimum value of lowest bucket to maximum value of highest bucket (default: minimum value to maximum value seen in input data). Both LOW and HI can be negative numbers (integers or decimal).</dd> 
<dt><b>-k </b><i>KEY</i><b>, --key=</b><i>KEY</i></dt> 
<dd>Use data at position KEY (default: auto). dbuck counts from 0 but field 0 is normally reserved for index/hostname. This means that in normal mode -k can range from 1 to the number of fields while in anonymous mode (-a/--anonymous) -k can also be 0.</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>Make dbuck generate buckets from zero (0.0) instead of lowest value seen in indata.</dd> 
<dt><b>-o, --show-overflow</b></dt> 
<dd>Include two extra buckets for overflow and underflow. This option is only valid with a custom range (--range or --zero). Default behavior is to otherwise only count the over- and underflows and present them in the statistical summary.</dd> 
<dt><b>-n </b><i>NBUCKETS</i><b>, --nbuckets=</b><i>NBUCKETS</i></dt> 
<dd>Number of buckets to use (default: 5)</dd> 
<dt><b>-p, --previous</b></dt> 
<dd>Read data from cache file instead of from stdin. Cache files are saved by default per user per session unless disabled by --no-cache.</dd> 
<dt><b>-s, --statistics</b></dt> 
<dd>Output a statistical summary (min, max, mean, sum, ...)</dd> 
<dt><b>-S, --chop-long-lines</b></dt> 
<dd>Chop too long lines / enforce one output line per bucket</dd> 
<dt><b>-t </b><i>FIELD_SEPARATORS</i><b>, --field-separators=</b><i>FIELD_SEPARATORS</i></dt> 
<dd>Additional field separators, space not optional (default: &quot;&quot;)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>--debug</b></dt> 
<dd>Output debugging information  </dd>
</dl> <h2>EXAMPLE 1</h2>
<p>$ cat test/dbuck.testdata <br/> n1: 139 W <br/> n11: 128 W <br/> n13: 127 W <br/> n9: 127 W <br/> ...</p>
<dl> 
<dt>$ cat test/dbuck.testdata | ./dbuck -s -n 4 --verbose</dt> 
<dd>Info: auto-detect unanimously selected key: 1 <br/> Info: Creating simple linear bucket set <br/> Statistical summary <br/> -------------------------------------- <br/> Number of values : 30 <br/> Number of rejected lines : 0 <br/> Min value : 115.000000 <br/> Max value : 209.000000 <br/> Mean : 135.466667 <br/> Median : 127.005617 <br/> Standard deviation : 25.807956 <br/> Sum : 4064.000000 <p> <br/> LOW- HI: CNT HOSTLIST <br/> -------------------------------------- <br/> 115.00-138.50: 24 n[7-30] <br/> 138.50-162.00: 2 n[1,3] <br/> 162.00-185.50: 1 n6 <br/> 185.50-209.00: 3 n[2,4-5]</p> </dd>
</dl> <h2>EXAMPLE 2</h2>
<p>Process resident size and total vm size from ps using the --anonymous option. Unlike the example above there's no hostname associated with each data point so this implies --bars.</p>
<dl> 
<dt>$ ps -eo rss,vsize | ./dbuck --anonymous --chop-long-lines --verbose</dt> 
<dd>Info: auto-detect unanimously selected key: 0 <br/> Info: rejected line: &quot;RSS VSZ&quot; <br/> LOW- HI: CNT HOSTLIST <br/> -------------------------------------------------------------- <br/> 0.00-116425.60: 271 #################################### <br/> 116425.60-232851.20: 16 ## <br/> 232851.20-349276.80: 3 <br/> 349276.80-465702.40: 3 <br/> 465702.40-582128.00: 1</dd> 
<dt>Allowing dbuck to automatically find data, it picked up the RSS value (selected key: 0). Now we'll specify &quot;-k 1&quot; to select the vsize data in column 1.</dt> 
 
<dt>$ ps -eo rss,vsize | ./dbuck --anonymous --chop-long-lines -k 1</dt> 
<dd>0.00- 53763877.60: 293 ############################## <br/> 53763877.60-107527755.20: 0 <br/> 107527755.20-161291632.80: 0 <br/> 161291632.80-215055510.40: 0 <br/> 215055510.40-268819388.00: 1</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Peter Kjellström &lt;cap@nsc.liu.se&gt;.</p>
<p>The program is published part of python-hostlist at http://www.nsc.liu.se/~kent/python-hostlist/</p>
 <h2>SEE ALSO</h2>
<p><i>hostlist</i> (1) <i>pdsh</i> (1) <i>dshbak</i> (1)</p>
