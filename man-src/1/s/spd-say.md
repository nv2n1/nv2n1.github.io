---

title: "spd-say(1)"
name: "spd-say"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spd-say/"
description: "spd-say – send text-to-speech output request to speech-dispatcher"
---

<p>spd-say – send text-to-speech output request to speech-dispatcher</p> <h2>SYNOPSIS</h2>
<pre><code>spd-say [options] "some text"</code></pre><h2>DESCRIPTION</h2>
<p>send text-to-speech output request to speech-dispatcher</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b>, <b>--rate</b></dt> 
<dd>Set the rate of the speech (between <b>-100</b> and +100, default: 0)</dd> 
<dt><b>-p</b>, <b>--pitch</b></dt> 
<dd>Set the pitch of the speech (between <b>-100</b> and +100, default: 0)</dd> 
<dt><b>-R</b>, <b>--pitch-range</b></dt> 
<dd>Set the pitch range of the speech (between <b>-100</b> and +100, default: 0)</dd> 
<dt><b>-i</b>, <b>--volume</b></dt> 
<dd>Set the volume (intensity) of the speech (between <b>-100</b> and +100, default: 0)</dd> 
<dt><b>-o</b>, <b>--output-module</b></dt> 
<dd>Set the output module</dd> 
<dt><b>-O</b>, <b>--list-output-modules</b></dt> 
<dd>Get the list of output modules</dd> 
<dt><b>-I</b>, <b>--sound-icon</b></dt> 
<dd>Play the sound icon</dd> 
<dt><b>-l</b>, <b>--language</b></dt> 
<dd>Set the language (ISO code)</dd> 
<dt><b>-t</b>, <b>--voice-type</b></dt> 
<dd>Set the preferred voice type (male1, male2, male3, female1, female2 female3, child_male, child_female)</dd> 
<dt><b>-L</b>, <b>--list-synthesis-voices</b></dt> 
<dd>Get the list of synthesis voices</dd> 
<dt><b>-y</b>, <b>--synthesis-voice</b></dt> 
<dd>Set the synthesis voice</dd> 
<dt><b>-c</b>, <b>--character</b></dt> 
<dd>Speak the character</dd> 
<dt><b>-k</b>, <b>--key</b></dt> 
<dd>Speak the key</dd> 
<dt><b>-m</b>, <b>--punctuation-mode</b></dt> 
<dd>Set the punctuation mode (none, some, most, all)</dd> 
<dt><b>-s</b>, <b>--spelling</b></dt> 
<dd>Spell the message</dd> 
<dt><b>-x</b>, <b>--ssml</b></dt> 
<dd>Set SSML mode on (default: off)</dd> 
<dt><b>-e</b>, <b>--pipe-mode</b></dt> 
<dd>Read text to be spoken on stdin, write it on stdout unchanged, and the</dd>
</dl>
<p>corresponding speech through Speech Dispatcher.</p>
<dl> 
<dt><b>-P</b>, <b>--priority</b></dt> 
<dd>Set priority of the message (important, message, text, notification, progress;default: text)</dd> 
<dt><b>-N</b>, <b>--application-name</b></dt> 
<dd>Set the application name used to establish the connection to specified string value (default: spd-say)</dd> 
<dt><b>-n</b>, <b>--connection-name</b></dt> 
<dd>Set the connection name used to establish the connection to specified string value (default: main)</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>Wait till the message is spoken or discarded</dd> 
<dt><b>-S</b>, <b>--stop</b></dt> 
<dd>Stop speaking the message being spoken</dd> 
<dt><b>-C</b>, <b>--cancel</b></dt> 
<dd>Cancel all messages</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version and copyright info</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print this info</dd>
</dl>
<p>Please report bugs to speechd-discuss@nongnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2012 Brailcom, o.p.s. <br/> This is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version. Please see COPYING for more details.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>spd-say</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>spd-say</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info spd-say</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
