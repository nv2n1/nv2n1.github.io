---
title: "zypper-log(8)"
name: "zypper-log"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zypper-log/"
description: "zypper-log – Zypper logfile reader"
---

<p>zypper-log – Zypper logfile reader</p> <h2>SYNOPSIS</h2>
<pre><code>zypper-log [OPTIONS] [PID]</code></pre><h2>DESCRIPTION</h2>
<p><b>zypper-log</b> can read zypper’s logfiles. It can also handle rotated logfiles, and will open plain, xz, gz and bz2-compressed files.</p>
<p>By default <b>/var/log/zypper.log</b> will be read and a list of all <b>zypper</b> invocations is shown:</p>
 <pre>$ zypper-log
Reading /var/log/zypper.log ............... DONE
TIME              PID    VER      CMD
2013-10-15 11:01  2195   1.11.14  /usr/bin/zypper se spell
2013-10-15 11:03  2703   1.11.14  /usr/bin/zypper in aspell-en aspell-ispell aspell-de
2013-10-15 15:00  22463  1.11.14  /usr/bin/zypper lr -u
2013-10-15 15:00  22479  1.11.14  /usr/bin/zypper lr -s</pre> <p>When you provide a pid, you will get the complete log for the corresponding zypper run.</p> <h2>OPTIONS</h2>
<p><b>-d</b> <i>YYYY-MM-DD</i></p>
<p>Only view zypper runs of the specified day.</p>
<p><b>-l</b> <i>FILE</i></p>
<p>Only read this logfile.</p>
<p><b>-r</b> <i>NUMBER</i></p>
<p>Also read the <i>NUMBER</i> latest rotated logfiles.</p>
<p><b>--help</b></p>
<p>Print help and quit.</p> <h2>FILES</h2>
<p><b>/var/log/zypper.log</b></p>
<p><b>zypper</b> default logfile.</p>
<p><b>/var/log/YaST2/y2log</b></p>
<p>As YAST uses a similar logfile format, you should be able to scan the YAST logfiles as well, using the <b>-l</b> switch.</p> <h2>AUTHORS</h2>
<p>Dominik Heidler <i></i> &lt;dheidler@suse.de&gt;</p> <h2>SEE ALSO</h2>
<p>zypper(8)</p>
