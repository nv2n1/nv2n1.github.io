---

title: "nfexpire(1)"
name: "nfexpire"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfexpire/"
description: "nfexpire – manage expiration of flow files based on time or volume."
---

<p><code>nfexpire</code> – manage expiration of flow files based on time or volume.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>nfexpire</code></td> <td><code>-l</code> <var>directory</var></td> </tr>
</table><table> <tr> <td><code>nfexpire</code></td> <td><code>-r</code> <var>directory</var></td> </tr>
</table><table> <tr> <td><code>nfexpire</code></td> <td><code>-e</code> <var>directory</var> [<code>-s</code> <var>maxsize</var>] [<code>-t</code> <var>maxlife</var>] [<code>-w</code> <var>watermark</var>] [<code>-T</code> <var>runtime</var>]</td> </tr>
</table><table> <tr> <td><code>nfexpire</code></td> <td><code>-u</code> <var>path</var> [<code>-s</code> <var>maxsize</var>] [<code>-t</code> <var>maxlife</var>] [<code>-w</code> <var>watermark</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>nfexpire</code> manages the expiration of netflow data files based on their lifetime and/or the total volume of all flow files. The flow files are usually created be any nfdump collector ( <var>nfcapd</var> <var>sfcapd</var> or <var>nfpcapd</var> )</p>
<p><code>nfexpire</code> is used to setup the expire parameters (maintenance mode) or to actually run the expire process (expire mode) based on these parameters. The expire process can be triggered by either a cron job, by the collector process itself (nfcapd, sfcapd auto expire mode), or by running <code>nfexpire</code> manually.</p>
<p><code>nfexpire</code> interacts with the collector, therefore it is safe to setup and expire files from a directory which is used by any collector to store flow files.</p>
<p><code>nfexpire</code> stores a statistics file <var>.nfstat</var> in the given directory to maintain the status and parameters. You should not modify this file manually unless you know what you do. The <var>directory</var> argument for <code>nfexpire</code> corresponds to the <var>-l</var> argument on the collector command line.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-l</code> <var>directory</var></dt> 
<dd>List the current expire statistics from directory datadir. If this is the first time <code>nfexpire</code> runs on this <var>directory</var> it automatically rescans the flow files first to update the statistics. If this an active data directory used by any collector, the statistics are updated automatically.</dd> 
<dt><code>-r</code> <var>directory</var></dt> 
<dd>Rescans the data directory, even if a statistics file already exist. This command can be used to update the statistics after a disk full event, after manually changing the compression of the files, or if files have been deleted manually or manipulated otherwise.</dd> 
<dt><code>-e</code> <var>directory</var></dt> 
<dd>Expire data files according to the parameters <var>maxsize</var> and <var>maxlife</var>. The expire parameters are taken from the statfile, if they were previously set with <code>-u</code> or they can be overwritten with the additional options <code>-s</code> <code>-t</code> and <code>-w</code>. Files are deleted from the oldest towards the latest according both limits and stops at the <var>watermark</var> below the limit.</dd> 
<dt><code>-u</code> <var>directory</var></dt> 
<dd>Updates the expire parameters such as size and lifetime limits, specified by <code>-s</code> <code>-t</code> and <code>-w</code> and stores them in the statfile as default values. Any running collector process in auto expire mode will take these new values starting with the next expire cycle. Running nfexpire the next time in expire mode will take these new parameters unless they will be overwritten by the arguments <code>-s</code> <code>-t</code> and <code>-w</code>.</dd> 
<dt><code>-s</code> <var>maxsize</var></dt> 
<dd>This option sets the max size limit for all data files. <var>maxsize</var> accepts values such as 100M, 100MB 1G 1.5G (number + quantity factor) etc. Accpeted size factors are K, KB, M, MB, G, GB and T, TB. If no factor is given, bytes (B) is assumed. A value of 0 disables the max size limit.</dd> 
<dt><code>-t</code> <var>maxlife</var></dt> 
<dd>This option sets the max lifetime for the data files. <var>maxlife</var> accepts values such as 31d, 240H 1.5d (number + quantity factor) etc. Accpeted time factors are w (weeks) d (days) H (hours). If no factor is given, hours (H) is assumed. A value of 0 disables the max lifetime limit.</dd> 
<dt><code>-w</code> <var>watermark</var></dt> 
<dd>This options sets the water mark in % of any limit. It applies to both limits <var>maxsize</var> and <var>maxlife</var>. The expire process is triggered if any of the limits are hit and stops, if the new value reaches the <var>watermark</var> level in % of the limit. This means files are allowed to grow between <var>watermark</var> % lower level and 100% upper level. The default for <var>watermark</var> is 95%.</dd> 
<dt><code>-T</code> <var>runtime</var></dt> 
<dd>This option forces <code>nfexpire</code> to end the expire task after <var>runtime</var> seconds, even if the task is not yet completed. <code>nfexpire</code> updates the statistics and exists cleanly, so it will pick up next time where it left. By default nfexpire runs until the task is done.</dd> 
<dt><code>-p</code></dt> 
<dd>This option puts <code>nfexpire</code> in profile mode. Only legacy NfSen will need this option.</dd> 
<dt><code>-Y</code></dt> 
<dd>This option prints a NfSen compatible statistic. Only legacy NfSen will need this option.</dd> 
<dt><code>-h</code></dt> 
<dd>Print help text on stdout with all options and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><code>nfexpire</code> returns 0 on success and 255 otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-nfdump/">nfdump</a>(1) <a href="/docs/linux/man/1-nfcapd/">nfcapd</a>(1) <a href="/docs/linux/man/1-sfcapd/">sfcapd</a>(1)</p>
