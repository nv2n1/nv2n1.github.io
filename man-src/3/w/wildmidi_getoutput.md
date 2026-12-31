---
title: "wildmidi_getoutput(3)"
name: "wildmidi_getoutput"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_getoutput/"
description: "WildMidi_GetOutput – retrieve raw audio data"
---

<p>WildMidi_GetOutput – retrieve raw audio data</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
int WildMidi_GetOutput (midi *handle, int8_t *buffer, uint32_t size);</code></pre><h2>DESCRIPTION</h2>
<p>Places <i>size</i> bytes of audio data from a <i>handle</i>, previously opened by <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3) or <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3), into a buffer pointer to by <i>buffer</i>.</p>
<p><i>buffer</i> must be at least <i>size</i> bytes, with <i>size</i> being a multiple of 4 as the data is stored in 16bit interleaved stereo format.</p>
<dl> 
<dt><i>handle</i></dt> 
<dd>The identifier obtained from opening a midi file with <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b> or </b><b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b></b></dd> 
<dt><i>buffer</i></dt> 
<dd>The location supplied by the calling program where libWildMidi is to store the audio data. The audio data will be stored as signed 16bit interleaved stereo in native-endian byte order.</dd> 
<dt><i>size</i></dt> 
<dd>The size of the buffer in bytes. Since libWildMidi processes the audio in 16bit interleaved stereo format, this value needs to be a multiple of 4.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns -1 on error along with an error message sent to stderr, 0 when there is no more audio data, otherwise the number of bytes of audio data written to <i>buffer</i>.</p>
<p>NOTE: if the return value is less than the size you gave, this does not denote an error, it simply means the lib reached the end of the midi before it could fill the buffer.</p> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b>WildMidi_GetMidiOutput</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getinfo/">WildMidi_GetInfo</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
