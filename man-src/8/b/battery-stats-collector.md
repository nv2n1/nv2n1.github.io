---
title: "battery-stats-collector(8)"
name: "battery-stats-collector"
section: "8"
letter: "b"
url: "/docs/linux/man/8-battery-stats-collector/"
description: "battery-stats-collector – Collect statistics about battery charge"
---

<p>battery-stats-collector – Collect statistics about battery charge</p>
 <h2>SYNOPSIS</h2>
<pre><code>battery-stats-collector [option] ...</code></pre><h2>DESCRIPTION</h2>
<p>Does exactly as it says on the tin - it will collect information from the APM subsystem and write it to a log file.</p>
<p>Normally battery-stats-collector will be invoked by the system startup scripts.</p>
 <h2>OPTIONS</h2>
<p>battery-stats follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-o FILE<b>, --output </b>FILE</b></dt> 
<dd>Append statistics to the given file. The default filename is <b>/var/log/battery-stats</b></dd> 
<dt><b>-i <b>SECS</b><b>, --interval=</b><b>SECS</b></b></dt> 
<dd>Sampling intervals in seconds. If not specified, stats will be collected every 30 seconds.</dd> 
<dt><b>-F <b>COUNT</b><b>, --flush=</b><b>COUNT</b></b></dt> 
<dd>Flushes data to the log file every COUNT samples. A value of zero turns off flushing altogether. If left unspecified, battery-stats-collector will assume a value of 1, i.e. flush at every write. Setting the value too low will tend to keep the disk spinning (and use battery needlessly). Setting the value too high will loose statistics in case of an improper shutdown. <br/> Note that since battery-stats-collector uses the standard Ansi C library, data will still be flushed periodically (regardless of this setting) once the buffer fills up. The size of the buffer is platform dependent, but 4Kb and 8Kb seem pretty normal.</dd> 
<dt><b>-b <b>NUM</b><b>, --battery-num=</b><b>NUM</b></b></dt> 
<dd>Read information about battery number NUM. (In case you have multiple batteries installed).</dd> 
<dt><b>-1, --once</b></dt> 
<dd>Only collect a single sample and exit. The default is to loop continiously.</dd> 
<dt><b>-I, --ignore-missing-battery</b></dt> 
<dd>Keeps quiet about missing batteries. This stops the warnings on stderr/syslog that would otherwise occur when the battery is missing.</dd> 
<dt><b>-s, --syslog</b></dt> 
<dd>Log error messages to syslog, rather than stderr. Note that messages regarding invalid command line parameters will still go to stderr.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of battery-stats-collector and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options and exit.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/log/battery-stats</b></dt> 
<dd>Default file for writing battery charge samples to.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>battery-graph</b>(1) <br/> Newer versions of this program may (or may not) be available at <i>http://karl.jorgensen.com/battery-stats</i></p>
 <h2>AUTHOR</h2>
<p>This manual page was written initially written by Karl E. Jorgensen &lt;karl@jorgensen.com&gt;, for the Debian GNU/Linux system (but may be used by others). <br/> Adapted by Antonio Radici &lt;antonio@dyne.org&gt; to include libacpi and autotools support, see History for details. <br/> Kevin Funk &lt;kevin@kfunk.org&gt; took over maintainership in 2012.</p>
