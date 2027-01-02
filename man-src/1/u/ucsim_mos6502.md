---
title: "ucsim_mos6502(1)"
name: "ucsim_mos6502"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucsim_mos6502/"
description: "s51, savr, sz80 – 8051, AVR and Z80 microcontrollers simulator for SDCC."
---

<p>s51, savr, sz80 – 8051, AVR and Z80 microcontrollers simulator for SDCC.</p> <h2>SYNOPSIS</h2>
<pre><code>s51 [options] filenames
savr [options] filenames
sz80 [options] filenames</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of <b>SDCC</b>, and is limited to the meaning of the options.</p>
<p>For complete and current documentation, refer to the <b>ucSim simulator User Guide.</b></p> <h2>DESCRIPTION</h2>
<p><b>ucSim</b> is a microcontroller simulator. It is extensible to support different microcontroller families.</p>
<p><b>MCS51</b> family is simulated by<b>s51</b>. <br/> <b>AVR</b> family is simulated by <b>savr</b>. <br/> <b>Z80</b> processor is simulated by <b>sz80</b>.</p>
<p>Specified files must be names of Intel hex files. Simulator loads them in specified order into the ROM of the simulated system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t </b><i>CPU</i></dt> 
<dd>Type of CPU. Recognized types are: 51, 8051, 8751, C51, 80C51, 87C51, 31, 8031, C31, 80C31, 52, 8052, 8752, C52, 80C52, 87C52, 32, 8032, C32, 80C32, 51R, 51RA, 51RB, 51RC, C51R, C51RA, C51RB, C51RC, 89C51R, 251, C251, DS390, DS390F. Note that recongition of a CPU type as option does not mean that the simulator can simulate that kind of CPU. Default type is C51. DS390 supports Dallas DS80C390 dual-dptr operations, DS390F supports minimal flat24 mode code and dual-dptr operations.</dd> 
<dt><b>-X </b><i>freq[k|M]</i></dt> 
<dd>XTAL frequency is <i>freq</i> Hertz. <b>k</b> or <b>M</b> can be used to specify frequency in kHZ or MHz. Space is not allowed between the number and the <b>k</b> or <b>M</b>. Default value is 11059200 Hz.</dd> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Open command console on <i>file</i>. Command consoles are on standard input and output by default. Using this option the console can be opened on any file for example on the serial interface of the computer.</dd> 
<dt><b>-Z </b><i>portnum</i></dt> 
<dd>Listen for incoming connections on port <i>portnum</i>. Using this option uCsim can serve multiple consoles. You can get a console by simply telnet into machine running <b>uCsim</b>to port <i>portnumber</i>. This option is not available on platforms which doesn't support BSD networking.</dd> 
<dt><b>-s </b><i>file</i></dt> 
<dd>Connect serial interface of the simulated microcontroller to the <i>file</i>. Nothing is used by default which means that characters transmitted by serial interface of the simulated microcontroller go to nowhere and it will never receive anything. If you are going to communicate with serial interface interactively the best idea is to specify a teminal with <b>-s</b> option.</dd> 
<dt><b>-S </b><i>in=file,out=file</i></dt> 
<dd>Using this option you can specify different files for input and output streams that <b>uCsim</b> uses to simulate microprocessor's serial interface.</dd> 
<dt><b>-p prompt</b></dt> 
<dd>Using this option you can specify any string to be the prompt of command interpreter, for example: <pre>$ s51 -p &quot;s51&gt; &quot;
ucsim 0.2.12, Copyright (C) 1997 Daniel Drotos, Talker Bt.
ucsim comes with ABSOLUTELY NO WARRANTY; for details type `show w'.
This is free software, and you are welcome to redistribute it
under certain conditions; type `show c' for details.
s51&gt; </pre> </dd> 
<dt><b>-P</b></dt> 
<dd>Prompt will be a null ('\0') character. This feature can be useful for programs which controls simulator through a pipe.</dd> 
<dt><b>-V</b></dt> 
<dd>Verbose mode. The simulator notifies you about some kind of internal actions for example interrupts. Messages are printed on command console.</dd> 
<dt><b>-v</b></dt> 
<dd>Print out version number and stop.</dd> 
<dt><b>-H</b></dt> 
<dd>Print out types of known CPUs. Names printed out by this option can be used to determine CPU type using -t option.</dd> 
<dt><b>-h</b></dt> 
<dd>Print out a short help about the options and stop.</dd>
</dl> <h2>COPYING</h2>
<p>ucSim is distributed under the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p>sdcc(1), s51(1), savr(1), sz80(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Aurelien Jarno &lt;aurel32@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
