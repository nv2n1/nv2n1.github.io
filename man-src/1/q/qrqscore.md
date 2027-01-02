---
title: "qrqscore(1)"
name: "qrqscore"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrqscore/"
description: "qrq – High speed Morse telegraphy trainer"
---

<p>qrq – High speed Morse telegraphy trainer</p>
 <h2>SYNOPSIS</h2>
<p>qrq</p><p>qrqscore [OPTION]</p><h2>DESCRIPTION</h2>
<p><b>qrq</b> is an open source Morse code trainer for various platforms and operating systems, similar to the classic DOS version of Rufz by DL4MM.</p>
<p>It's not intended for learning telegraphy (have a look at http://radio.linux.org.au/ for CW learning software), but to improve the ability to copy callsigns at high speeds, as needed for example for contesting.</p>
<p>After starting the software and setting up the parameters (speed, CW waveform...), the program sends 50 amateur radio callsigns. When entering a copied callsign correctly, the speed increases, otherwise it decreases. Points are awarded for correctly copied callsigns, depending on the speed.</p>
<p>A scoreboard/toplist exists on the author's website, at https://fkurz.net/ham/qrqtop.php. The local toplist file can be synchronized with the online toplist with <b>qrqscore -d</b> and you can upload your own top scores by invoking <b>qrqscore -u.</b></p>
 <h2>FILES</h2>
<p><i>qrqrc</i></p>
<p>Default configuration file</p><p><i>callbase.qcb</i></p><p>Database of amateur radio callsigns used by qrq. Other files may be loaded.</p><p><i>toplist</i></p><p>Default toplist file</p>
<p><b>qrq</b> is looking for these files in the current directory, in ~/.qrq/ or in DESTDIR/share/qrq/ (in that order). In the latter case, ~/.qrq/ is created, for an user-specific toplist and configuration.</p> <h2>AUTHOR</h2>
<p>Fabian Kurz, DJ5CW &lt;fabian@fkurz.net&gt; - https://fkurz.net/ham/qrq.html</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-morse/">morse</a></b>(1)</p>
