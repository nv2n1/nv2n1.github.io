---
title: "vkeybd(1)"
name: "vkeybd"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vkeybd/"
description: "vkeybd – virtual keyboard on X"
---

<p>vkeybd – virtual keyboard on X</p>
 <h2>SYNOPSIS</h2>
<pre><code>vkeybd [-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>vkeybd</b> is a virtual keyboard for AWE/OSS, MIDI/OSS and ALSA drivers. It's a simple fake of a MIDI keyboard on X-windows system. Enjoy a music with your mouse and <i>computer</i> keyboard :-)</p>
 <h2>OPTIONS</h2> <h3>Common Options</h3>
<dl> 
<dt><b>--device mode</b></dt> 
<dd>Use the specified mode for output device. The argument are <b>awe,</b> <b>midi</b> or <b>alsa,</b> for AWE/OSS, MIDI/OSS and ALSA devices, respectively. Default is <b>alsa.</b></dd> 
<dt><b>--config file</b></dt> 
<dd>Use the specified file as config file (see section &quot;KEYBOARD&quot;).</dd> 
<dt><b>--preset file</b></dt> 
<dd>Use the specified file as preset list file (see section &quot;PRESET LIST FILE&quot;).</dd> 
<dt><b>--channel num</b></dt> 
<dd>Specify the channel to be played for normal instruments. Valid only for MIDI and ALSA devices. Default is 0.</dd> 
<dt><b>--drum num</b></dt> 
<dd>Specify the channel to be played for drum instruments. Valid only for MIDI and ALSA devices. Default is 9.</dd> 
<dt><b>--octave num</b></dt> 
<dd>Specify the number of octaves to display keys. Default is 3.  </dd>
</dl> <h3>ALSA Device Option</h3>
<dl> 
<dt><b>--addr destination</b></dt> 
<dd>Set ALSA client and port numbers to be connected. If argument begins with 's' or 'S', the port is opened as subscription port, and events are sent to all connected subscribers. The port can be connected to other ports via <b><a href="/docs/linux/man/1-aconnect/">aconnect</a>(1).</b> Otherwise, <b>vkeybd</b> connects directly to the specified port. The argument must be a form like client:port or client.port, where client and port are index numbers listed in <b>/proc/asound/seq/clients.</b> Default is 's'.</dd> 
<dt><b>--name string</b></dt> 
<dd>Specify the name of client/port. Some applications like tk707 check the client/port name whether it is a valid MIDI device port. This options makes vkeybd possible to &quot;fake&quot; as a real MIDI device.  </dd>
</dl> <h3>OSS Sequencer Device Options</h3>
<dl> 
<dt><b>--seqdev file</b></dt> 
<dd>Specify the device file path for sequencer access. As default <b>/dev/sequencer</b> is used.</dd> 
<dt><b>--seqidx num</b></dt> 
<dd>Specify the synth device index for AWE32/64 WaveTable. If negative value is given, the device is auto-probed. Default value is -1.  </dd>
</dl> <h3>MIDI Device Option</h3>
<dl> 
<dt><b>--mididev num</b></dt> 
<dd>Speicfy the file path of MIDI device. Default value is /dev/midi.  </dd>
</dl> <h2>FILE MENU</h2>
<p><i>Connection</i> shows whether the <b>vkeybd</b> connects to the device. On OSS system, only one application is allowed to access sequencer device. Thus, if one wants to play another program even using another device, he needs to disconnect <b>vkeybd</b> once. On ALSA or OSS emulation on ALSA, you don't have to switch <b>vkeybd</b> off, since multiple access is allowed.</p>
<p>With <i>Save Config ,</i> the current keymap and view configuration are saved on <b>~/.vkeybdrc</b> config file. This file will be read at the next invoke.</p>
 <h2>VIEW MENU</h2>
<p>The menu shows the check buttons to toggle the display of control buttons.</p>
<p>With <i>Key/Velocity</i> button, a key and a velocity scale bars are shown. The key scale indicates the lowest note value of the visible keyboard (as default 48 = C4). The velocity scale bar is used to change the velocity of each note-on.</p>
<p>With <i>Control</i> button, controls for the current channel and for the MIDI continous-controls are enabled. The channel number is increased or decreased by clicking the right or left button around the shown channel number. The bank and preset are remembered for each channel. You may choose the CC to be adjusted by pull-down menu, which indicates <i>ModWheel</i> as default. Then change the parameter value with the scale bar at the right side.</p>
<p>With <i>Pitch</i> button, you may adjust pitch wheel. The pitch goes back to the center position when you click the <i>Pitch Clear</i> button at the left.</p>
<p>With <i>Program</i> button, the selection list of playing instrument is toggled. The shown presets are read from preset list file.</p>
 <h2>KEYBOARD</h2>
<p>Each visible key is mapped on your computer keyboard from 'z' to '\'. To use the computer keyboard, you should turn off auto repeat on your X display via <b><a href="/docs/linux/man/1-xset/">xset</a>(1)</b> :</p>
<dl> 
 
<dd>% xset -r</dd>
</dl>
<p>The key assignment can be changed by editing the config file <b>~/.vkeybdrc.</b> Once save the current configuration via <i>File/Save Config</i> menu. The config file is the Tcl source, and you may change the list of keymap as you wish.</p>
<p>The keymap is a list of elements consisting on the key symbol and the corresponding note offset. The key symbol is the X key symbol for assigned key, and note offset is the shifted note number from note key of beginning of keyboard, which is changed by <i>Key</i> scalebar. For example, when a pair of {a 8} is defined and the lowest MIDI key is 48, a MIDI note 56 will be turned on by pressing the key 'a'.</p>
 <h2>PRESET LIST FILE</h2>
<p>The preset list file is used to describe the list of MIDI preset names. If the command line option is omitted, the default preset list file <b>~/vkeybd.list,</b> <b>~/.vkeybd.list</b> and <b>$vkblib/vkeybd.list</b> are searched sequentially. The preset list will appear when <i>Program</i> toggle button is on, and you can select a tone to be played from the list.</p>
<p>The preset list file can be converted from <b>SoundFont(tm)</b> file via <b>sftovkb(1)</b> utility. For example,</p>
<dl> 
 
<dd>% sftovkb synthgm.sbk &gt; vkeybd.list</dd>
</dl> <h2>SEE ALSO</h2>
<p>sftovkb(1), X(1), <a href="/docs/linux/man/1-xset/">xset</a>(1), <a href="/docs/linux/man/1-aconnect/">aconnect</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Takashi Iwai &lt;tiwai@suse.de&gt;</p>
