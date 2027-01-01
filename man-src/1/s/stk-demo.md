---
title: "stk-demo(1)"
name: "stk-demo"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stk-demo/"
description: "stk-demo – Sound Synthesis Toolkit demo application"
---

<p>stk-demo – Sound Synthesis Toolkit demo application</p> <h2>SYNOPSIS</h2>
<pre><code>stk-demo Instrument [options]
STKDemo</code></pre><h2>DESCRIPTION</h2>
<p>The stk-demo program demonstrates several of the algorithms that are built into the Sound Synthesis Toolkit (STK). The stk-demo is a command line program, but it has a GUI frontend called STKDemo. Use STKDemo if you want to try out the different synthesis algorithms implemented in STK.</p>
<p>The stk-demo program can be used to build your own synthesizer/sequencer combination. The program is listening to SKINI commands on stdin.</p>
<p><b>Instrument</b> can be one of the following:</p>
<p>Clarinet, BlowHole, Saxofony, Flute, Brass, BlowBotl, Bowed, Plucked, StifKarp, Sitar, Mandolin, Rhodey, Wurley, TubeBell, HevyMetl, PercFlut, BeeThree, FMVoices, VoicForm, Moog, Simple, Drummer, BandedWG, Shakers, ModalBar, Mesh2D, Resonate, Whistle</p>
<p>Simultaneous multiple output types are supported. Likewise, simultaneous control input types are supported. SKINI formatted scorefiles can be piped or redirected to stk-demo, though realtime control flags should be omitted when doing so. If the optional &lt;file names&gt; are not specified, default names will be indicated. Each flag must include its own '-' sign.</p>
 <h2>OPTIONS</h2>
<p><b>-s</b> RATE to specify a sample rate</p>
<dl> 
<dt><b>-n NUMBER</b></dt> 
<dd>specifies the number of voices to allocate</dd> 
<dt><b>-ow &lt;file name&gt;</b></dt> 
<dd>for .wav audio output file</dd> 
<dt><b>-os &lt;file name&gt;</b></dt> 
<dd>for .snd audio output file</dd> 
<dt><b>-om &lt;file name&gt;</b></dt> 
<dd>for .mat audio output file</dd> 
<dt><b>-oa &lt;file name&gt;</b></dt> 
<dd>for .aif audio output file</dd> 
<dt><b>-or</b></dt> 
<dd>for realtime audio output</dd> 
<dt><b>-ip</b></dt> 
<dd>for realtime control input by pipe</dd> 
<dt><b>-is &lt;port&gt;</b></dt> 
<dd>for realtime control input by socket</dd> 
<dt><b>-im</b></dt> 
<dd>for realtime control input by MIDI,</dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/stk-doc in the stk-doc package.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written for the Debian project (but may be used by others).</p>
