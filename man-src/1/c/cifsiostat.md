---

title: "cifsiostat(1)"
name: "cifsiostat"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cifsiostat/"
description: "cifsiostat – Report CIFS statistics."
---

<p>cifsiostat – Report CIFS statistics.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cifsiostat [ -h ] [ -k | -m ] [ -t ] [ -V ] [ -y ] [ --dec={ 0
    | 1 | 2 } ] [ --human ] [ -o JSON ] [ --pretty ] [ interval [
    count ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cifsiostat</b> command displays statistics about read and write operations on CIFS filesystems.</p>
<p>The <i>interval</i> parameter specifies the amount of time in seconds between each report. The first report contains statistics for the time since system startup (boot), unless the <b>-y</b> option is used (in this case, the first report is omitted). Each subsequent report contains statistics collected during the interval since the previous report. A report consists of a CIFS header row followed by a line of statistics for each CIFS filesystem that is mounted. The <i>count </i>parameter can be specified in conjunction with the <i>interval </i> parameter. If the <i>count </i>parameter is specified, the value of <i>count </i> determines the number of reports generated at <i>interval </i>seconds apart. If the <i>interval </i> parameter is specified without the <i>count </i>parameter, the <b>cifsiostat </b>command generates reports continuously.</p>
 <h2>REPORT</h2>
<p>The CIFS report provides statistics for each mounted CIFS filesystem. The report shows the following fields:</p>

<dl> 
<dt>Filesystem:</dt> 
<dd>This columns shows the mount point of the CIFS filesystem.</dd> 
<dt>rB/s (rkB/s, rMB/s)</dt> 
<dd>Indicate the average number of bytes (kibibytes, mebibytes) read per second.</dd> 
<dt>wB/s (wkB/s, wMB/s)</dt> 
<dd>Indicate the average number of bytes (kibibytes, mebibytes) written per second.</dd> 
<dt>rop/s</dt> 
<dd>Indicate the number of 'read' operations that were issued to the filesystem per second.</dd> 
<dt>wop/s</dt> 
<dd>Indicate the number of 'write' operations that were issued to the filesystem per second.</dd> 
<dt>fo/s</dt> 
<dd>Indicate the number of open files per second.</dd> 
<dt>fc/s</dt> 
<dd>Indicate the number of closed files per second.</dd> 
<dt>fd/s</dt> 
<dd>Indicate the number of deleted files per second.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dec={ 0 | 1 | 2 }</b></dt> 
<dd>Specify the number of decimal places to use (0 to 2, default value is 2).</dd> 
<dt><b>-h</b></dt> 
<dd>This option is equivalent to specifying <b>--human --pretty</b>.</dd> 
<dt><b>--human</b></dt> 
<dd>Print sizes in human readable format (e.g. 1.0k, 1.2M, etc.) The units displayed with this option supersede any other default units (e.g. kibibytes, sectors...) associated with the metrics.</dd> 
<dt><b>-k</b></dt> 
<dd>Display statistics in kibibytes per second.</dd> 
<dt><b>-m</b></dt> 
<dd>Display statistics in mebibytes per second.</dd> 
<dt><b>-o JSON</b></dt> 
<dd>Display the statistics in JSON (JavaScript Object Notation) format. JSON output field order is undefined, and new fields may be added in the future.</dd> 
<dt><b>--pretty</b></dt> 
<dd>Make the CIFS report easier to read by a human.</dd> 
<dt><b>-t</b></dt> 
<dd>Print the time for each report displayed. The timestamp format may depend on the value of the <b>S_TIME_FORMAT </b>environment variable (see below).</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number then exit.</dd> 
<dt><b>-y</b></dt> 
<dd>Omit first report with statistics since system boot, if displaying multiple records at given interval.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The <b>cifsiostat </b>command takes into account the following environment variables: </p>
<dl> 
<dt><b>S_COLORS</b></dt> 
<dd>By default statistics are displayed in color when the output is connected to a terminal. Use this variable to change the settings. Possible values for this variable are <b>never</b>, <b>always </b>or <b>auto </b>(the latter is equivalent to the default settings). <br/> Please note that the color (being red, yellow, or some other color) used to display a value is not indicative of any kind of issue simply because of the color. It only indicates different ranges of values.</dd> 
<dt><b>S_COLORS_SGR</b></dt> 
<dd>Specify the colors and other attributes used to display statistics on the terminal. Its value is a colon-separated list of capabilities that defaults to <b>I=32;22:N=34;1:Z=34;22</b>. Supported capabilities are:</dd>
</dl> <dl> 
<dt><b>I=</b></dt> 
<dd>SGR substring for filesystem names.</dd> 
<dt><b>N=</b></dt> 
<dd>SGR substring for non-zero statistics values.</dd> 
<dt><b>Z=</b></dt> 
<dd>SGR substring for zero values.</dd>
</dl> <dl> 
<dt><b>S_TIME_FORMAT</b></dt> 
<dd>If this variable exists and its value is <b>ISO</b> then the current locale will be ignored when printing the date in the report header. The <b>cifsiostat</b> command will use the ISO 8601 format (YYYY-MM-DD) instead. The timestamp displayed with option <b>-t </b>will also be compliant with ISO 8601 format.  </dd>
</dl> <h2>BUG</h2>
<p><i>/proc </i>filesystem must be mounted for <b>cifsiostat </b>to work.</p>
<p>Although <b>cifsiostat</b> displays units corresponding to kilobytes (kB), megabytes (MB)..., it actually uses kibibytes (kiB), mebibytes (MiB)... A kibibyte is equal to 1024 bytes, and a mebibyte is equal to 1024 kibibytes.</p>
 <h2>FILE</h2>
<p><i>/proc/fs/cifs/Stats </i>contains CIFS statistics.</p>
 <h2>AUTHORS</h2>
<p>Written by Ivana Varekova (varekova &lt;at&gt; redhat.com) <br/> Maintained by Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/1-pidstat/">pidstat</a></b>(1), <b><a href="/docs/linux/man/1-mpstat/">mpstat</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8), <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/1-tapestat/">tapestat</a></b>(1), <b><a href="/docs/linux/man/1-nfsiostat/">nfsiostat</a></b>(1)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>
