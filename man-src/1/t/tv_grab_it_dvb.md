---
title: "tv_grab_it_dvb(1)"
name: "tv_grab_it_dvb"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tv_grab_it_dvb/"
description: "tv_grab_it_dvb – Grab TV listings for Italy from the DVB-S stream"
---

<p>tv_grab_it_dvb – Grab TV listings for Italy from the DVB-S stream</p> <h2>SYNOPSIS</h2>
<p>tv_grab_it_dvb --help</p><p>tv_grab_it_dvb [--adapter N] [--config-file FILE] --configure</p><p>tv_grab_it_dvb [--config-file FILE] [--output FILE] [--days N] [--offset N] [--quiet] [--verbose] [--adapter N] [--no-cache-summaries]</p><h2>DESCRIPTION</h2>
<pre> Output TV listings for several channels as provided by the DVB-S stream from Skyitalia.
 This grabber is based on the work of Lukkinosat for everything concerning the decoding of data.
 The tuning part is mostly a port to perl of the relevant parts in szap.
 This is an early release and should be considered beta quality.
</pre>
<p>First run <b>tv_grab_it_dvb --configure</b> to choose which channels you want to download. Then running <b>tv_grab_it</b> with no arguments will output listings in XML format to standard output.</p>
<p><b>--configure</b> Prompt for which channels, and writes the configuration file.</p>
<p><b>--adapter</b> Use this adapter for tuning and grabbing. Default is 0.</p>
<p><b>--config-file FILE</b> Set the name of the configuration file, the default is <b>~/.xmltv/tv_grab_it_dvb.conf</b>. This is the file written by <b>--configure</b> and read when grabbing.</p>
<p><b>--gui OPTION</b> Use this option to enable a graphical interface to be used. OPTION may be 'Tk', or left blank for the best available choice. Additional allowed values of OPTION are 'Term' for normal terminal output (default) and 'TermNoProgressBar' to disable the use of XMLTV::ProgressBar.</p>
<p><b>--output FILE</b> write to FILE rather than standard output.</p>
<p><b>--days N</b> Grab N days. Since we cannot decide how much data we get we simply throw away everything above this number of days.</p>
<p><b>--offset N</b> Start N days in the future. The default is to start from today.</p>
<p><b>--quiet</b> Suppress the progress messages normally written to standard error.</p>
<p><b>--no-cache-summaries</b> Disables caching of summaries in the file summaries.cache It is advised to leave this option on as the summaries part of the data stream can be very different between grabs, and you might get blank descriptions.</p>
<p><b>--verbose</b> Prints out verbose information useful for debugging. Repeat (up to 4x) for more verbosiness</p>
<p><b>--min-noname</b> This is a hack. As I have a situation where there are a few channels whose name I cannot find (usually 3 or 4) you can sat the number of channel that can be left nameless. Try using this if the grabber keep on running forever.</p>
<p><b>--version</b> Show the version of the grabber.</p>
<p><b>--help</b> Print a help message and exit.</p> <h2>CAVEATS</h2>
<p>This grabber relies on the linux dvb api, and therefore does not run under other operating systems.</p>
<p>For Debian users: this means the package does not depend on the Linux::DVB perl package, as this would make it uninstallable on the Debian kFreeBSD and HURD ports. Please install the liblinux-dvb-perl package to use this grabber.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>tv_grab_it_dvb --adapter 2 --configure</dt> 
<dd>configures tv_grab_it_dvb using adapter number 2</dd> 
<dt>tv_grab_it_dvb --adapter 2 --quiet</dt> 
<dd>grabs the full data without displaying anything (useful in cron scripts)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xmltv</b>(5).</p> <h2>AUTHOR</h2>
<p>Davide Chiarini, davide.chiarini@gmail.com</p>
<p>you can find some more help at http://www.htpcpoint.it/forum/</p>
