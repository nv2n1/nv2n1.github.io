---
title: "auctl(1)"
name: "auctl"
section: "1"
letter: "a"
url: "/docs/linux/man/1-auctl/"
description: "auctl – control various audio server parameters"
---

<p>auctl – control various audio server parameters</p> <h2>SYNOPSYS</h2>
<p><b>auctl</b> [-audio <i>servername</i>] [-q] [<i>command...</i>]</p> <h2>DESCRIPTION</h2>
<p>The <i>auctl</i> program can be used to control various audio server parameters. It is typically used when connecting up new devices, or to set user preferences. If no command is specified on the program command line, <i>auctl</i> reads commands from the standard output. If the standard input and standard output are both attached to a terminal, an interactive prompt is provided.</p> <h2>OPTIONS</h2>
<p>The following options may be used with <i>auctl</i>:</p>
<dl> 
<dt><b>-audio </b><i>servername</i></dt> 
<dd>This option specifies the Network Audio System server on which the files should be played.</dd> 
<dt><b>-q</b></dt> 
<dd>This option indicates that no prompt should be given when reading commands from the standard input.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following commands may be used with <i>auctl</i>:</p>
<dl> 
<dt><b>help</b></dt> 
<dd>This command prints a list of the commands that may be given.</dd> 
<dt><b>set device <i>id</i> gain [=,+,-] <i>percent</i></b></dt> 
<dd>With <i>=</i>, this command sets the gain on the device specified by <i>id</i> to the indicated percentage, or alters it by the given number of percentage points if <i>+</i> or <i>-</i> is used. If the <i>id</i> is a decimal number <b>n</b>, the <i>nth</i> device returned by the server (see <i>auinfo</i>) is used. Otherwise, <i>id</i> should be a hexidecimal number specifying the resource identifier of the desired device.</dd> 
<dt><b>set device <i>id</i> linemode = low</b></dt> 
<dd>This command sets the linemode of the device specified by <i>id</i> to the lower setting appropriate for microphones.</dd> 
<dt><b>set device <i>id</i> linemode = hi</b></dt> 
<dd>This command sets the linemode of the device specified by <i>id</i> to the higher setting appropriate for CD players.</dd> 
<dt><b>list device <i>id</i> gain</b></dt> 
<dd>This command lists the gain of the specified device in the form needed to set it.</dd> 
<dt><b>list device <i>id</i> linemode</b></dt> 
<dd>This command lists the line mode of the specified device in the form needed to set it.</dd> 
<dt><b>list device <i>id</i></b></dt> 
<dd>This command lists the gain and line mode of the specified device.</dd> 
<dt><b>quit, exit, or ^D</b></dt> 
<dd>Either of these commands or an end of file causes the program to exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables are used by <i>auctl</i>:</p>
<dl> 
<dt><b>AUDIOSERVER</b></dt> 
<dd>This specifies the name of default audio server to contact if no name is explicitly given on the command line.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>This specifies the name of an X Window System display that should be assumed to also have a corresponding Network Audio System server.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nas(1), auplay(1), audial(1), audemo(1), autool(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 1993, 1994 Network Computing Devices, Inc.</p> <h2>AUTHOR</h2>
<p>Jim Fulton, Network Computing Devices, Inc.</p>
