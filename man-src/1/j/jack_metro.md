---

title: "jack_metro(1)"
name: "jack_metro"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jack_metro/"
description: "jack_metro – JACK toolkit metronome"
---

<p>jack_metro – JACK toolkit metronome</p> <h2>SYNOPSIS</h2>
<pre><code>jack_metro [ -n name ] [ -f hz ] [ -D msecs ] [-a % ] [ -d % ] -b bpm</code></pre><h2>DESCRIPTION</h2>
<p><b>jack_metro</b> is a simple metronome for JACK. It generates a synthetic &quot;tick&quot; sound for every beat. Note that is does <b>not</b> connect its output port by default - to hear the sound it makes you must connect them using some other tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--name</b></dt> 
<dd>Specify a name for this instance of the metronome.</dd> 
<dt><b>-f</b>, <b>--frequency</b> Hz</dt> 
<dd>Define the frequency of the &quot;tick&quot; in Hz.</dd> 
<dt><b>-D</b>, <b>--duration</b> msecs</dt> 
<dd>Define the duration of the &quot;tick&quot; in milliseconds.</dd> 
<dt><b>-a</b>, <b>--attack</b> %-age</dt> 
<dd>Define the duration of the attack phase of the &quot;tick&quot; as a percentage of the duration.</dd> 
<dt><b>-d</b>, <b>--decay</b> %-age</dt> 
<dd>Define the duration of the decay phase of the &quot;tick&quot; as a percentage of the duration.</dd> 
<dt><b>--b</b>, <b>--bpm</b> bpm</dt> 
<dd>Define the number of beats per minute.</dd>
</dl> <h2>AUTHOR</h2>
<p>Anthony Van Groningen</p>
