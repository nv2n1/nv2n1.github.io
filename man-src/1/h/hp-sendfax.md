---

title: "hp-sendfax(1)"
name: "hp-sendfax"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-sendfax/"
description: "PC send fax for HPLIP supported multifunction printers."
---

<p>PC send fax for HPLIP supported multifunction printers.</p> <h2>SYNOPSIS</h2>
<pre><code>hp-sendfax [DEVICE_URI|PRINTER_NAME] [MODE] [OPTIONS]</code></pre><h2>PRINTER|DEVICE-URI</h2>
<dl> 
<dt>To specify a device-URI:</dt> 
<dd>-d&lt;device-uri&gt; or --device=&lt;device-uri&gt;</dd> 
<dt>To specify a CUPS printer:</dt> 
<dd>-p&lt;printer&gt; or --printer=&lt;printer&gt;</dd>
</dl> <h2>MODE</h2>
<dl> 
<dt>Run in non-interactive mode:</dt> 
<dd>-n or --non-interactive</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>This help information:</dt> 
<dd>-h or --help</dd> 
<dt>Specify the fax number(s):</dt> 
<dd>-f&lt;number(s)&gt; or --faxnum=&lt;number(s)&gt; or --fax-num=&lt;number(s)&gt; or --num=&lt;number(s)&gt;(-n only)</dd> 
<dt>Specify the recipient(s):</dt> 
<dd>-r&lt;recipient(s)&gt; or --recipient=&lt;recipient(s)&gt; (-n only)</dd> 
<dt>Specify the groups(s):</dt> 
<dd>--group=&lt;group(s)&gt; or --groups=&lt;group(s)&gt; (-n only)</dd>
</dl> <h2>SEE ALSO</h2>
<p>hp-faxsetup hp-fab</p> <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
