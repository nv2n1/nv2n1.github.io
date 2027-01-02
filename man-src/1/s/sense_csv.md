---
title: "sense_csv(1)"
name: "sense_csv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sense_csv/"
description: "sense_csv – Sense HAT CSV conversion tool"
---

<p>sense_csv – Sense HAT CSV conversion tool</p>
<p>Converts a Sense HAT recording to CSV format, for the purposes of debugging or analysis.</p> <h2>SYNOPSIS</h2>
<pre><code>sense_csv [-h] [--version] [-q] [-v] [-l FILE] [-P]
          [--timestamp-format TIMESTAMP_FORMAT] [--header] input output</code></pre><h2>DESCRIPTION</h2> <dl> 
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
<dt><b>--timestamp-format FMT</b></dt> 
<dd>the format to use when outputting the record timestamp (default: ISO8601 format, which is &quot;%Y-%m-%dT%H:%M:%S.%f&quot;; see <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> for information on valid format parameters)</dd>
</dl><dl> 
<dt><b>--header</b></dt> 
<dd>if specified, output column headers at the start of the output</dd>
</dl><h2>EXAMPLES</h2>
<p>To convert a recording to CSV, simply run <b>sense_csv</b> with the recorded file as the first filename, and the output CSV file as the second:</p> 
<pre>$ sense_csv experiment.hat experiment.csv
</pre>
<p>By default, only the data is output, with the columns defined as follows:</p> <dl> 
<dt>1.</dt> 
<dd>Timestamp - the moment in time at which the readings were taken (note that as the Pi lacks a real-time clock, this is likely to be inaccurate unless the clock has been set with NTP).</dd> 
<dt>2.</dt> 
<dd>Pressure - the reading from the pressure sensor in hectopascals (hPa).</dd> 
<dt>3.</dt> 
<dd>Temperature - the temperature reading from the pressure sensor in degrees celsius (°C).</dd> 
<dt>4.</dt> 
<dd>Humidity - the reading from the humidity sensor in % humidity.</dd> 
<dt>5.</dt> 
<dd>Temperature - the temperature reading from the humidity sensor in degrees celsius (°C).</dd> 
<dt>6.</dt> 
<dd>Accelerometer X-axis - the acceleration reading along the X-axis of the HAT in g.</dd> 
<dt>7.</dt> 
<dd>Accelerometer Y-axis.</dd> 
<dt>8.</dt> 
<dd>Accelerometer Z-axis.</dd> 
<dt>9.</dt> 
<dd>Gyroscope X-axis - the angular rate of change around the X-axis of the HAT in degrees per second.</dd> 
<dt>10.</dt> 
<dd>Gyroscope Y-axis.</dd> 
<dt>11.</dt> 
<dd>Gyroscope Z-axis.</dd> 
<dt>12.</dt> 
<dd>Compass X-axis - the magnetometer reading along the X-axis in micro-teslas.</dd> 
<dt>13.</dt> 
<dd>Compass Y-axis.</dd> 
<dt>14.</dt> 
<dd>Compass Z-axis.</dd> 
<dt>15.</dt> 
<dd>Orientation X-axis - the computed orientation of the HAT as radians rotation (-π to +π) about the X-axis.</dd> 
<dt>16.</dt> 
<dd>Orientation Y-axis.</dd> 
<dt>17.</dt> 
<dd>Orientation Z-axis.</dd>
</dl><p>If you wish to include column headers as the first row of data, simply specify the <b>--header</b> option:</p> 
<pre>$ sense_csv --header experiment.hat experiment.csv
</pre>
<p>If <b>-</b> is specified for either filename, <b>sense_csv</b> will read from stdin, or write to stdout. This can be used in conjunction with other standard command line utilities for all sorts of effects. For example, to produce a CSV file containing only the timestamps, humidity, and accelerometer readings:</p> 
<pre>$ sense_csv --header experiment.hat - | cut -d, -f1,4,6-8 &gt; experiment.csv
</pre>
<h2>Author</h2>
<p>Raspberry Pi Foundation</p> <h2>Copyright</h2>
<p>2016-2025 Raspberry Pi Foundation</p>
