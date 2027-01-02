---
title: "rtkrcv(1)"
name: "rtkrcv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtkrcv/"
description: "rtkrcv – realtime positioning"
---

<p>rtkrcv – realtime positioning</p> <h2>SYNOPSIS</h2>
<pre><code>rtkrcv [-s][-p port|-d dev][-o file][-t level]</code></pre><h2>DESCRIPTION</h2>
<p>A command line version of the real-time positioning AP by RTKLIB. To start or stop RTK server, to configure options or to print solution/status, login a console and input commands. As default, stdin/stdout are used for the console. Use -p option for network login with telnet protocol. To show the available commands, type ? or help on the console. The initial processing options are loaded from default configuration file rtkrcv.conf. To change the file, use -o option. To configure the processing options, edit the configuration file or use set, load or save command on the console. To shutdown the program, use shutdown command on the console or send the USR2 signal to the process.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-s</dt> 
<dd>start RTK server on program startup</dd> 
<dt>-p port</dt> 
<dd>port number for telnet console</dd> 
<dt>-m port</dt> 
<dd>port number for monitor stream</dd> 
<dt>-d dev</dt> 
<dd>terminal device for console</dd> 
<dt>-o file</dt> 
<dd>configuration file</dd> 
<dt>-r level</dt> 
<dd>output solution status file (0:off,1:states,2:residuals)</dd> 
<dt>-t level</dt> 
<dd>debug trace level (0:off,1-5:on)  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt>start</dt> 
<dd>Start RTK server. No need the command if the program runs with -s option.</dd> 
<dt>stop</dt> 
<dd>Stop RTK server.</dd> 
<dt>restart</dt> 
<dd>Restart RTK server. If the processing options are set, execute the command to enable the changes.</dd> 
<dt>solution [cycle]</dt> 
<dd>Show solutions. Without option, only one solution is shown. With option, the solution is displayed at intervals of cycle (s). To stop cyclic display, send break (ctr-C).</dd> 
<dt>status [cycle]</dt> 
<dd>Show RTK status. Use option cycle for cyclic display.</dd> 
<dt>satellite [cycle]</dt> 
<dd>Show satellite status. Use option cycle for cyclic display.</dd> 
<dt>observ [cycle]</dt> 
<dd>Show observation data. Use option cycle for cyclic display.</dd> 
<dt>navidata [cycle]</dt> 
<dd>Show navigation data. Use option cycle for cyclic display.</dd> 
<dt>stream [cycle]</dt> 
<dd>Show stream status. Use option cycle for cyclic display.</dd> 
<dt>error</dt> 
<dd>Show error/warning messages. To stop messages, send break (ctr-C).</dd> 
<dt>option [opt]</dt> 
<dd>Show the values of processing options. Without option, all options are displayed. With option, only pattern-matched options are displayed.</dd> 
<dt>set opt [val]</dt> 
<dd>Set the value of a processing option to val. Without option val, prompt message is shown to input the value. The change of the processing option is not enabled before RTK server is restarted.</dd> 
<dt>load [file]</dt> 
<dd>Load processing options from file. Without option, default file rtkrcv.conf is used. To enable the changes, restart RTK server.</dd> 
<dt>save [file]</dt> 
<dd>Save current processing options to file. Without option, default file rtkrcv.conf is used.</dd> 
<dt>log [file|off]</dt> 
<dd>Record console log to file. To stop recording the log, use option off.</dd> 
<dt>help|? [path]</dt> 
<dd>Show the command list. With option path, the stream path options are shown.</dd> 
<dt>exit</dt> 
<dd>Exit and logout console. The status of RTK server is not affected by the command.</dd> 
<dt>shutdown</dt> 
<dd>Shutdown RTK server and exit the program.</dd> 
<dt>!command [arg...]</dt> 
<dd>Execute command by the operating system shell. Do not use the interactive command.  </dd>
</dl> <h2>NOTES</h2>
<p>Short form of a command is allowed. In case of the short form, the command is distinguished according to header characters.</p>
