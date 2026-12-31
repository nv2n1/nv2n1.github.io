---

title: "vdr(1)"
name: "vdr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdr/"
description: "vdr – the Video Disk Recorder"
---

<p>vdr – the Video Disk Recorder</p> <h2>SYNOPSIS</h2>
<pre><code>vdr [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>vdr</b> implements a complete digital Set-Top Box and Video Recorder. It can work with signals received from satellites (DVB-S) as well as cable (DVB-C) and terrestrial (DVB-T) signals.</p>
<p>At least one DVB card is required to run <b>vdr</b>. With it you can watch live TV while recording one or more other broadcasts from the same transponder. It is also possible to start watching a recorded programme before the live broadcast has ended (<b>time shifting</b>). In order to record from different transponders simultaneously two or more DVB cards are necessary. By default <b>vdr</b> can support up to eight DVB cards. The primary DVB card (the one your TV set is connected to) can either be a &quot;full featured&quot; card, which means it contains an MPEG decoder and provides audio and video signal outputs, or you can use some third party plugin that implements software decoding of the MPEG data and displays it via the system's graphics adapter.</p>
<p><b>vdr</b> uses an On Screen Display (OSD) to display its menus. It can be controlled by the PC keyboard, the &quot;Linux Infrared Remote Control&quot; (LIRC), or any other means of remote control, implemented by a third party plugin.</p>
<p>Remote access is possible via the &quot;Simple Video Disk Recorder Protocol&quot; (SVDRP), which can be accessed on port 6419, for instance by <b>telnet</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>cmd</i><b>, --audio=</b><i>cmd</i></dt> 
<dd>Send Dolby Digital audio to stdin of command <i>cmd</i>.</dd> 
<dt><b>--cachedir=</b><i>dir</i></dt> 
<dd>Save cache files in <i>dir</i> (default is to save them in the video directory).</dd> 
<dt><b>--chartab=</b><i>character_table</i></dt> 
<dd>Set the character table to use for strings in the DVB data stream that don't begin with a character table indicator, but don't use the standard default character table (for instance ISO-8859-9).</dd> 
<dt><b>-c </b><i>dir</i><b>, --config=</b><i>dir</i></dt> 
<dd>Read config files from directory <i>dir</i> (default is to read them from the video directory).</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Run in daemon mode (implies --no-kbd).</dd> 
<dt><b>-D </b><i>num</i><b>, --device=</b><i>num</i></dt> 
<dd>Use only the given DVB device (<i>num</i> = 0, 1, 2...). There may be several <b>-D</b> options (by default all DVB devices will be used). If <b>-D-</b> is given, no DVB devices will be used at all, independent of any other -D options.</dd> 
<dt><b>--dirnames=</b><i>path</i><b>[,</b><i>name</i><b>[,</b><i>enc</i><b>]]</b></dt> 
<dd>Set the maximum directory path length to <i>path</i> (default is the maximum value allowed on the system). If <i>name</i> is also given, it defines the maximum directory name length (default is the maximum value allowed on the system). The optional <i>enc</i> can be 0 or 1, and controls whether special characters in directory names are encoded as hex values (default: 0). If <i>path</i> or <i>name</i> are left empty (as in &quot;,,1&quot; to only set <i>enc</i>), the defaults apply. The length of the video directory name and that of the actual recording directory is subtracted from <i>path</i>, to make sure the directory path will never become too long.</dd> 
<dt><b>--edit=</b><i>rec</i></dt> 
<dd>Edit the given recording. <i>rec</i> must be the full path name of an existing recording. The program will return immediately after editing the recording.</dd> 
<dt><b>-E </b><i>file</i><b>, --epgfile=</b><i>file</i></dt> 
<dd>Write the EPG data into the given <i>file</i> (default is <i>epg.data</i> in the cache directory). Use <b>-E-</b> to disable this. If <i>file</i> is a directory, the file <i>epg.data</i> will be created in that directory.</dd> 
<dt><b>--filesize=</b><i>size</i></dt> 
<dd>Limit video files to <i>size</i> bytes (default is 2000M). This option is only useful in conjunction with --edit, and must precede that option to have an effect. <i>size</i> is an integer number and may be followed by one of the letters K, M, G or T to abbreviate Kilo-, Mega-, Giga- or Terabyte, respectively. The given value is silently limited to the program's internal minimum and maximum values.</dd> 
<dt><b>--genindex=</b><i>rec</i></dt> 
<dd>Generate the index file for the given recording. <i>rec</i> must be the full path name of an existing recording. The recording must be in TS format. If the recording already has an index file, it will be deleted before creating the new one. The program will return immediately after generating the index. Note that using this option while another instance of VDR is currently replaying the given recording, or if the recording has not been finished yet, may lead to unexpected results.</dd> 
<dt><b>-g, --grab=</b><i>dir</i></dt> 
<dd>Write images from the SVDRP command GRAB into the given directory <i>dir</i>. <i>dir</i> must be the full path name of an existing directory, without any &quot;..&quot;, double '/' or symlinks. By default, or if <b>-g-</b> is given, grabbing images to disk is disabled.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-i </b><i>instance</i><b>, --instance=</b><i>instance</i></dt> 
<dd>Use <i>instance</i> as the id of this VDR instance (default is 0). In an environment where several instances of VDR use the same video directory, this parameter can be set to a positive integer value that's unique for each instance, so that they won't interfere with each other in case they record exactly the same broadcast. The number given here will be part of the directory name in which the recordings will be stored.</dd> 
<dt><b>-l </b><i>level</i><b>, --log=</b><i>level</i></dt> 
<dd>Set logging to <i>level</i>. <b>0</b> = no logging, <b>1</b> = errors only, <b>2</b> = errors and info, <b>3</b> = errors, info and debug. The default logging level is <b>3</b>. If logging should be done to LOG_LOCAL<i>n</i> instead of LOG_USER, add '.n' to LEVEL, as in 3.7 (n=0..7).</dd> 
<dt><b>-L </b><i>dir</i><b>, --lib=</b><i>dir</i></dt> 
<dd>Search for plugins in directory <i>dir</i> (default is ./PLUGINS/lib). There can be several <b>-L</b> options with different <i>dir</i> values. Each of them will apply to the <b>-P</b> options following it.</dd> 
<dt><b>--lirc[=</b><i>path</i><b>]</b></dt> 
<dd>Use a LIRC remote control device. If <i>path</i> is omitted, vdr uses <i>/var/run/lirc/lircd</i>.</dd> 
<dt><b>--localedir=</b><i>dir</i></dt> 
<dd>Search for locale files in <i>dir</i> (default is ./locale).</dd> 
<dt><b>-m, --mute</b></dt> 
<dd>Mute audio of the primary DVB device at startup.</dd> 
<dt><b>--no-kbd</b></dt> 
<dd>Don't use the keyboard as an input device.</dd> 
<dt><b>-p </b><i>port</i><b>, --port=</b><i>port</i></dt> 
<dd>Use <i>port</i> for SVDRP. A value of <b>0</b> turns off SVDRP. The default SVDRP port is <b>6419</b>. You need to edit the file <i>svdrphosts.conf</i> in order to enable access to the SVDRP port from hosts other than the localhosts. Note that this option only changes the TCP port used for SVDRP commands. The UDP port for discovering peer VDRs in the same network is always set to 6419 and can't be changed.</dd> 
<dt><b>-P </b><i>options</i><b>, --plugin=</b><i>options</i></dt> 
<dd>Load a plugin, defined by the given <i>options</i>. The first word in <i>options</i> must be the name of an existing <b>vdr</b> plugin, optionally followed by a blank separated list of command line options for that plugin. If <i>options</i> contains any blanks, you need to enclose it in quotes, like for example <p><b>vdr -P &quot;abc -a -b xyz&quot;</b></p> <p>which would load a plugin named <b>abc</b>, giving it the command line options <b>-a -b xyz</b>. If you want to load all available plugins (without any particular options) you can use</p> <p><b>vdr -P &quot;*&quot;</b></p> <p>(note the quotes around the asterisk to prevent wildcard expansion).</p> </dd> 
<dt><b>-r </b><i>cmd</i><b>, --record=</b><i>cmd</i></dt> 
<dd>Call <i>cmd</i> before and after a recording. See the file <i>INSTALL</i> for more information.</dd> 
<dt><b>--resdir=</b><i>dir</i></dt> 
<dd>Read resource files from <i>dir</i> (default is to read them from the config directory).</dd> 
<dt><b>--showargs[=</b><i>dir</i><b>]</b></dt> 
<dd>Read command line arguments from <i>dir</i> (default is <i>/etc/vdr/conf.d</i>), display them to the console and exit.</dd> 
<dt><b>-s </b><i>cmd</i><b>, --shutdown=</b><i>cmd</i></dt> 
<dd>Call <i>cmd</i> to shutdown the computer. See the file <i>INSTALL</i> for more information.</dd> 
<dt><b>--split</b></dt> 
<dd>Split edited files at the editing marks. This option is only useful in conjunction with --edit, and must precede that option to have an effect.</dd> 
<dt><b>-t </b><i>tty</i><b>, --terminal=</b><i>tty</i></dt> 
<dd>Set the controlling terminal.</dd> 
<dt><b>-u </b><i>user</i><b>, --user=</b><i>user</i></dt> 
<dd>Run as user <i>user</i> in case vdr was started as user 'root'. Starting vdr as 'root' is necessary if the system time shall be set from the transponder data, but for security reasons vdr can switch to a lesser privileged user id during normal operation. <i>user</i> can be a user name or a numerical id.</dd> 
<dt><b>--updindex=</b><i>rec</i></dt> 
<dd>Update the index file for the given recording. <i>rec</i> must be the full path name of an existing recording. The recording must be in TS format. If the recording already has an index file, it will be checked whether it is complete, and will be updated if it isn't. If there is no index file yet, a new one will be generated. The program will return immediately after updating the index. Note that using this option while another instance of VDR is currently replaying the given recording, or if the recording has not been finished yet, may lead to unexpected results.</dd> 
<dt><b>--userdump</b></dt> 
<dd>Allow coredumps if -u is given (only for debugging).</dd> 
<dt><b>--vfat</b></dt> 
<dd>For backwards compatibility (same as --dirnames= 250,40,1).</dd> 
<dt><b>-v </b><i>dir</i><b>, --video=</b><i>dir</i></dt> 
<dd>Use <i>dir</i> as video directory. The default is <i>/video</i>.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-w </b><i>sec</i><b>, --watchdog=</b><i>sec</i></dt> 
<dd>Activate the watchdog timer with a timeout of <i>sec</i> seconds. A value of <b>0</b> (default) disables the watchdog.</dd>
</dl>
<p>If started without any options, vdr tries to read command line options from files named '*.conf' in the directory /etc/vdr/conf.d. Files are read in alphabetical order. See <a href="/docs/linux/man/5-vdr/">vdr</a>(5) for details.</p> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGINT, SIGTERM</b></dt> 
<dd>Program exits with status 0.</dd> 
<dt><b>SIGHUP</b></dt> 
<dd>Program exits with status 1. This can be used to force a reload, for example if an update has been installed.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>An error has been detected which requires the DVB driver and <b>vdr</b> to be reloaded.</dd> 
<dt><b>2</b></dt> 
<dd>An non-recoverable error has been detected, <b>vdr</b> has given up.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>channels.conf</i></dt> 
<dd>Channel configuration.</dd> 
<dt><i>timers.conf</i></dt> 
<dd>Timer configuration.</dd> 
<dt><i>setup.conf</i></dt> 
<dd>User definable setup.</dd> 
<dt><i>commands.conf</i></dt> 
<dd>User definable commands (executed from the <b>Commands</b> menu).</dd> 
<dt><i>svdrphosts.conf</i></dt> 
<dd>SVDRP host configuration, defining which hosts or networks are given access to the SVDRP port.</dd> 
<dt><i>marks</i></dt> 
<dd>Contains the editing marks defined for a recording.</dd> 
<dt><i>info</i></dt> 
<dd>Contains a description of the recording.</dd> 
<dt><i>resume</i></dt> 
<dd>Contains the index into the recording where the last replay session left off.</dd> 
<dt><i>index</i></dt> 
<dd>Contains the file number, offset and type of each frame of the recording.</dd> 
<dt><i>remote.conf</i></dt> 
<dd>Contains the key assignments for the remote control.</dd> 
<dt><i>keymacros.conf</i></dt> 
<dd>Contains user defined remote control key macros.</dd> 
<dt><i>00001.ts </i>... <i>65535.ts</i></dt> 
<dd>The actual data files of a recording.</dd> 
<dt><i>epg.data</i></dt> 
<dd>Contains all current EPG data. Can be used for external processing and will also be read at program startup to have the full EPG data available immediately.</dd> 
<dt><i>donerecs.data</i></dt> 
<dd>Contains the names of recordings that have been done by pattern timers with '@' as the first character of the pattern. File names are appended to this file after a recording has finished, and the entire file is read upon startup of VDR.</dd> 
<dt><i>.update</i></dt> 
<dd>If this file is present in the video directory, its last modification time will be used to trigger an update of the list of recordings in the &quot;Recordings&quot; menu.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-vdr/">vdr</a></b>(5),<b><a href="/docs/linux/man/1-svdrpsend/">svdrpsend</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Klaus Schmidinger, with contributions from many others. See the file <i>CONTRIBUTORS</i> in the <b>vdr</b> source distribution.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;vdr-bugs@tvdr.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2021 Klaus Schmidinger.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
