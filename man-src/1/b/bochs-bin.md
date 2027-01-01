---
title: "bochs-bin(1)"
name: "bochs-bin"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bochs-bin/"
description: "bochs – Portable x86 Emulator."
---

<p>bochs – Portable x86 Emulator.</p> <h2>SYNOPSIS</h2>
<pre><code>bochs [bochs_options] [bochsrc_options]</code></pre><h2>DESCRIPTION</h2>
<p>Bochs is a portable Intel Architecture 32 (x86) emulator that runs on most popular operating systems. Inside the emulator, it can run many operating systems including Linux and Microsoft(R) Windows(R).</p> <h2>OPTIONS</h2>
<p>When you run Bochs without one of the following options, it will search for a configuration file called .bochsrc in the current directory and your home directory and display the start menu.</p>
<dl> 
<dt><b>-q</b></dt> 
<dd>With this option the start menu will be skipped after loading the configuration file.</dd> 
<dt><b>-f configfile</b></dt> 
<dd>This option specifies the name of the configuration file.</dd> 
<dt><b>-qf configfile</b></dt> 
<dd>When you run Bochs with this option, it will skip the start menu and use the specified configuration file.</dd> 
<dt><b>-n</b></dt> 
<dd>With this option Bochs doesn't load a configuration file. In that case the setup for the emulation must be done with bochsrc options on the command line or in the start menu.</dd> 
<dt><b>-benchmark N</b></dt> 
<dd>Run Bochs in benchmark mode for N millions of emulated ticks</dd> 
<dt><b>-dumpstats N</b></dt> 
<dd>Dump Bochs stats every N millions of emulated ticks</dd> 
<dt><b>-r path</b></dt> 
<dd>Restore the Bochs state from path</dd> 
<dt><b>-log filename</b></dt> 
<dd>Specify Bochs log file name</dd> 
<dt><b>-unlock</b></dt> 
<dd>Unlock Bochs images leftover from previous session</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a summary of the command line options for Bochs and exit</dd> 
<dt><b>-h, --help features</b></dt> 
<dd>Display available features / devices and exit</dd> 
<dt><b>-h, --help cpu</b></dt> 
<dd>Display supported CPU models and exit</dd>
</dl>
<p>You can override the settings from the configuration file with command line arguments, using the same syntax as the bochsrc file. If you have any spaces in your command line arguments, they should be enclosed in single quotes. For information on Bochs command line and configuration file arguments, see the man page <b><a href="/docs/linux/man/5-bochsrc/">bochsrc</a>(5).</b></p>
<p>Example: <br/> bochs -q 'boot:a' 'floppya: 1_44=a.img, status=inserted'</p>
 <h2>LICENSE</h2>
<p>This program is distributed under the terms of the GNU Lesser General Public License as published by the Free Software Foundation. See the LGPL file located in /usr/share/common-licenses/ for details on the license and the lack of warranty.</p> <h2>AVAILABILITY</h2>
<p>The latest version of this program can be found at: http://bochs.sourceforge.net/getcurrent.html</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-bochsrc/">bochsrc</a>(5), bochs-dlx(1), <a href="/docs/linux/man/1-bximage/">bximage</a>(1)</p>

<pre>The Bochs IA-32 Emulator site on the World Wide Web:
	http://bochs.sourceforge.net
Online Bochs Documentation
	http://bochs.sourceforge.net/doc/docbook</pre> <h2>AUTHORS</h2>
<p>The Bochs emulator was created by Kevin Lawton (kevin@mandrakesoft.com), and is currently maintained by the members of the Bochs x86 Emulator Project. You can see a current roster of members at:</p>
<p>	http://bochs.sourceforge.net/getinvolved.html</p> <h2>BUGS</h2>
<p>Please report all bugs to the bug tracker on our web site. Just go to http://bochs.sourceforge.net, and click &quot;Bug Reports&quot; on the sidebar under &quot;Feedback&quot;.</p>
<p>Provide a detailed description of the bug, the version of the program you are running, the operating system you are running the program on and the operating system you are running in the emulator.</p>
