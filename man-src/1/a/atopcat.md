---
title: "atopcat(1)"
name: "atopcat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atopcat/"
description: "atopcat – concatenate raw log files to stdout"
---

<p><b>atopcat</b> - concatenate raw log files to stdout</p> <h2>SYNOPSIS</h2>
<pre><code>atopcat [-dv] rawfile [rawfile]...</code></pre><h2>DESCRIPTION</h2>
<p>The program <i>atopcat</i> can be used to concatenate several raw log files into one stream (stdout). In this way, raw log files can be merged into one larger file by redirecting stdout to a file. Alternatively, merged data from several raw log files can be transferred directly into <i>atop</i> or <i>atopsar</i> via a pipe.</p>
<p>Options:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>dry-run: read logfile(s) but do not generate output on stdout</dd> 
<dt><b>-v</b></dt> 
<dd>verbose: print one line per sample containing date/time, interval length in seconds, compressed length of the system-level information, compressed length of the process-level information, compressed length of the cgroup-level information, and compressed length of the PID list.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Concatenate the raw log files of five contiguous working days, write it into a new raw log file for that week and view that week interactively:</p>
<dl> 
<dt><b>  atopcat /var/log/atop/atop_2024021[0-4] &gt; week_2024_7</b></dt> 
 
<dt><b>  atop -r week_2024_7</b></dt> 

</dl>
<p>Concatenate the raw log files of a week and view that week interactively (since <i>atop</i> reads from a pipe, previous intervals can not be retrieved while viewing):</p>
<dl> 
<dt><b>  atopcat /var/log/atop/atop_2024021[0-6] | atop -r -</b></dt> 

</dl>
<p>Concatenate all raw log files of January 2024 and generate parsable output about the CPU utilization:</p>
<dl> 
<dt><b>  atopcat /var/log/atop/atop_202401?? | atop -r - -PCPU</b></dt> 

</dl>
<p>Concatenate the daily raw log files of February 3 and 4, and generate a report about memory utilization from 14:00h on the first day till 11:00h on the second day:</p>
<dl> 
<dt><b>  atopcat /var/log/atop/atop_2024020[34] |</b></dt> 
<dd><b>  atopsar -m -r - -b 202402031400 -e 202402041100</b></dd>
</dl>
<p>Repair a raw log file from which the last interval has not been completely written (e.g. if you intend to expand the file with new samples):</p>
<dl> 
<dt><b>  atopcat /var/log/atop/atop_20240303 &gt; /tmp/repaired</b></dt> 

</dl>
<p>In the latter case, <b>atopcat</b> reports that the input file is incomplete and stops after the last consistent sample.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-atop/">atop</a>(1),</b> <b><a href="/docs/linux/man/1-atopsar/">atopsar</a>(1),</b> <b>atophide(1),</b> <b>atopconvert(1)</b> <br/> <b>https://www.atoptool.nl</b></p> <h2>AUTHOR</h2>
<p>Gerlof Langeveld (gerlof.langeveld@atoptool.nl)</p>
