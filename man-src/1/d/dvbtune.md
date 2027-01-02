---
title: "dvbtune(1)"
name: "dvbtune"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvbtune/"
description: "dvbtune – command-line tuning application for DVB cards"
---

<p>dvbtune – command-line tuning application for DVB cards</p> <h2>SYNOPSIS</h2>
<pre><code>dvbtune -f frequency -p h|v -s symbol_rate -v vpid -a apid -t tpid</code></pre><h2>DESCRIPTION</h2>
<p><b>dvbtune</b> is a simple tuning application for DVB cards supported by the Linux DVB driver (www.linuxtv.org).</p>

<p>This is still very experimental - especially the XML output. The latest version can be found at www.linuxstb.org. You can contact the author at dave@dchapman.com.</p>
 <h2>OPTIONS</h2>
<p>The following options are understood by <b>dvbtune</b>:</p>

<dl> 
<dt>-c [0-3]</dt> 
<dd>Use DVB device [0-3]</dd> 
<dt>-f freq</dt> 
<dd>Absolute Frequency (DVB-S in Hz or DVB-T in Hz), or L-band Frequency (DVB-S in Hz or DVB-T in Hz).  </dd> 
<dt>-p [H|V]</dt> 
<dd>Polarity (DVB-S only)</dd> 
<dt>-tone [0|1]</dt> 
<dd>0 = 22 kHz off, 1 = 22 kHz on</dd> 
<dt>-I [0|1|2]</dt> 
<dd>0 = Spectrum Inversion off 1 = Spectrum Inversion on, 2 = auto (Default)  </dd> 
<dt>-S N</dt> 
<dd>Symbol rate (DVB-S only),e.g. 27500  </dd> 
<dt>-D [0-4]</dt> 
<dd>DiSEqc (&quot;Digital Satellite Equipment Control&quot;) command (0=none)  </dd> 
<dt>-V vpid</dt> 
<dd>Set video PID (Full cards only)  </dd> 
<dt>-A apid</dt> 
<dd>Set audio PID (full cards only)  </dd> 
<dt>-T ttpid</dt> 
<dd>Set teletext PID (full cards only)  </dd> 
<dt>-pnr N</dt> 
<dd>Tune to Program Number (aka service) N  </dd> 
<dt>-i</dt> 
<dd>Dump SI information as XML  </dd> 
<dt>-x</dt> 
<dd>Attempt to auto-find other transponders (experimental)  </dd> 
<dt>-m</dt> 
<dd>Monitor the reception quality  </dd> 
<dt>-n dpid</dt> 
<dd>Add network interface and receive MPE on PID dpid  </dd> 
<dt>--help</dt> 
<dd>Print help message  </dd> 
<dt>--version</dt> 
<dd>Print version string  </dd>
</dl> <h2>EXAMPLES</h2>
<p>For simple tuning, you can just use</p>
<p>dvbtune -f 12188000 -p h -s 27500 -v 163 -a 104 -t 32</p>
<p>to tune to a satellite transponder and set the video, audio and teletext PIDs.</p>
<p>dvbtune can also support DVB-T reception (currently for the UK only). In this case, you just need to specify the frequency:</p>
<p>dvbtune -f 48183300</p>
<p>To get the DVB SI information for a multiplex, you can use the <b>-i</b> option. The output of dvbtune needs some addition lines before it is a valid XML file.</p>

<p>To get the DVB SI information for a multiplex, you can use the &quot;-i&quot; option. The output of dvbtune needs some addition lines before it is a valid XML file. e.g. use a script containing</p>
<p>echo '&lt;?xml version=&quot;1.0&quot;?&gt;' &gt; test.xml ; echo '&lt;satellite&gt;' &gt;&gt; test.xml ; dvbtune -f freq -s srate -p pol -i &gt;&gt; test.xml ; echo '&lt;/satellite&gt;' &gt;&gt; test.xml</p>
<p>to dump the SI for a satellite transponder.</p>
<p>This was done to allow you to write scripts to scan multiple transponders and write the output to the same XML file. See the &quot;scripts&quot; subdirectory for examples.</p>

 <h2>NOTES</h2>
<p><b>dvbtune</b> depends on the appropriate device nodes in /dev being present. These are either provided automatically by devfsd or udev, or must be made using <b>/sbin/MAKEDEV dvb</b>. The Debian package automatically runs MAKEDEV if necessary on install.</p>
 <h2>SEE ALSO</h2>
<p>xml2vdr (1), szap (1).</p> <h2>AUTHOR</h2>
<p><b>dvbtune</b> was written by Dave Chapman dave@dchapman.org.</p>

<p>Hilmar Linder added the Switch -n that adds a network interface and switch -m that monitors the reception quality. Changed the tuning code. Added command line parameters for spectral inversion. Changed code to allow L-Band frequencies with -f switch.</p>

<p>John Williams Added -D diseqc support, and made the 22kHz tone automatic again.</p>

<p>This manual page was written by Alastair McKinstry mckinstry@computer.org for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p>
