---
title: "craftyrc(5)"
name: "craftyrc"
section: "5"
letter: "c"
url: "/docs/linux/man/5-craftyrc/"
description: "crafty.rc, .craftyrc – run control for crafty(6)"
---

<p>crafty.rc, .craftyrc – run control for <b>crafty(6)</b></p>
 <h2>DESCRIPTION</h2>
<p>A <b>Crafty</b> run control file should contain a sequence of valid <b>Crafty</b> commands, terminated by the command &quot;exit&quot; to restore standard input to the keyboard. This manual page gives a skeletal example. Even the few commands used are not fully explained, and should be looked up in &quot;crafty.doc&quot;. As for where the run control file should be, see <b>crafty(6)</b>.</p>
 <h2>EXAMPLE</h2>
<p># $HOME/.craftyrc (comments like this are fine).</p>
<p>! echo &quot;Reading $HOME/.craftyrc ...&quot; <br/> # Crafty's shell escape &quot;!&quot; lets us at system commands. <br/> # Echoed information will be in &quot;log.001&quot;.</p>
<p># PROCESSOR USAGE:</p>
<p>mt=0 <br/> # The &quot;mt&quot; command indicates how many processors to use. <br/> # With zero, multiprocessor support is disabled. <br/> # If Crafty has been compiled without SMP support, <br/> # a harmless error message results.</p>
<p># MEMORY USAGE:</p>
<p>hash=24M <br/> # Memory allowed for transposition hash table.</p>
<p>hashp=3M <br/> # Memory for pawn structure hash table. <br/> # These commands are well explained in &quot;crafty.doc&quot;. <br/> # Hopefully, someone will step in and rewrite this <br/> # example to properly use the more intricate &quot;adaptive&quot;.</p>
<p># ENDGAME TABLEBASES:</p>
<p>egtb ! <br/> # Enable tablebases. <br/> # The &quot;!&quot; has Crafty pat us on the head if we happen to <br/> # play a good move in the late endgame.</p>
<p>cache=1M <br/> # Define memory usage for caching tablebase probe info.</p>
<p># OUTPUT TUNING:</p>
<p>show book <br/> # Make Crafty verbose in the opening.</p>
<p># FINALLY, RESTORE CRAFTY'S INPUT TO THE KEYBOARD:</p>
<p>exit</p>
<p># End of $HOME/.craftyrc</p>

 <h2>SEE ALSO</h2>
<p><b>crafty</b>(6), /usr/share/doc/crafty</p> <h2>AUTHOR</h2>
<p>Robert Hyatt (hyatt@cis.uab.edu).</p>
