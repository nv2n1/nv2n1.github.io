---

title: "hp-check(1)"
name: "hp-check"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp-check/"
description: "Checks dependency versions,permissions of HPLIP. (Run as 'python ./check.py' from the HPLIP tarball before installation.)"
---

<p>Checks dependency versions,permissions of HPLIP. (Run as 'python ./check.py' from the HPLIP tarball before installation.)</p> <h2>SYNOPSIS</h2>
<pre><code>hp-check [OPTIONS]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>Compile-time check:</dt> 
<dd>-c or --compile</dd> 
<dt>Run-time check:</dt> 
<dd>-r or --run or --runtime</dd> 
<dt>Compile and run-time checks:</dt> 
<dd>-b or --both (default)</dd> 
<dt>Set the logging level:</dt> 
<dd>-l&lt;level&gt; or --logging=&lt;level&gt; &lt;level&gt;: none, info*, error, warn, debug (*default)</dd> 
<dt>Run in debug mode:</dt> 
<dd>-g (same as option: -ldebug)</dd> 
<dt>Output plain text only:</dt> 
<dd>-t</dd> 
<dt>This help information:</dt> 
<dd>-h or --help</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>1. For checking for the proper build environment for the HPLIP supplied tarball (.tar.gz or .run),</dt> 
 
<dt>use the --compile or --both switches.</dt> 
 
<dt>2. For checking for the proper runtime environment for a distro supplied package (.deb, .rpm, etc),</dt> 
 
<dt>use the --runtime switch.</dt> 

</dl> <h2>AUTHOR</h2>
<p>HPLIP (HP Linux Imaging and Printing) is an HP developed solution for printing, scanning, and faxing with HP inkjet and laser based printers in Linux.</p> <h2>REPORTING BUGS</h2>
<p>The HPLIP Launchpad.net site <b>https://launchpad.net/hplip</b> is available to get help, report bugs, make suggestions, discuss the HPLIP project or otherwise contact the HPLIP Team.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001-18 HP Development Company, L.P.</p>
<p>This software comes with ABSOLUTELY NO WARRANTY. This is free software, and you are welcome to distribute it under certain conditions. See COPYING file for more details.</p>
