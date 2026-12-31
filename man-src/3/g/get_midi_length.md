---

title: "get_midi_length(3)"
name: "get_midi_length"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_midi_length/"
description: "get_midi_length – Determines the total playing time of a midi, in seconds. Allegro game programming library."
---

<p>get_midi_length – Determines the total playing time of a midi, in seconds. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int get_midi_length(MIDI *midi);</code></pre><h2>DESCRIPTION</h2>
<p>This function will simulate playing the given MIDI, from start to end, to determine how long it takes to play. After calling this function, midi_pos will contain the negative number of beats, and midi_time the length of the midi, in seconds.</p>
<p>Note that any currently playing midi is stopped when you call this function. Usually you would call it before play_midi, to get the length of the midi to be played, like in this example:</p>

<pre>   length = get_midi_length(my_midi);
   play_midi(my_midi);
   do {
      pos = midi_time;
      textprintf_ex(screen, font, 0, 0, c, -1, &quot;%d:%02d / %d:%02d\n&quot;,
         pos / 60, pos % 60, length / 60, length % 60);
      rest(100);
   } while(pos &lt;= length);</pre> <h2>RETURN VALUE</h2>
<p>Returns the value of midi_time, the length of the midi.</p>
 <h2>SEE ALSO</h2>
<p><b>load_midi</b>(3alleg4), <b>midi_time</b>(3alleg4), <b>midi_pos</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>
