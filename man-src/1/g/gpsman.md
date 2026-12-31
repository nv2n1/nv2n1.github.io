---

title: "gpsman(1)"
name: "gpsman"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpsman/"
description: "gpsman – a (graphical) manager of GPS data"
---

<p>gpsman – a (graphical) manager of GPS data</p> <h2>SYNOPSIS</h2>
<pre><code>gpsman [-dev [usb=]DEVICE]
gpsman [OPTIONS] COMMAND [COMMAND_ARGS]</code></pre><h2>DESCRIPTION</h2>
<p><b>gpsman</b> GPS Manager (GPSMan) is a graphical manager of GPS data that makes possible the preparation, inspection and edition of GPS data in a friendly environment. GPSMan supports communication and real-time logging with Garmin, Lowrance and Magellan receivers and accepts real-time logging information in NMEA 0183 from any GPS receiver.</p>
<p>To comunicate with the GPS port the user must have been granted read/write permissions for the corresponding device.</p>
<p>For use in graphical mode GPSMan is normally invoked in the first form above, where the <b>usb=</b> prefix to the device path enforces the use of the Garmin USB protocol. The use in this mode is not further described here, a full description being given in the User Manual available along with the GPSMan distribution.</p>
<p>GPSMan can also be used in command line mode (with no graphical interface except with the <b>read</b><b>start travel </b>commands), in which case it must be invoked in the second form above. The sections below address this mode.</p> <h2>EXIT STATUS</h2>
<p>In non-graphical mode GPSMan exits with either a 0 if <i>COMMAND</i> was successfully executed, or a 1 if not. Some commands will write information to the standard output channel. Error messages can possibly be written to the standard error channel, but most of the errors will not be explained. In case of doubt the graphical mode should be used to see if there are problems with files or the receiver.</p> <h2>OPTIONS</h2>
<p>Apart from the <b>-dev</b> option all other options are only for use in non-graphical mode.</p>
<dl> 
<dt><b>-dev</b> <i>DEVICE</i> gives the device path.</dt> 
 
<dt><b>-log</b> creates a log file of the low-level communication</dt> 
<dd>under the name <b>logfile</b> in the GPSMan user directory.</dd> 
<dt><b>-rec Garmin | Lowrance | Magellan</b></dt> 
<dd>changes the brand of the receiver (NOTE: at present will only work with <b>Garmin</b>); this option can be useful to override the options in the preferences file; cannot be used with the <b>readput</b> command, nor with the <b>-prefs</b> option, and cannot occur after the <b>-prot</b> option.</dd> 
<dt><b>-prefs</b> <i>PREFSFILE</i></dt> 
<dd>gives the path for an alternative preferences file (read after the user preferences file); cannot be used with the <b>-rec</b> option.</dd> 
<dt><b>-prot</b> <i>PROTOCOL</i></dt> 
<dd>selects the protocol to be used for connecting to the receiver; cannot occur before the <b>-rec</b> option; the <b>show protocols</b> command can be used to find out which protocols are available.</dd>
</dl>
<p>Options not related with <i>COMMAND</i> will be silently ignored.</p> <h2>NAME=VALUE ARGUMENTS</h2>
<p>Some commands accept parameters in the form <i>NAME=VALUE</i>. The term <i>PARAM</i> when used here referring to arguments of a command has always this meaning. Care should be taken if the value part is a string with spaces (or other characters with special meaning for the shell or system command interpreter) in which case quotes or some other form of quoting should be used.</p> <h2>GPSMAN COMMAND SUMMARY</h2>
<p>There is no room in a manual page to describe in detail the available commands. The following list gives a synopsis for all of them and the User Manual should be consulted for more information.</p>
<dl> 
<dt><b>is available</b> exits with 0.</dt> 
 
<dt><b>is connected</b></dt> 
<dd>exits with 0 if a connection check with the receiver succeeds.</dd> 
<dt><b>show </b><i>WHAT</i> writes help information to the standard output; <i>WHAT</i> is one of: <b>datums</b>, <b>formats</b> (data file formats), <b>help</b>, <b>projections</b>, <b>protocols</b>, <b>symbols</b> (waypoint symbols), <b>transfs</b> (coordinates transformations).</dt> 
 
<dt><b>haslib</b> <i>LIBRARY</i> checks availability of a library</dt> 
 
<dt><b>getwrite</b> <i>INTYPES</i> <i>FORMAT</i> [<i>OUTTYPES</i>] [<i>OUTPARAMS</i>] <i>PATH</i> transfers data from the receiver to a file.</dt> 
 
<dt><b>readput</b> <i>FORMAT</i> [<i>INPARAMS</i>] [<i>INTYPES</i>] <i>PATH</i> [<i>OUTTYPES</i>] transfers data from a file to the receiver.</dt> 
 
<dt><b>getrtimelog</b> <i>PATH</i> [<i>INTERVAL</i>] gets the real-time log from the receiver and saves it to a file.</dt> 
 
<dt><b>getfix</b> <i>PATH</i> [<i>TIMEOUT</i>] gets the current fix data from the receiver and saves it to a file.</dt> 
 
<dt><b>getalmanac</b> <i>PATH</i> gets the current almanac data from the receiver and saves it to a file.</dt> 
 
<dt><b>read</b> <i>IN-FORMAT</i> [<i>PARAMS</i>] [<i>TYPES</i>] <i>PATH</i> reads a data file and launches the graphical interface (in GPSMan scripts the behaviour is different; see the <b>exec</b> command in the User Manual).</dt> 
 
<dt><b>start travel</b> [<i>INTERVAL</i>] launches the graphical interface and starts real-time logging, animation and travelling.</dt> 
 
<dt><b>translate</b> <i>FORMAT</i> [<i>INPARAMS</i>] [<i>INTYPES</i>] <i>PATH</i> [<i>HOWPARAMS</i>] <i>FORMAT</i> [<i>OUTPARAMS</i>] [<i>OUTTYPES</i>] <i>PATH</i> translates from a file format to another.</dt> 
 
<dt><b>project</b> <i>LATD</i> <i>LONGD</i> <i>DATUM</i> <i>PROJECTION</i> <i>[PARAMS]</i> writes to the standard output the projection of a point.</dt> 
 
<dt><b>georef</b> <i>IMGPATH</i> <i>TRANSF</i> <i>LATD</i> <i>LONGD</i> <i>LATD</i> <i>LONGD</i> <i>[LATD LONGD]</i> <i>DATUM</i> <i>X</i> <i>Y</i> <i>X</i> <i>Y</i> <i>[X Y]</i> <i>PROJECTION</i> <i>[PARAMS]</i> writes to the standard output a map information file.</dt> 
 
<dt><b>geopicts</b> <i>FORMAT</i> [<i>INPARAMS</i>] <i>INTYPE</i> <i>PATH</i> [<i>PROCPARAMS</i>] [<i>FORMAT</i>] [<i>OUTPARAMS</i>] <i>PATH</i> <i>PICTPATHS</i> geo-references files either based on their time-stamps and a given track, or by using the sequence of waypoints in a group.</dt> 
 
<dt><b>source</b> <i>PATH</i> executes a Tcl/Tk script.</dt> 
 
<dt><b>exec</b> <i>PATH</i> executes a GPSMan script.</dt> 

</dl> <h2>AUTHORS</h2>
<p>This manual page was written by Miguel Filgueiras &lt;migfilg_AT_t-online.de&gt; using a previous version by Rogerio Reis &lt;rvr_AT_debian.org&gt;.</p>
<p>GPSMan: developed and maintained by Miguel Filgueiras, with contributions by Brian Baulch, Rogerio Reis, Andreas Lange, Alessandro Palmas, Niki Hammler, Martin Ostermann, Valere Robin, David Wolfskill, Rob Buitenhuis, Frank Kujawski, Tri Agus Prayitno, Matt Martin, Stefan Heinen, Heiko Thede, Sabine Broda, Alberto Morales, Martin Buck, David Kaplan, Jean H. Theoret, Paul Scorer, Nigel Orr, David Gardner, Nikolai Kosyakoff, Benoit Steiner, Sandor Laky, Alexander B. Preobrazhenskiy, Rudolf Martin.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;migfilg_AT_t-online.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1998-2013 by Miguel Filgueiras &lt;migfilg_AT_t-online.de&gt; and Rogerio Reis &lt;rvr_AT_debian.org&gt;</p>
<p>This is free software distributed under the GNU General Public License; a copy of this license is part of the distribution.</p>
<p>The two GPSMan logos used by <b>gpsman</b> ara under Copyright (C) 1998-2013 by Miguel Filgueiras and are distributed under a Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported License. To view a copy of this license, visit <br/> <b>http://creativecommons.org/licenses/by-nc-nd/3.0/</b>.</p>
<p>All other images used by <b>gpsman</b> ara under Copyright (C) 1998-2013 by Miguel Filgueiras and are distributed under a Creative Commons Attribution-ShareAlike 3.0 Unported License. To view a copy of this license, visit <b>http://creativecommons.org/licenses/by-sa/3.0/</b>.</p> <h2>SEE ALSO</h2>
<p>Miguel Filgueiras, <b>GPSMan User Manual</b>, Version 6.4.4.2, October 2013 <br/> This manual, in both PDF and HTML, is part of the distribution of GPSMan and can be retrieved from the GPSMan site at <b>http://sourceforge.net/projects/gpsman</b>. It is distributed under a Creative Commons Attribution-NonCommercial-NoDerivs 3.0 Unported License. To view a copy of this license, visit <b>http://creativecommons.org/licenses/by-nc-nd/3.0/</b>.</p>
