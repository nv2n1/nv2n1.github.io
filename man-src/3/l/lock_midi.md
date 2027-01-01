---
title: "lock_midi(3)"
name: "lock_midi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lock_midi/"
description: "lock_midi – Locks all the memory used by a MIDI file. Allegro game programming library."
---

<p>lock_midi – Locks all the memory used by a MIDI file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void lock_midi(MIDI *midi);</code></pre><h2>DESCRIPTION</h2>
<p>Under DOS, locks all the memory used by a MIDI file. You don't normally need to call this function because load_midi() does it for you.</p>
 <h2>SEE ALSO</h2>
<p><b>load_midi</b>(3alleg4)</p>
