---

title: "fmscan(1)"
name: "fmscan"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fmscan/"
description: "fmscan – scan FM band for radio stations"
---

<p>fmscan – scan FM band for radio stations</p> <h2>SYNOPSIS</h2>
<pre><code>fm [ -h ] [ -d device ] [ -t tuner ] [ -s freq ] [ -e freq ] [ -i freq ] [ -q ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fmscan</b> is a program to scan a frequency band for radio stations, using the video4linux interface introduced in 2.1.x series Linux kernels. It shows which ones have a accumulated signal strength of 50% or higher.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a usage message to standard output, and exit.</dd> 
<dt><b>-d </b><i>device</i></dt> 
<dd>Sets <i>device</i> as the device to tune. The default is <b>/dev/radio0</b>.</dd> 
<dt><b>-t </b><i>tuner</i></dt> 
<dd>Sets <i>tuner</i> as the tuner on the selected device to adjust. The default is tuner 0. Most radio devices have only a single tuner.</dd> 
<dt><b>-s </b><i>freq</i></dt> 
<dd>Starting frequency for scan, in MHz. Default: 87.9.</dd> 
<dt><b>-e </b><i>freq</i></dt> 
<dd>Ending frequency for scan, in MHz. Default: 107.9.</dd> 
<dt><b>-i </b><i>freq</i></dt> 
<dd>Increment between scanned channels, in MHz. Default: 0.2.</dd> 
<dt><b>-t </b><i>percent</i></dt> 
<dd>Signal strength threshold to consider a channel. Default: 50%.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Suppresses progress output.</dd>
</dl> <h2>BUGS</h2>
<p>This process can take a while, and results vary greatly depending on the radio card in use. If your card's hardware cannot report signal strength, it will not produce useful results.</p>
<p>This program may not do much if your radio card's driver doesn't support fine tuning in 1/16000 MHz offsets. By default, V4L2 assumes 1/16 MHz tuning units, which introduces evil rounding errors on many frequencies.</p>
<p>Supports only tuner 0 on any given device.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Additional documentation:</dt> 
<dd><b>/usr/share/doc/fmtools</b></dd> 
<dt>The fmtools homepage:</dt> 
<dd><b>http://benpfaff.org/fmtools</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Russell Kroll &lt;rkroll@exploits.org&gt;, now maintained by Ben Pfaff &lt;blp@cs.stanford.edu&gt;. This manpage is written by Ben Pfaff.</p>
