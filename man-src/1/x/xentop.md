---

title: "xentop(1)"
name: "xentop"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xentop/"
description: "xentop – displays real-time information about a Xen system and domains"
---

<p>xentop – displays real-time information about a Xen system and domains</p> <h2>SYNOPSIS</h2>
<pre><code>xentop [-h] [-V] [-dSECONDS] [-n] [-r] [-v] [-f] [-b] [-iITERATIONS] [-z]</code></pre><h2>DESCRIPTION</h2>
<p><b>xentop</b> displays information about the Xen system and domains, in a continually-updating manner. Command-line options and interactive commands can change the detail and format of the information displayed by <b>xentop</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-d</b>, <b>--delay</b>=<i>SECONDS</i></dt> 
<dd>seconds between updates (default 3)</dd> 
<dt><b>-n</b>, <b>--networks</b></dt> 
<dd>output network information</dd> 
<dt><b>-x</b>, <b>--vbds</b></dt> 
<dd>output vbd block device data</dd> 
<dt><b>-r</b>, <b>--repeat-header</b></dt> 
<dd>repeat table header before each domain</dd> 
<dt><b>-v</b>, <b>--vcpus</b></dt> 
<dd>output VCPU data</dd> 
<dt><b>-f</b>, <b>--full-name</b></dt> 
<dd>output the full domain name (not truncated)</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>output data in batch mode (to stdout)</dd> 
<dt><b>-i</b>, <b>--iterations</b>=<i>ITERATIONS</i></dt> 
<dd>maximum number of iterations xentop should produce before ending</dd> 
<dt><b>-z</b>, <b>--dom0-first</b></dt> 
<dd>display dom0 first, ignoring interactive sorting</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p>All interactive commands are case-insensitive.</p>
<dl> 
<dt><b>D</b></dt> 
<dd>set delay between updates</dd> 
<dt><b>N</b></dt> 
<dd>toggle display of network information</dd> 
<dt><b>Q</b>, <b>Esc</b></dt> 
<dd>quit</dd> 
<dt><b>R</b></dt> 
<dd>toggle table header before each domain</dd> 
<dt><b>S</b></dt> 
<dd>cycle sort order</dd> 
<dt><b>V</b></dt> 
<dd>toggle display of VCPU information</dd> 
<dt><b>Arrows</b></dt> 
<dd>scroll domain display</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Judy Fischbach, David Hendricks, and Josh Triplett</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;xen-devel@lists.xenproject.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 International Business Machines Corp</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
