---
title: "xplaymidi(1)"
name: "xplaymidi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xplaymidi/"
description: "playmidi, xplaymidi, splaymidi – MIDI file player"
---

<p><code>playmidi, xplaymidi, splaymidi</code> – MIDI file player</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>[s|x]playmidi</code></td> <td>[<code>-a8cCdeEfF4gGiImoprRtvVz</code>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>playmidi</code> is a full-featured MIDI file player for Linux systems or others using the Voxware 3.5 sound driver or newer. It can play back MIDI files on general MIDI devices or FM or Gravis Ultrasound. If no files are specified, <code>playmidi</code> will give a summary of all command line options. If more than one file is specified, you can use xplaymidi or splaymidi or -r mode for interactive control, allowing you to skip to the previous song, next song, speed up or slow down the MIDI file, or repeat a MIDI file while viewing a real-time display of data in the MIDI file.</p>
<p>The Debian playmidi package does not include splaymidi.</p> <h2>OPTIONS</h2>
<p>Command line options are described below. (make sure to precede them with a dash (``-''))</p>
<dl> 
<dt><code>-H</code></dt> 
 
<dt><code>--help</code></dt> 
<dd> <p>display the help text then exit.</p> </dd> 
<dt><code>-v</code></dt> 
<dd> <p>verbosity (additive).</p> </dd> 
<dt><code>-8</code></dt> 
<dd> <p>force the use of 8-bit patches with the Gravis Ultrasound to conserve memory. Patches are automatically reloaded as 8-bit when memory runs out, but if you know in advance, you can save a step and speed up the loading process.</p> </dd> 
<dt><code>-c#</code></dt> 
<dd> <p>set the channel mask (in hexadecimal) of which channels to play from the MIDI file. This is useful if you have a MIDI file with some channels that don't sound very good on your hardware.</p> </dd> 
<dt><code>-d</code></dt> 
<dd> <p>ignore any drum (percussion) tracks in a MIDI file. This is useful for FM or any other hardware where percussion sounds especially bad. Also useful for MIDI files where the percussion is poorly written.</p> </dd> 
<dt><code>-e</code></dt> 
<dd> <p>send output to external MIDI. This is what you'll want to do if you have any MIDI hardware connected to your system. This option is the default for playmidi as distributed by upstream.</p> </dd> 
<dt><code>-f</code></dt> 
<dd> <p>send output to FM synth using FM patches. You'll need to use this option to playback on any non-MIDI soundcard with the exception of the Gravis Ultrasound. This option is the default for playmidi in Debian.</p> </dd> 
<dt><code>-4</code></dt> 
<dd> <p>send output to FM synth using 4-op OPL/3 patches (BROKEN!) Don't use this option since it doesn't work yet.</p> </dd> 
<dt><code>-g</code></dt> 
<dd> <p>send output to Gravis Ultrasound. If you have one of these without anything connected to the MIDI port, this option is for you.</p> </dd> 
<dt><code>-a</code></dt> 
<dd> <p>send output to various SoundBlaster cards, including AWE and Live. If you have one of these without anything connected to the MIDI port, this option is for you.</p> </dd> 
<dt><code>-E#</code></dt> 
<dd> <p>set mask of channels to always output to external MIDI. If you want to use more than one playback device, this option allows you to specify what channels to send to the external MIDI port. For example, 00FF would send channels 1 - 8 to external MIDI.</p> </dd> 
<dt><code>-F#</code></dt> 
<dd> <p>set mask of channels to always output to FM. Used as above.</p> </dd> 
<dt><code>-G#</code></dt> 
<dd> <p>set mask of channels to always output to gus. Used as above.</p> </dd> 
<dt><code>-i#</code></dt> 
<dd> <p>set the channel mask (in hexadecimal) of which channels to ignore from the MIDI file. This option is good for MIDI files with a few channels you don't want to listen to.</p> </dd> 
<dt><code>-p[chan,]prog[,chan,prog...]</code></dt> 
<dd> <p>forces a given program number (1-128) to be used for all output on given channel, or if no channel is specified, program will be used for all channels. For example: <code>-p33</code> sets all channels to program 33, <code>-p5,124</code> sets just channel 5 to program 124, and <code>-p1,33,2,55,9,22,10,17</code> sets channel 1 to program 33, channel 2 to program 55, channel 9 to program 22, and channel 10 (percussive) to use the Power Drum Set. If you're using a Waveblaster, you'll want to use <code>-p10,129</code> to set channel 10 to playback percussion. You should quote arguments to <code>-p</code> if you want to include whitespace between them.</p> </dd> 
<dt><code>-I</code></dt> 
<dd> <p>shows a list general MIDI programs and numbers. This is intended to make it easier to use the above option.</p> </dd> 
<dt><code>-t#</code></dt> 
<dd> <p>skews tempo by a factor (float). This is good for files you think the author wrote too slow or two fast. Also good if you want to listen to lots of files at high speeds, or play a file at slow speeds in order to learn to play a song on some instrument (like piano).</p> </dd> 
<dt><code>-r</code></dt> 
<dd> <p>real time ansi (25-line) playback graphics tracking of all notes on each channel and the current playback clock. This flag is assumed when using xplaymidi or splaymidi.</p> </dd> 
<dt><code>-P#</code></dt> 
<dd> <p>remap all percussion channels to play on given channel. This is useful if you have a file with percussion on multiple MIDI channels and your MIDI hardware only supports percussion on one channel. For example <code>-P10</code> would send all percussion channels to channel 10.</p> </dd> 
<dt><code>-R#</code></dt> 
<dd> <p>set initial reverb level. Valid range is 0 - 127. For FM, the setting is either &quot;on&quot; (nonzero), or &quot;off&quot; (zero).</p> </dd> 
<dt><code>-C#</code></dt> 
<dd> <p>set initial chorus level. Valid range is 0 - 127.</p> </dd> 
<dt><code>-Vchn,vel[,chn,vel...]</code></dt> 
<dd> <p>set velocity for all notes in a channel. All velocity information for the given channel will be replaced by the given velocity. One day I'll change this option to allow all channels to be modified as with the <code>-p</code> option.</p> </dd> 
<dt><code>-x#</code></dt> 
<dd> <p>excludes the given channel number from the mask of channels to load from the MIDI file.</p> </dd> 
<dt><code>-z</code></dt> 
<dd> <p>zero channel data in output stream — for special applications.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Nathan Laredo (laredo@gnu.ai.mit.edu)</p> <h2>HISTORY</h2>
<p><code>playmidi</code> was originally designed out of impatience with other MIDI players. The startup time is negligible on all devices except Gravis Ultrasound (must wait for patches to load). The meaning of the various real-time displays is yet to be documented.</p>
<p>Playmidi 2.x is nearly a total re-write compared with the original 1.1 release.</p> <h2>BUGS</h2>
<p>splaymidi doesn't properly restore terminal mode on exit; you may want to use &quot;;stty sane&quot; at the end of any splaymidi command. GUS playback quality will improve as kernel driver improves. A lot of new features of playmidi are as of yet undocumented. 4-op FM playback doesn't work. Some incomplete or corrupted MIDI files may cause unpredictable results or seg faults. No other known bugs. If you want new features or find undocumented ones (bugs), please email laredo@gnu.ai.mit.edu.</p>
