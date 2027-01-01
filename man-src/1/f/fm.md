---

title: "fm(1)"
name: "fm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fm/"
description: "fm – control frequency, volume, mute/unmute of FM radio card"
---

<p>fm – control frequency, volume, mute/unmute of FM radio card</p> <h2>SYNOPSIS</h2>
<pre><code>fm [ -h ] [ -o ] [ -q ] [ -d device ] [ -t tuner ] [ -T none | forever | time ] on | off | + | - | freq [ volume ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fm</b> is a program to control the frequency, volume, and mute/unmute state of an FM radio card, using the video4linux interface introduced in 2.1.x series Linux kernels.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Print a usage message to standard output, and exit.</dd> 
<dt><b>-o</b></dt> 
<dd>Ignore frequency range limits of card. Use if you suspect that the card supports a wider frequency range than its driver believes.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. Keeps information on station and volume from being printed on standard output.</dd> 
<dt><b>-d </b><i>device</i></dt> 
<dd>Sets <i>device</i> as the device to tune. The default is <b>/dev/radio0</b>.</dd> 
<dt><b>-t </b><i>tuner</i></dt> 
<dd>Sets <i>tuner</i> as the tuner on the selected device to adjust. The default is tuner 0. Most radio devices have only a single tuner.</dd> 
<dt><b>-T none </b>| <b>forever </b>| <i>time</i></dt> 
<dd>After tuning, sleep for the time specified or forever. Time is specified in seconds by default. A suffix of <b>m</b> indicates minutes, <b>h</b> indicates hours, or <b>d</b> indicates days.</dd>
<dd>The <b>-T</b> option is useful with radio card drivers that only maintain the tuner settings while the tuner's file descriptor remains open. Try using this option if running <b>fm</b> ordinarily produces only a single &quot;pop&quot; from your speakers.</dd></dl>
<dl> 
<dt><b>freq</b></dt> 
<dd>Frequency to tune the radio to, in MHz. For instance, <b>88.9</b> specifies a frequency of 88.9 MHz. AM tuner values are also specified in MHz; for instance, 530 kHz would be specified as <b>.530</b>.</dd> 
<dt><b>on</b></dt> 
<dd>Turn the radio on (unmute).</dd> 
<dt><b>off</b></dt> 
<dd>Turn the radio off (mute).</dd> 
<dt><b>volume</b></dt> 
<dd>Specify the desired volume, in percent. Not all radio devices support volume control.</dd> 
<dt><b>+</b></dt> 
<dd>Increase the current volume.</dd> 
<dt><b>-</b></dt> 
<dd>Decrease the current volume.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>fm</b> reads <i>$HOME</i><b>/.fmrc</b>, if it exists, to obtain default settings. Each line may take one of the following forms:</p>
<dl> 
<dt><b>VOL</b> percent</dt> 
<dd>Specifies default volume (default: 12.5%).</dd> 
<dt><b>INCR</b> percent</dt> 
<dd>Volume increment used for <b>+</b> and <b>-</b> options (default: 10%).</dd> 
<dt><b>TIME</b></dt> 
<dd>Default sleep time (default: <b>none</b>).</dd>
</dl>
<p>All other lines are ignored.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Additional documentation:</dt> 
<dd><b>/usr/share/doc/fmtools/README</b></dd> 
<dt>The fmtools homepage:</dt> 
<dd><b>http://benpfaff.org/fmtools</b></dd>
</dl> <h2>AUTHORS</h2>
<p>Russell Kroll &lt;rkroll@exploits.org&gt;, now maintained by Ben Pfaff &lt;blp@cs.stanford.edu&gt;. Sleep time feature contributed by Dave Ulrick &lt;d-ulrick@insightbb.com&gt;. This manpage written by Ben Pfaff.</p>
