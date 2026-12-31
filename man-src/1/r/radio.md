---

title: "radio(1)"
name: "radio"
section: "1"
letter: "r"
url: "/docs/linux/man/1-radio/"
description: "radio – console radio application"
---

<p>radio – console radio application</p> <h2>SYNOPSIS</h2>
<pre><code>radio [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>radio</b> is a interactive, ncurses-bases console radio application.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>print a short help text.</dd> 
<dt><b>-d</b></dt> 
<dd>enable debug output.</dd> 
<dt><b>-q</b></dt> 
<dd>quit after processing the cmd line options, don't enter interactive ncurses mode. Only useful together with other options for obvious reasons ...</dd> 
<dt><b>-m</b></dt> 
<dd>mute radio.</dd> 
<dt><b>-f freq</b></dt> 
<dd>tune the specified radio frequency (and unmute the radio).</dd> 
<dt><b>-c dev</b></dt> 
<dd>specify radio device (default is /dev/radio0).</dd> 
<dt><b>-s</b></dt> 
<dd>Do a scan for radio stations.</dd> 
<dt><b>-S</b></dt> 
<dd>Same as above + write a radio.fmmap with the signal for every frequency. You can get a graph for it with gnuplot (plot &quot;radio.fmmap&quot; w lin).</dd> 
<dt><b>-i</b></dt> 
<dd>Scan, write a initial ~/.radio file to stdout and quit. So you can create a config file where you only have to fill in the correct station names later this way: &quot;radio -i &gt; ~/.radio&quot;. See below for the config file syntax.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>radio</b> picks up station names and present stations from a config file. It can parse kradio (KDE radio app) config files, therefore it first tries the usual KDE config file location: <b>~/.kde/share/config/kradiorc</b>. Failing that, <b>radio</b> tries <b>~/.radio</b> (which makes things a bit easier for people who don't use kradio).</p>
<p>The format looks like this:</p>

<pre># KDE Config File
[Buttons]
1=95800000
2=91400000
[Stations]
100600000=Hundert,6
95800000=Radio eins
102600000=Fritz
94300000=r.s.2
91400000=Berliner Rundfunk</pre>
<p>The [Buttons] section can have up to eight entries. That are the present stations, they get mapped to F1-F8. The [Stations] section maps frequencies to station names. The frequencies in both sections are specified in Hz.</p> <h2>KEYS</h2>
<pre>X	     exit
ESC,Q,E      mute and exit.
up/down      inc/dec frequency
pgup/pgdown  next/previous station.  This one uses the
             stations from the config file by default.
             When started with the -s option these keys
             will cycle througth the stations found during
             the scan.
F1-F8, 1-8   preset buttons.
Ctrl+L       redraw screen.</pre> <h2>AUTHOR</h2>
<p>Gerd Knorr &lt;kraxel@bytesex.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1997-2001 Gerd Knorr</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
