---
title: "hp-check-plugin(1)"
name: "hp-check-plugin"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-check-plugin/"
description: "hp-check-plugin – Auto config utility for HPLIP supported multifunction Devices for installing proprietary plug-ins."
---

<h2>NAME0p-check-plugin - AutoConfig Utility for Plug-in Installation</h2> <h2>DESCRIPTION</h2>
<p>Auto config utility for HPLIP supported multifunction Devices for installing proprietary plug-ins.</p> <h2>SYNOPSIS</h2>
<pre><code>hp-check-plugin [OPTIONS] [USB bus:device]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>Install Plug-in through HP System Tray:</dt> 
<dd>-m (Default)</dd> 
<dt>Install Plug-in through hp-plugin:</dt> 
<dd>-p</dd> 
<dt>Download firmware into the device:</dt> 
<dd>-f</dd> 
<dt>This help information:</dt> 
<dd>-h or --help</dd> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>Run in debug mode:</dt> 
<dd>-g (same as option: -ldebug)</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Install plugin:</dt> 
<dd>$hp-check-plugin 001:002</dd> 
<dt>Install plugin and firmware:</dt> 
<dd>$hp-check-plugin -f 001:002</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>-m and -p options can't be used together. </dt> 

</dl> <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
