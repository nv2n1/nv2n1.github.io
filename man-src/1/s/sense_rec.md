---
title: "sense_rec(1)"
name: "sense_rec"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sense_rec/"
description: "sense_rec – Sense HAT data recorder"
---

<p>sense_rec – Sense HAT data recorder</p>
<p>Records sensor readings from the Raspberry Pi Sense HAT in real time, outputting the results to a file for later playback or analysis. This is most useful for preparing records of experiments for use with the Sense HAT emulator. For example, a recording of a Sense HAT being dropped, a recording of a HAB &lt;https://en.wikipedia.org/wiki/High-altitude_balloon&gt; flight, a recording of the cycle of temperature over a few days, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>sense_rec [-h] [--version] [-q] [-v] [-l FILE] [-P] [-c CONFIG]
          [-d DURATION] [-f] output</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>show this help message and exit</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>show this program's version number and exit</dd>
</dl><dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>produce less console output</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>produce more console output</dd>
</dl><dl> 
<dt><b>-l FILE, --log-file FILE</b></dt> 
<dd>log messages to the specified file</dd>
</dl><dl> 
<dt><b>-P, --pdb</b></dt> 
<dd>run under PDB (debug mode)</dd>
</dl><dl> 
<dt><b>-c FILE, --config FILE</b></dt> 
<dd>the Sense HAT configuration file to use (default: <b>/etc/RTIMULib.ini</b>)</dd>
</dl><dl> 
<dt><b>-d SECS, --duration SECS</b></dt> 
<dd>the duration to record for in seconds (default: record until terminated with <b>Control</b>-<b>C</b>)</dd>
</dl><dl> 
<dt><b>-i SECS, --interval SECS</b></dt> 
<dd>the delay between each reading in seconds (default: the IMU polling interval, typically 0.003 seconds)</dd>
</dl><dl> 
<dt><b>-f, --flush</b></dt> 
<dd>flush every record to disk immediately; reduces chances of truncated data on power loss, but greatly increases disk activity</dd>
</dl><h2>EXAMPLES</h2>
<p>To record an experiment with the Sense HAT, simply execute <b>sense_rec</b> with the filename you wish to record the results:</p> 
<pre>$ sense_rec experiment.hat
</pre>
<p>By default, the recording will continue indefinitely. Press <b>Control</b>-<b>C</b> to terminate the recording. If you want to record for a specific duration, you can use the <b>--duration</b> option to specify the number of seconds:</p> 
<pre>$ sense_rec --duration 10 short_experiment.hat
</pre>
<p>This tool can be run simultaneously with scripts that use the Sense HAT. Simply start your script in one terminal, then open another to start <b>sense_rec</b>. Alternatively, you can use the shell's job control facilities to start recording in the background:</p> 
<pre>$ sense_rec experiment.hat &amp;
$ python experiment.py
...
$ kill %1
</pre>
<p><b>Warning:</b></p> <p>Be aware that other scripts attempting to use the HAT's sensors will likely obtain different readings than they would have if run standalone. Some of the HAT's sensors are affected by their query-rate, and <b>sense_rec</b> drives all sensors at close to their maximum rate.</p><p>If <b>-</b> is specified as the output file, <b>sense_rec</b> will write its output to stdout. This can be used to reduce the disk space required for long output by piping the output through a compression tool like <b>gzip</b>:</p> 
<pre>$ sense_rec - | gzip -c - &gt; experiment.hat.gz
</pre>
<p>When compressed in this manner the data typically uses approximately 3Kb per second (without <b>gzip</b> the recording will use approximately 10Kb of disk space per second). Use <b>gunzip</b> to de-compress the data for playback or analysis:</p> 
<pre>$ gunzip -c experiment.hat.gz | sense_play -
</pre>
<p>Another method of reducing the data usage is increasing the interval between readings (the default is the IMU polling interval which is an extremely short 3ms). Obviously a longer interval will reduce the &quot;fidelity&quot; of the recording; you will only see the sensors update at each interval during playback, however it can be extremely useful for very long recordings. For example, to record with a 1 second interval between readings for 24 hours:</p> 
<pre>$ sense_rec -i 1 -d $((24*60*60)) one_day_experiment.hat
</pre>
<p>Finally, you can use pipes in conjunction with <b>sense_csv</b> to produce CSV output directly:</p> 
<pre>$ sense_rec - | sense_csv - experiment.csv
</pre>
<p>Be warned that CSV data is substantially larger than the binary format (CSV data uses approximately 25Kb per second at the default interval).</p> <h2>Author</h2>
<p>Raspberry Pi Foundation</p> <h2>Copyright</h2>
<p>2016-2025 Raspberry Pi Foundation</p>
