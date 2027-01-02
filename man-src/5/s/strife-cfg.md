---
title: "strife.cfg(5)"
name: "strife-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-strife-cfg/"
description: "strife.cfg – Chocolate Strife configuration file"
---

<p>strife.cfg – Chocolate Strife configuration file</p> <h2>DESCRIPTION</h2>
<p><i>strife.cfg</i> is the configuration file for <b>chocolate-strife</b>(6). The configuration options stored in the file are the same as those stored in the original DOS Vanilla Strife. Extra Chocolate Strife-specific options are stored in a separate configuration file, <b>chocolate-strife.cfg</b>.</p>
<p><i>strife.cfg</i> is normally stored in the user's home directory, as <i>~/.local/share/chocolate-strife/strife.cfg</i>. The path can be overridden using the <b>XDG_DATA_HOME</b> environment variable (see the XDG Base Directory Specification).</p>
<p>The <b>chocolate-strife-setup</b>(6) tool provides a simple to use front-end for editing <i>strife.cfg</i>.</p> <h2>FILE FORMAT</h2>
<p>The file is a plain-text file, consisting of a list of configuration options and their values, separated by whitespace. Each option is stored on a separate line. Options have different types; an option may have either an integer, floating point or string value. If the option is of a string type, the value is surrounded by quotes (&quot;).</p>
<p>For example:</p> 
<pre>integer_value                1
integer_value2               1
floating_point_value         4.2
string_value                 &quot;hello world&quot;
</pre> <p>Invalid lines or comments in the file will be ignored, but it is advisable not to put them in the file; the file is rewritten from scratch every time the game exits, so any invalid lines or comments will be lost.</p>
<p>Some options are used for keyboard key bindings; these are stored as integer values containing the keyboard scan code of the key to be bound to. Boolean values are also stored as integers, with a value of zero usually indicating &quot;false&quot; and a non-zero value indicating &quot;true&quot;.</p> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt><b>mouse_sensitivity</b></dt> 
<dd>Mouse sensitivity. This value is used to multiply input mouse movement to control the effect of moving the mouse. The &quot;normal&quot; maximum value available for this through the in-game options menu is 9. A value of 31 or greater will cause the game to crash when entering the options menu.</dd> 
<dt><b>sfx_volume</b></dt> 
<dd>Volume of sound effects, range 0-15.</dd> 
<dt><b>music_volume</b></dt> 
<dd>Volume of in-game music, range 0-15.</dd> 
<dt><b>show_talk</b></dt> 
<dd>If non-zero, dialogue text is displayed over characters' pictures when engaging actors who have voices.</dd> 
<dt><b>voice_volume</b></dt> 
<dd>Volume of voice sound effects, range 0-15.</dd> 
<dt><b>key_right</b></dt> 
<dd>Keyboard key to turn right.</dd> 
<dt><b>key_left</b></dt> 
<dd>Keyboard key to turn left.</dd> 
<dt><b>key_up</b></dt> 
<dd>Keyboard key to move forward.</dd> 
<dt><b>key_down</b></dt> 
<dd>Keyboard key to move backward.</dd> 
<dt><b>key_strafeleft</b></dt> 
<dd>Keyboard key to strafe left.</dd> 
<dt><b>key_straferight</b></dt> 
<dd>Keyboard key to strafe right.</dd> 
<dt><b>key_useHealth</b></dt> 
<dd>Keyboard key to use health.</dd> 
<dt><b>key_invquery</b></dt> 
<dd>Keyboard key to query inventory.</dd> 
<dt><b>key_mission</b></dt> 
<dd>Keyboard key to display mission objective.</dd> 
<dt><b>key_invPop</b></dt> 
<dd>Keyboard key to display inventory popup.</dd> 
<dt><b>key_invKey</b></dt> 
<dd>Keyboard key to display keys popup.</dd> 
<dt><b>key_invHome</b></dt> 
<dd>Keyboard key to jump to start of inventory.</dd> 
<dt><b>key_invEnd</b></dt> 
<dd>Keyboard key to jump to end of inventory.</dd> 
<dt><b>key_invLeft</b></dt> 
<dd>Keyboard key to scroll left in the inventory.</dd> 
<dt><b>key_invRight</b></dt> 
<dd>Keyboard key to scroll right in the inventory.</dd> 
<dt><b>key_invUse</b></dt> 
<dd>Keyboard key to use inventory item.</dd> 
<dt><b>key_invDrop</b></dt> 
<dd>Keyboard key to drop an inventory item.</dd> 
<dt><b>key_lookUp</b></dt> 
<dd>Keyboard key to look up.</dd> 
<dt><b>key_lookDown</b></dt> 
<dd>Keyboard key to look down.</dd> 
<dt><b>key_fire</b></dt> 
<dd>Keyboard key to fire the currently selected weapon.</dd> 
<dt><b>key_use</b></dt> 
<dd>Keyboard key to &quot;use&quot; an object, eg. a door or switch.</dd> 
<dt><b>key_strafe</b></dt> 
<dd>Keyboard key to turn on strafing. When held down, pressing the key to turn left or right causes the player to strafe left or right instead.</dd> 
<dt><b>key_speed</b></dt> 
<dd>Keyboard key to make the player run.</dd> 
<dt><b>use_mouse</b></dt> 
<dd>If non-zero, mouse input is enabled. If zero, mouse input is disabled.</dd> 
<dt><b>mouseb_fire</b></dt> 
<dd>Mouse button to fire the currently selected weapon.</dd> 
<dt><b>mouseb_strafe</b></dt> 
<dd>Mouse button to turn on strafing. When held down, the player will strafe left and right instead of turning left and right.</dd> 
<dt><b>mouseb_forward</b></dt> 
<dd>Mouse button to move forward.</dd> 
<dt><b>mouseb_speed</b></dt> 
<dd>Mouse button to turn on running. When held down, the player will run while moving.</dd> 
<dt><b>mouseb_jump</b></dt> 
<dd>Mouse button to jump.</dd> 
<dt><b>use_joystick</b></dt> 
<dd>If non-zero, joystick input is enabled.</dd> 
<dt><b>joyb_fire</b></dt> 
<dd>Joystick virtual button that fires the current weapon.</dd> 
<dt><b>joyb_strafe</b></dt> 
<dd>Joystick virtual button that makes the player strafe while held down.</dd> 
<dt><b>joyb_use</b></dt> 
<dd>Joystick virtual button to &quot;use&quot; an object, eg. a door or switch.</dd> 
<dt><b>joyb_speed</b></dt> 
<dd>Joystick virtual button that makes the player run while held down. If this has a value of 20 or greater, the player will always run, even if use_joystick is 0.</dd> 
<dt><b>joyb_jump</b></dt> 
<dd>Joystick virtual button that makes the player jump.</dd> 
<dt><b>screensize</b></dt> 
<dd>Screen size, range 3-11. A value of 11 gives a full-screen view with the status bar not displayed. A value of 10 gives a full-screen view with the status bar displayed.</dd> 
<dt><b>snd_channels</b></dt> 
<dd>Number of sounds that will be played simultaneously.</dd> 
<dt><b>snd_musicdevice</b></dt> 
<dd>Music output device. A non-zero value gives MIDI sound output, while a value of zero disables music.</dd> 
<dt><b>snd_sfxdevice</b></dt> 
<dd>Sound effects device. A value of zero disables in-game sound effects, a value of 1 enables PC speaker sound effects, while a value in the range 2-9 enables the &quot;normal&quot; digital sound effects.</dd> 
<dt><b>snd_sbport</b></dt> 
<dd>SoundBlaster I/O port. Unused.</dd> 
<dt><b>snd_sbirq</b></dt> 
<dd>SoundBlaster IRQ. Unused.</dd> 
<dt><b>snd_sbdma</b></dt> 
<dd>SoundBlaster DMA channel. Unused.</dd> 
<dt><b>snd_mport</b></dt> 
<dd>Output port to use for OPL MIDI playback. Unused.</dd> 
<dt><b>usegamma</b></dt> 
<dd>Gamma correction level. A value of zero disables gamma correction, while a value in the range 1-4 gives increasing levels of gamma correction.</dd> 
<dt><b>back_flat</b></dt> 
<dd>Name of background flat used by view border.</dd> 
<dt><b>nickname</b></dt> 
<dd>Multiplayer nickname (?).</dd> 
<dt><b>chatmacro0</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+0 is pressed.</dd> 
<dt><b>chatmacro1</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+1 is pressed.</dd> 
<dt><b>chatmacro2</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+2 is pressed.</dd> 
<dt><b>chatmacro3</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+3 is pressed.</dd> 
<dt><b>chatmacro4</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+4 is pressed.</dd> 
<dt><b>chatmacro5</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+5 is pressed.</dd> 
<dt><b>chatmacro6</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+6 is pressed.</dd> 
<dt><b>chatmacro7</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+7 is pressed.</dd> 
<dt><b>chatmacro8</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+8 is pressed.</dd> 
<dt><b>chatmacro9</b></dt> 
<dd>Multiplayer chat macro: message to send when alt+9 is pressed.</dd> 
<dt><b>comport</b></dt> 
<dd>Serial port number to use for SERSETUP.EXE (unused).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>chocolate-strife</b>(6), <b>chocolate-strife.cfg</b>(5), <b>chocolate-strife-setup</b>(6)</p>
