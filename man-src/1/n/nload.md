---

title: "nload(1)"
name: "nload"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nload/"
description: "nload – displays the current network usage"
---

<p>nload – displays the current network usage</p>
 <h2>SYNOPSIS</h2>
<p>nload [-a period] [-i max_scaling] [-m] [-o max_scaling] [-t interval] [-u h|H|b|B|k|K|m|M|g|G] [-U h|H|b|B|k|K|m|M|g|G] [devices]</p><p>nload --help|-h</p><h2>DESCRIPTION</h2>
<p><b>nload</b> is a console application which monitors network traffic and bandwidth usage in real time. It visualizes the in- and outgoing traffic using two graphs and provides additional info like the total amount of transferred data and min/max network usage.</p>
 <h2>USAGE</h2>
<p>When running <b>nload,</b> you can switch between the devices (which you gave <b>nload</b> either on the command line or which were auto-detected) by pressing the left and right arrow keys. If the <b>-m</b> command line parameter is given, the arrow keys switch as many devices back and forth as there are shown on the screen. If you want to quit, do so by pressing 'q' or 'Ctrl+C'.</p>
<p>For further key shortcuts, have a look at the sections <b>MAIN WINDOW</b> and <b>OPTION WINDOW</b> below.</p>
 <h2>OPTIONS</h2>
<p>A summary of the options supported by <b>nload</b> is included below.</p>

<dl> 
<dt><b>-a period</b></dt> 
<dd>Sets the length in seconds of the time window for average calculation. The default is 300.</dd> 
<dt><b>-i max_scaling</b></dt> 
<dd>Specifies the 100% mark in kBit/s of the graph indicating the incoming bandwidth usage. Use 0 for automatic scaling. Ignored if the switch -m is given. The default value for max_scaling is 0 (automatic).</dd> 
<dt><b>-m</b></dt> 
<dd>Show multiple devices at a time; do not show the traffic graphs.</dd> 
<dt><b>-o max_scaling</b></dt> 
<dd>Same as -i but for the graph indicating the outgoing bandwidth usage.</dd> 
<dt><b>-t interval</b></dt> 
<dd>Determines the refresh interval of the display in milliseconds. The default value of interval is 500. <p>PLEASE NOTE: Specifying refresh intervals shorter than about 100 milliseconds makes traffic calculation very unprecise. Also the display may flicker using such short refresh intervals. <b>nload</b> tries to balance this out by doing extra time measurements, but this may not always succeed.</p> </dd> 
<dt><b>-u h|H|b|B|k|K|m|M|g|G</b></dt> 
<dd>Sets the type of unit used for the display of traffic numbers. h means human readable (auto), b Bit/s, k kBit/s, m MBit/s and g GBit/s. The upper case letters mean the corresponding units in Bytes (instead of Bits). The default is k.</dd> 
<dt><b>-U h|H|b|B|k|K|m|M|g|G</b></dt> 
<dd>Same as -u, but for an amount of data, e.g. Bit, kByte, GBit etc. (without &quot;/s&quot;). The default is M.</dd> 
<dt><b>-f filename</b></dt> 
<dd>Appends traffic data to the named file. See the section <b>TRAFFIC LOGGING FORMAT</b> below for an explanation of the logged information.</dd> 
<dt><b>devices</b></dt> 
<dd>Network devices to use. The default is &quot;all&quot;, which means to display all auto-detected devices.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show a short summary of these command line options.  </dd>
</dl> <h2>MAIN WINDOW</h2>
<p>After starting, <b>nload</b> begins to monitor the network devices given on the command line, or, if none where specified, the default device. In this mode, the following key shortcuts are available.</p>

<dl> 
<dt><b>'ArrowRight', 'ArrowDown', 'PageDown', 'Enter', 'Tab'</b></dt> 
<dd>Switch the display to the next network device, or, when started with the <b>-m</b> flag, to the next page of devices.  </dd> 
<dt><b>'ArrowLeft', 'ArrowUp', 'PageUp'</b></dt> 
<dd>Switch the display to the previous network device, or, when started with the <b>-m</b> flag, to the previous page of devices.  </dd> 
<dt><b>'F2'</b></dt> 
<dd>Show the option window (see section <b>OPTION WINDOW</b> below).  </dd> 
<dt><b>'F5'</b></dt> 
<dd>Save current settings to the user's config file.  </dd> 
<dt><b>'F6'</b></dt> 
<dd>Reload settings from the config files.  </dd> 
<dt><b>'q', 'Ctrl+C'</b></dt> 
<dd>Quit <b>nload</b>.  </dd>
</dl> <h2>OPTION WINDOW</h2>
<p>The parameters given to <b>nload</b> on the command line can be adjusted during run time by pressing the 'F2' key. A small window appears on the top of the screen, listing the available settings.</p>

<dl> 
<dt><b>'F2'</b></dt> 
<dd>Show/hide the option window.  </dd> 
<dt><b>'ArrowLeft', 'ArrowRight', 'Home', 'End'</b></dt> 
<dd>Navigate within the edit fields.  </dd> 
<dt><b>'ArrowUp', 'ArrowDown', 'Enter'</b></dt> 
<dd>Navigate between the settings.  </dd> 
<dt><b>'PageUp', 'PageDown', 'Tab'</b></dt> 
<dd>Toggle between the different values possible for the current field.  </dd> 
<dt><b>'+' / '-'</b></dt> 
<dd>Switch to the next / previous page of settings.  </dd>
</dl> <h2>TRAFFIC LOGGING FORMAT</h2>
<p>Traffic is logged as a simple text table, with each line describing the traffic status of a single network device at a specific time. The first line of output serves as a table header naming each column of data. Columns are separated by a single space character. The meaning of each column is described below.</p>

<dl> 
<dt><b>Date</b></dt> 
<dd>The date of the log entry in YYYY-MM-DD format, where YYYY is the four-digit year, MM the two-digit month (01-12) and DD the two-digit day (01-31).  </dd> 
<dt><b>Time</b></dt> 
<dd>The time of the log entry in HH:MM:SS format, where HH, MM and SS are the two-digit hours (00-23), minutes (00-59) and seconds (00-60).  </dd> 
<dt><b>DeviceName</b></dt> 
<dd>The name of the network device for which this log entry applies.  </dd> 
<dt><b>DataInTotal</b></dt> 
<dd>The number of bytes received since boot.  </dd> 
<dt><b>DataOutTotal</b></dt> 
<dd>The number of bytes transmitted since boot.  </dd> 
<dt><b>DataInPerSecond</b></dt> 
<dd>The number of bytes currently being received per second.  </dd> 
<dt><b>DataOutPerSecond</b></dt> 
<dd>The number of bytes currently being transmitted per second.  </dd> 
<dt><b>DataInAverage</b></dt> 
<dd>The number of bytes being received in average, calculated by using the time interval specified with the <b>-a</b> parameter or configured in the configuration file.  </dd> 
<dt><b>DataOutAverge</b></dt> 
<dd>The number of bytes being transmitted in average, calculated by using the time interval specified with the <b>-a</b> parameter or configured in the configuration file.  </dd> 
<dt><b>DataInMin</b></dt> 
<dd>The absolute minimum number of bytes received per second, calculated since starting <b>nload</b>.  </dd> 
<dt><b>DataOutMin</b></dt> 
<dd>The absolute minimum number of bytes transmitted per second, calculated since starting <b>nload</b>.  </dd> 
<dt><b>DataInMax</b></dt> 
<dd>The absolute maximum number of bytes received per second, calculated since starting <b>nload</b>.  </dd> 
<dt><b>DataOutMax</b></dt> 
<dd>The absolute maximum number of bytes transmitted per second, calculated since starting <b>nload</b>.  </dd> 
<dt><b>TimeSeconds</b></dt> 
<dd>The date and time of the log entry as seconds since the Unix Epoch, 1970-01-01 00:00:00 +0000 (UTC).  </dd> 
<dt><b>TimeMicroSeconds</b></dt> 
<dd>The microseconds part of the date and time in <b>TimeSeconds</b>.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$(HOME)/.nload</i></dt> 
<dd>User-specific configuration file (overrides system-wide settings). Press <b>'F5'</b> from within nload to save the current settings to this file.  </dd> 
<dt><i>/etc/nload.conf</i></dt> 
<dd>System-wide configuration file. It uses the same syntax as the user-specific configuration file.  </dd> 
<dt><i>/sys/class/net/*/* /proc/net/dev</i></dt> 
<dd>are read by <b>nload</b> when running on Linux to get the network traffic data.  </dd>
</dl> <h2>VERSION</h2>
<p>This manual page describes version 0.7.4 of <b>nload</b>.</p>
<p>For updates, look at the nload homepage: <br/> <b>http://www.roland-riegel.de/nload/</b></p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2001 - 2018 Roland Riegel &lt;feedback@roland-riegel.de&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
