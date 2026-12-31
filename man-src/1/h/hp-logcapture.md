---

title: "hp-logcapture(1)"
name: "hp-logcapture"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-logcapture/"
description: "Captures the HPLIP log files."
---

<p>Captures the HPLIP log files.</p> <h2>SYNOPSIS</h2>
<pre><code>[su -c /sudo] hp-logcapture [USER INFO] [OPTIONS]</code></pre><h2>SYNOPSIS</h2>
<p><b>e.g. su -c 'hp-logcapture'</b></p> <h2>USER INFO</h2>
<dl> 
<dt>User name for which logs to be collected:</dt> 
<dd>--user=&lt;username&gt;</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>This help information:</dt> 
<dd>-h or --help</dd> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>Run in debug mode:</dt> 
<dd>-g (same as option: -ldebug)</dd>
</dl> <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
