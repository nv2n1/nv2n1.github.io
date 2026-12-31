---

title: "midicopy(1)"
name: "midicopy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-midicopy/"
description: "midicopy – Copy selected track, channel, time interval of a MIDI file to another MIDI file"
---

<p>midicopy – Copy selected track, channel, time interval of a MIDI file to another MIDI file</p> <h2>SYNOPSIS</h2>
<pre><code>midicopy [-ver] [-trks n1,n2,..] [-xtrks n1,n2,..] [-xchns n1,n2,..] [-chans n1,n2,...] [-from n (in midi ticks)] [-to n (in midi ticks)] [-fromsec %f n (in seconds)] [-tosec n (in seconds)] [-frombeat %f n (in beats)] [-tobeat n (in beats)] [-replace trk,loc,val] [-tempo %n] [-speed %f] [-drumfocus n m] [-mutenodrum [%d]] [-setdrumloudness n m] [-focusontrack n1,n2,... (from 1)] [-focusonchannel n1,n2,... (from 1)] [-attenuation n] [-nobends] [-indrums n1,n2,...] [-xdrums n1,n2,...] [-onlydrums] [-nodrums] [-transpose n (semitones)] input.mid output.mid</code></pre><h2>DESCRIPTION</h2>
<p><b>midicopy</b> is used to copy part of a MIDI file to another MIDI file. You can select a particular time interval, particular channels, and particular tracks or any combinations. If one or both of the run time parameters -from or -to are included, the program returns the playing time in seconds of the output file. Midicopy was developed by Seymour Shlien from the midifilelib distribution available from <i>http://www.harmony-central.com/MIDI/midifilelib.tar.gz</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ver</b></dt> 
<dd>prints version number and then exits</dd> 
<dt><b>-trks n1,n2, etc</b></dt> 
<dd>Selects the tracks to be copied where the track numbers start from 1. If more than one track is specified, they should be separated by commas. You should always copy track 1 since by convention it contains information pertinent to all the other tracks. By default all tracks are copied unless you specify particular tracks using this run time parameter.</dd> 
<dt><b>-xtrks n1,n2, etc</b></dt> 
<dd>Lists the tracks to exclude from copying. All other tracks are copied. This option does not work in combination with -trks.</dd> 
<dt><b>-xchns n1,n2, etc</b></dt> 
<dd>Lists the channels to exclude from copying. All other channels are copied. This option does not work in combination with -chns.</dd> 
<dt><b>-chns n</b></dt> 
<dd>Like above, it specifies the MIDI channels to be copied. By default all channels are copied. Channel numbers also start from 1.</dd> 
<dt><b>-from n</b></dt> 
<dd>The program will copy all MIDI commands starting from midi pulse number n. By default it will start from time zero or the beginning of the MIDI file.</dd> 
<dt><b>-to n</b></dt> 
<dd>Stops copying all events after midi pulse number n. By default the file is copied to the end.</dd> 
<dt><b>-frombeat n</b></dt> 
<dd>The program will copy all MIDI commands starting from quarter beat number n. By default it will start from time zero or the beginning of the MIDI file.</dd> 
<dt><b>-tobeat n</b></dt> 
<dd>Stops copying all events after quarter beat number n. By default the file is copied to the end.</dd> 
<dt><b>-fromsec n</b></dt> 
<dd>The program will copy all MIDI commands starting from time n in seconds.</dd> 
<dt><b>-tosec n</b></dt> 
<dd>Stops copying all events after time n in seconds. These two options (-fromsec and -tosec) do not work accurately if the MIDI file has more than one tempo command. Only the first one is used for converting seconds into MIDI pulse units. It is therefore preferable to use the -from and -to options.</dd> 
<dt><b>-replace trk,loc,val</b></dt> 
<dd>This option should be used alone. Midicopy will copy the entire file verbatim except it will replace a byte by val, where the byte is located in the specified track (trk) and specified position (loc). Commonly this function is used for changing a particular MIDI program number (instrument) associated with a channel. You need to know the byte count in the track of that parameter in order to use this function,</dd> 
<dt><b>-tempo quarter notes/minute</b></dt> 
<dd>All tempo indications in the midi file will be replaced with the above value.</dd> 
<dt><b>-speed factor</b></dt> 
<dd>All tempo indications in the midi file will be multiplied with this factor. Values greater than 1.0 will speed up the music while lower values slow the music. The factor is a floating point value.</dd> 
<dt><b>-drumfocus drum-code excluded_drum_velocities</b></dt> 
<dd>The selected drum line (specified by the drum-code pitch value) is highlighted by reducing the loudness of all other drum lines to the excluded_drum_velocities value. The drum-code value must be in the range of 35 to 81 inclusive.</dd> 
<dt><b>-mutenodrum [level]</b></dt> 
<dd>All channels which are not 9 (drum channel) are attenuated to the given level. If level is not specified, it is assumed to be zero.</dd> 
<dt><b>-setdrumloudness n m</b></dt> 
<dd>where n is between 35 to 81 inclusive and m is the loudness between 0 and 127. The loudness of all instances of drum n are changed to m.</dd> 
<dt><b>-focusontrack n1,n2,...</b></dt> 
<dd>The velocities of notes in all tracks except n are attenuated.</dd> 
<dt><b>-focusonchannel n1,n2,...</b></dt> 
<dd>The velocities of notes in all channels except n are attenuated.</dd> 
<dt><b>-attenuation n</b></dt> 
<dd>Specifies the amount the note velocities are reduced by either -focusontracks or -focusonchannels. Current default is 70.</dd> 
<dt><b>-nobends</b></dt> 
<dd>Suppresses all channel pitchbend commands.</dd> 
<dt><b>-indrums n1,n2,...</b></dt> 
<dd>Only allow percussions with codes n1,n2,...</dd> 
<dt><b>-xdrums n1,n2,...</b></dt> 
<dd>Exclude the percussions with codes n1,n2,...</dd> 
<dt><b>-onlydrums</b></dt> 
<dd>Only copy the percussion channel.</dd> 
<dt><b>-nodrums</b></dt> 
<dd>Copy all channels except the percussion channel.</dd> 
<dt><b>-transpose n (semitones)</b></dt> 
<dd>Transpose pitch for all channels except the percussion by n semitones.  </dd>
</dl> <h2>EXAMPLE</h2>
<p><b>midicopy.exe -trks 1,5 -from 2669 -to 8634 uzicko.mid fragment.mid</b> Midicopy will copy tracks 1 and 5 starting from midi pulse position 2669 and ending at MIDI pulse position 8634.</p>
 <h2>SEE ALSO</h2>
<p><i>abcmtex</i>(1), <i><a href="/docs/linux/man/1-abc2abc/">abc2abc</a></i>(1), <i><a href="/docs/linux/man/1-abc2midi/">abc2midi</a></i>(1), <i><a href="/docs/linux/man/1-midi2abc/">midi2abc</a></i>(1) <i>,</i>yaps<i>(1)</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Seymour Shlien.</p> <h2>VERSION</h2>
<p>This man page describes midicopy version 1.40 from August 11 2024.</p>
