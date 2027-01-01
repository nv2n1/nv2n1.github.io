---
title: "WildMidi_InitVIO(3)"
name: "wildmidi_initvio"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_initvio/"
description: "WildMidi_InitVIO – Initialize the library with file I/O callbacks"
---

<p>WildMidi_InitVIO – Initialize the library with file I/O callbacks</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
WildMidi_InitVIO (struct _WM_VIO *callbacks, const char *config_file, uint16_t rate, uint16_t options)</code></pre><h2>DESCRIPTION</h2>
<p>Initializes libWildMidi in preparation for playback, and sets the function pointers for file I/O as provided by the caller. This function only needs to be called once by the program using libWildMidi.</p>
<dl> 
<dt><i>callbacks</i></dt> 
<dd>Pointer to a file IO callbacks structure. The _WM_VIO structure is like the following: <pre>struct _WM_VIO {
 /* This function should allocate a buffer which has the size
  * of the requested file plus one (size+1), fill the buffer
  * with the file content, and the second parameter with the
  * size of the file. */
    void * (* allocate_file)(const char *, uint32_t *);
 /* This function should free the memory of the given buffer */
    void   (* free_file)    (void *);
};</pre> </dd> 
<dt><i>config-file</i></dt> 
<dd>The file that contains the instrument configuration for the library.</dd> 
<dt><i>rate</i></dt> 
<dd>The sound rate you want the the audio data output at. Rates accepted by libWildMidi are 11025 - 65000.</dd> 
<dt><i>options</i></dt> 
<dd>The initial options to set for the library. see below.</dd>
</dl> <dl> 
<dt>WM_MO_LOG_VOLUME</dt> 
<dd>By default the library uses linear volume levels typically used in computer MIDI players. These can differ somewhat to volume levels found on some midi hardware which may use a volume curve based on decibels. This option sets the volume levels to what you'd expect on such devices.</dd> 
<dt>WM_MO_ENHANCED_RESAMPLING</dt> 
<dd>By default libWildMidi uses linear interpolation for the resampling of the sound samples. Setting this option enables the library to use a resampling method that attempts to fill in the gaps giving richer sound.</dd> 
<dt>WM_MO_REVERB</dt> 
<dd>libWildMidi has an 8 reflection reverb engine. Use this option to give more depth to the output.</dd> 
<dt>WM_MO_WHOLETEMPO</dt> 
<dd>Ignores the fractional or decimal part of a tempo setting. If you are having timing issues try <i>WM_MO_ROUNDTEMPO</i> before trying this option. This option added due to some software not supporting fractional tempos allowable in the MIDI specification.</dd> 
<dt>WM_MO_ROUNDTEMPO</dt> 
<dd>Rounds the fractional or decimal part of a tempo setting. Try this option is you are having timing issues, if this fails then try <i>WM_MO_WHOLETEMPO</i>. This option added due to some software not supporting fractional tempos allowable in the MIDI specification.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getoutput/">WildMidi_GetOutput</a></b>(3)<b>,</b> <b>WildMidi_GetMidiOutput</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getinfo/">WildMidi_GetInfo</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
