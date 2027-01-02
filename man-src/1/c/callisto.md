---
title: "callisto(1)"
name: "callisto"
section: "1"
letter: "c"
url: "/docs/linux/man/1-callisto/"
description: "callisto – Unix version of the e-Callisto software"
---

<p>callisto – Unix version of the <i>e-Callisto</i> software</p> <h2>SYNOPSIS</h2>
<pre><code>callisto [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The Unix version of the e-Callisto software is a daemon program that can record uncalibrated data and spectral overviews from the Callisto hardware. If calibration of the data is desired, it must be done afterwards by other means. The recorded data is saved as FITS files into the configured directory. Version 1.1.0 of the software supports Callisto firmware versions 1.5, 1.7 and 1.8. Previous versions supported only firmware version 1.5.</p>
<p>The program operation can be controlled by a schedule file, and also directly via a command server listening on a TCP port.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --config </b><i>FILE</i></dt> 
<dd>Use the specified configuration file instead of <b>/etc/callisto/callisto.cfg</b>. The location of the configuration file also specifies the configuration directory, which is where other configuration files (frequency file and schedule) are assumed to be in if they are not specified with an absolute file name.</dd> 
<dt><b>-o, --datadir </b><i>DIR</i></dt> 
<dd>Specify the directory where the recorded data is stored as FITS files. This overrides the value set in the configuration file.</dd> 
<dt><b>-O, --ovsdir </b><i>DIR</i></dt> 
<dd>Specify the directory where spectral overview result files are written. This overrides the value set in the configuration file.</dd> 
<dt><b>-s, --schedule </b><i>FILE</i></dt> 
<dd>Use the given schedule file instead of <b>scheduler.cfg</b> in the configuration directory.</dd> 
<dt><b>-u, --user </b><i>USER</i></dt> 
<dd>Run as the given user.</dd> 
<dt><b>-L, --load-channels</b></dt> 
<dd>Upload the channel frequency data into the EEPROM. This is not normally done to conserve EEPROM write cycles, and also to speed up program start. The data only needs to be uploaded if the channel frequencies have changed.</dd> 
<dt><b>-C, --check-only</b></dt> 
<dd>Try to reset and identify Callisto hardware, and exit with status 0 if Callisto is detected, and with status 1 otherwise. The check is done after channel upload, so -L and -C can be used together for channel upload.</dd> 
<dt><b>-P, --pidfile </b><i>FILE</i></dt> 
<dd>Write program PID in the specified file.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>Do not fork into background and turn on verbose debug messages. Logging is output to stderr.</dd> 
<dt><b>-D, --serial-debug</b></dt> 
<dd>Print serial port traffic into stderr. Give this option twice to enable colors: red color for data going to Callisto and blue for data coming from Callisto. This option implies --debug.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print program version.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print program help text showing available options.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The Unix callisto uses the same configuration file format as the Windows software: entries are in the format <b>[variable]=value</b> and comments start with <b>//</b> or <b>/*</b>. The variables are compatible with the Windows software, except of course those that refer to file paths.</p>
<p>The following variables must be defined:</p>
<dl> 
<dt><b>rxcomport</b></dt> 
<dd>Full path of the serial port device where the Callisto hardware is connected to this computer, e.g. /dev/ttyS0.</dd> 
<dt><b>instrument</b></dt> 
<dd>Short instrument code, appears as the first component of the FITS file names.</dd> 
<dt><b>origin</b></dt> 
<dd>Location of the instrument (e.g. the institute/observatory).</dd> 
<dt><b>frqfile</b></dt> 
<dd>The channel frequency file to use. the file name is either an absolute path, or relative to the configuration directory.</dd> 
<dt><b>datapath</b></dt> 
<dd>The directory where FITS files of the recorded data are stored.</dd> 
<dt><b>longitude</b></dt> 
<dd>Longitude of the instrument location in degrees, in the form of <b>E,12.3</b> or <b>W,45.6</b>.</dd> 
<dt><b>latitude</b></dt> 
<dd>Longitude of the instrument location in degrees, in the form of <b>N,12.3</b> or <b>S,45.6</b>.</dd> 
<dt><b>height</b></dt> 
<dd>Height above sea level of the instrument location, in meters.</dd> 
<dt><b>filetime</b></dt> 
<dd>The time in seconds to record into one FITS file.</dd> 
<dt><b>focuscode</b></dt> 
<dd>The focuscode to use.</dd>
</dl>
<p>The following variables may be defined:</p>
<dl> 
<dt><b>ovspath</b></dt> 
<dd>The directory where spectral overview files are stored. Default is the value of <b>datapath</b>.</dd> 
<dt><b>chargepump</b></dt> 
<dd>Whether PLL charge pump should be on or off. Default is 1 (on).</dd> 
<dt><b>agclevel</b></dt> 
<dd>PWM level for tuner AGC. Default is 120.</dd> 
<dt><b>clocksource</b></dt> 
<dd>Which source to use as the sampling clock. 1 for internal clock, 2 for external 1 MHz clock. Default is 1 (internal clock).</dd> 
<dt><b>mmode</b></dt> 
<dd>Select the measurement mode. As only mode 3 is supported, setting this to any other value will cause an error on callisto startup. Defaults to 3.</dd> 
<dt><b>autostart</b></dt> 
<dd>If set to 1, recording is automatically started on program startup. If set to 0, recording is not automatically started. If not defined or set to a negative value, the autostart value is deduced from the schedule, or set to 1 if there is no schedule. Default is -1 (deduce from schedule).</dd>
</dl>
<p>The following variables are specific to the Unix version:</p>
<dl> 
<dt><b>net_port</b></dt> 
<dd>Start the command server on this TCP port. If not defined, the command server is not started.</dd>
</dl>
<p>Variables not listed above are ignored.</p> <h2>FREQUENCY FILE</h2>
<p>The frequency file has the same syntax as the configuration file. The following variables must be defined:</p>
<dl> 
<dt><b>target</b></dt> 
<dd>This must have the value CALLISTO.</dd> 
<dt><b>number_of_measurements_per_sweep</b></dt> 
<dd>The number of channels to use, from 1 to 512.</dd> 
<dt><b>number_of_sweeps_per_second</b></dt> 
<dd>How many channel sweeps to perform per second. The sample rate derived from multiplying the number of channels by this value should not exceed 1000.</dd>
</dl>
<p>The following variable may be defined:</p>
<dl> 
<dt><b>external_lo</b></dt> 
<dd>Frequency of the frontend downconverter local oscillator in MHz. Defaults to 0.</dd>
</dl>
<p>Additionally there must be an entry in the form <i>[NNNN]=FFF.FFF,L</i> for each channel used, where NNNN is the channel number, from 1 onwards, FFF.FFF is the channel frequency in MHz, and L is the number of lightcurve samples (ignored by the Unix version).</p> <h2>OUTPUT AND LOGGING</h2>
<p>The FITS files have a file name in the format <i>CCC_YYYYMMDD_hhmmss_FF.fit</i>, where CCC is the instrument code specified by the configuration variable <b>instrument</b>, YYYYMMDD and hhmmss are the (UTC) starting date and time of the data in the file, and FF is the focuscode used.</p>
<p>Spectral overview file names have the format <i>OVS_CCC_YYYYMMDD_hhmmss.prn</i>.</p>
<p>Logging is done to the daemon facility of syslog, which typically ends up in /var/log/daemon.log.</p> <h2>COMMAND SERVER</h2>
<p>The command server listens at the TCP port specified by the configuration file variable <b>net_port</b>. When a connection is established, the server prints a banner line &quot;e-Callisto for Unix V.V.V&quot;, where V.V.V is the program version. After that it will accept commands. Responses to commands consist of a status line beginning either with OK or ERROR, followed by zero or more data lines, and terminated by an empty line. The following commands are available.</p>
<dl> 
<dt><b>start</b></dt> 
<dd>Start data recording. If a spectral overview is in progress, recording is started after it finishes. If recording is already in progress, a new FITS file is started at the end of the current channel sweep. This command never fails.</dd> 
<dt><b>stop</b></dt> 
<dd>Stop data recording. If a spectral overview is in progress, recording is not (re)started after it finishes. This command never fails.</dd> 
<dt><b>overview</b></dt> 
<dd>Start a spectral overview. If an overview is already in progress, this command is ignored. After the overview has finished, the recording state is restored to its previous value (unless start or stop commands were issued during the overview). This command never fails.</dd> 
<dt><b>get</b></dt> 
<dd>Get the data from the latest complete channel sweep. The first data line printed is in the format <i>t=NNNNNNNNNN.NNNNNN</i>, giving the start time of the sweep in Unix epoch time. The rest of the data lines have the format <i>chNNN=FFF.FFF:XXX</i>, where NNN is the channel number, from 001 to 512, FFF.FFF is the channel frequency in MHz, and XXX is the channel value (in A/D converter units). This command may fail if there is no data in the buffer.</dd> 
<dt><b>quit</b></dt> 
<dd>Close connection to the command server. This command never fails.</dd>
</dl> <h2>SCHEDULING</h2>
<p>Scheduled operation of the program is supported via a schedule file. The default schedule file is <b>scheduler.cfg</b> in the configuration directory. The schedule file contains entries in the format <i>hh:mm:ss,FF,A</i>, which specifies the UTC time hh:mm:ss of the schedule entry, the focuscode FF for which it is valid for, and the action A to take. Supported actions are start (3), stop (0) and overview (8).</p>
<p>The Unix version of callisto does not support changing the focuscode or the frequency file (which would be the optional fourth field of the schedule entry) on the fly.</p>
<p>If there is no schedule file, the program remains in manual control, possibly starting recording automatically on startup. The schedule file is checked for existence or changes every minute. If the schedule file appears or has changed, it is (re)loaded and the new schedule becomes active. If the program is in scheduled operation, and the schedule file disappears, is empty, or cannot be read, the program reverts to manual control and recording is started.</p>
<p>The helper script <b>callisto-sunschedule</b>(1) can be used to create schedule files that record data only between sunrise and sunset.</p> <h2>SIGNALS</h2>
<p>Sending the <b>HUP</b> signal to the callisto program has the same effect as issuing the start command via the command server.</p>
<p>When the program receives the <b>TERM</b> signal, it tries to exit cleanly by stopping the Callisto hardware and writing any pending data buffers to disk. If a second termination signal is sent before the clean exit has finished, the program exits immediately, possibly causing the latest data to be lost.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/callisto</b></dt> 
<dd>Default configuration directory.</dd> 
<dt><b>/etc/callisto/callisto.cfg</b></dt> 
<dd>Default configuration file.</dd> 
<dt><b>/etc/callisto/scheduler.cfg</b></dt> 
<dd>Default schedule file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Juha Aatrokoski &lt;jha@kurp.hut.fi&gt;</p> <h2>SEE ALSO</h2>
<p><b>callisto-sunschedule</b>(1)</p>
<p>http://www.e-callisto.org/</p>
<p>http://www.e-callisto.org/Software/Callisto-Software.html</p>
