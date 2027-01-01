---

title: "mtkbabel(1)"
name: "mtkbabel"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtkbabel/"
description: "mtkbabel – Tool for managing GPS data loggers based on the MTK chip"
---

<p>mtkbabel – Tool for managing GPS data loggers based on the MTK chip</p> <h2>SYNOPSIS</h2>
<pre><code>mtkbabel [-abcdEfhiIlmopRrstvwx]</code></pre><h2>DESCRIPTION</h2>
<p><b>mtkbabel</b> is a command line program to operate GPS data loggers based on the MediaTek MTK chip. It was tested on the i-Blue 747, Qstarz BT-Q1000 and on the Holux M-241, it should work also with other GPS devices based on the same chip.</p>
<p>The main features are: <br/> - Command line interface <br/> - Save data log in GPX and raw binary format <br/> - If required retrieve all the data, also the old one being overlapped <br/> - Change logging criteria: time, distance, speed <br/> - Change log format <br/> - START/STOP logging <br/> - Set OVERLAP or STOP method on memory full <br/> - Erase the internal memory</p> <h2>USAGE</h2>
<p>In order to use mtkbabel, please follow these instructions:</p>
<p>1. Attach the GPS data logger device to your computer <b>via USB</b>.</p>
<p>2. Now you have to switch the GPS device (at least the i-Blue 747) into <b>LOG or NAV mode</b>, otherwise the device will not be powered on, and no connection will be possible. Beware that in NAV mode the device goes into sleep mode if not connected to any Bluetooth device.</p>
<p>3. In order to use mtkbabel you have to either be root (not recommended) and/or you must have read/write permissions for the USB device file, usually <b>/dev/ttyUSB0</b>. This device usually has permissions <b>'crw-rw---- 1 root dialout'</b>, so you can either add your user to the <b>dialout</b> group (in this example) by doing</p>
<p><b> $ adduser USERNAME dialout</b></p>
<p>or (not recommended) make the device world-readable/-writable by doing:</p>
<p><b> $ chmod 666 /dev/ttyUSB0</b></p>
<p>Another option is to write a udev rules file to change the owner and permissions of /dev/ttyUSB0 according to your requirements.</p>
<p>4. You can now run mtkbabel. For example, if you want to download the track log and the list of waypoints you captured on the device, run:</p>
<p><b> $ mtkbabel -s 115200 -l off -f foo -w -t</b></p>
<p>The default speed of <b>115200</b> baud should work in most cases and you can omit it, for the Holux M-241 you must use <b>38400</b> instead. This will turn off the autolog function, which is always turned on when you switch on the device. The track log will be in the file <b>foo_trk.gpx</b>, the waypoints in the file <b>foo_wpt.gpx</b> (both in GPX format). The file <b>foo.bin</b> will contain the binary log file. Downloading the data from the GPS device can take several minutes, depending on how much data has to be transferred.</p>
<p>In order to delete all data from the GPS device, run:</p>
<p><b> $ mtkbabel -s 115200 -E</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Read all the log memory (overlapped data).</dd> 
<dt><b>-b</b> filename.bin</dt> 
<dd>Do not read data from a GPS device, but rather read a previously saved .bin file. Ignore -f option.</dd> 
<dt><b>-c</b></dt> 
<dd>Create a GPX file with both tracks and waypoints.</dd> 
<dt><b>-d</b> debug_level</dt> 
<dd>Debug level: 0..7.</dd> 
<dt><b>-E</b></dt> 
<dd>Erase data log memory.</dd> 
<dt><b>-f</b></dt> 
<dd>Base name for saved files (.bin and .gpx). If you, for example, use <b>-f gpslog</b>, mtkbabel will create files which are called <b>gpslog.gpx</b>, <b>gpslog_trk.gpx</b>, <b>gpslog_wpt.gpx</b> and <b>gpslog.bin</b>.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help text and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore some error conditions and try to extract as much data as possible from GPS.</dd> 
<dt><b>-I</b></dt> 
<dd>Same as -i, but also write bad records into the GPX file.</dd> 
<dt><b>-l</b> {on|off}</dt> 
<dd>Turn logging ON/OFF.</dd> 
<dt><b>-m</b> {stop|overlap}</dt> 
<dd>Set STOP/OVERLAP recording method on memory full.</dd> 
<dt><b>-o</b> log_format</dt> 
<dd>Enable or disable log fields (FIELD1,-FIELD2,...), available fields: UTC, VALID, LATITUDE, LONGITUDE, HEIGHT, SPEED, HEADING, DSTA, DAGE, PDOP, HDOP, VDOP, NSAT, SID, ELEVATION, AZIMUTH, SNR, RCR, MILLISECOND, DISTANCE.</dd> 
<dt><b>-p</b> port</dt> 
<dd>Communication port, default: <b>/dev/ttyUSB0</b>.</dd> 
<dt><b>-R</b></dt> 
<dd>Recover from disabled log: erase data and reset recording criteria.</dd> 
<dt><b>-r</b> time:distance:speed</dt> 
<dd>Set logging criteria (zero to disable): every 0.10-9999999.90 seconds, every 0.10-9999999.90 meters, over 0.10-9999999.90 km/h. Not all the devices support such wide ranges, more reasonable values are 1-999 seconds, 10-9999 meters and 10-999 km/h.</dd> 
<dt><b>-s</b> speed</dt> 
<dd>Serial port speed, default <b>115200</b> baud.</dd> 
<dt><b>-t</b></dt> 
<dd>Create a GPX file with tracks.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Create a GPX file with waypoints.</dd> 
<dt><b>-W weeks</b></dt> 
<dd>Add the specified weeks count to timestamps, to fix the Weeks Rollover Bug. Try -W 1024 or multiples, or use -W -1 to guess the rollover count from current time.</dd> 
<dt><b>-x</b></dt> 
<dd>Force reading Holux format. This is required to read-back the binary data produced by some Holux devices, which do not embed into the data itself the Holux identifier string.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to Niccolo Rigacci &lt;niccolo@rigacci.org&gt;.</p> <h2>LICENCE</h2>
<p><b>mtkbabel</b> is covered by the GNU General Public License (GPL), version 2 or later.</p> <h2>AUTHORS</h2>
<p>Niccolo Rigacci &lt;niccolo@rigacci.org&gt;</p>
<p>This manual page was written by Uwe Hermann &lt;uwe@hermann-uwe.de&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
