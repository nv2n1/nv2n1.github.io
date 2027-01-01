---
title: "sfxtest(1)"
name: "sfxtest"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfxtest/"
description: "sfxtest – test utility for the Linux AWE32 driver"
---

<p>sfxtest – test utility for the Linux AWE32 driver</p> <h2>SYNOPSIS</h2>
<pre><code>sfxtest [command parameters] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sfxtest</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p><b>sfxtest</b> is a program designed for testing that the Linux AWE32 driver has been set up properly, and that the appropriate patch files are loaded correctly (using <a href="/docs/linux/man/1-sfxload/">sfxload</a>(1), or gusload(1)).</p> <h2>OPTIONS</h2>
<p>The program takes a series of commands followed by arguments. It accepts the following commands:-</p>
<dl> 
<dt><b>X</b></dt> 
<dd>Instructs the program to use channel control mode.</dd> 
<dt><b>x channel</b></dt> 
<dd>Changes the channel being operated on to <i>channel</i></dd> 
<dt><b>b bank</b></dt> 
<dd>Changes the bank being used to <i>bank</i></dd> 
<dt><b>p program</b></dt> 
<dd>Changes the program (instrument) being used to <i>program</i></dd> 
<dt><b>n note velocity</b></dt> 
<dd>Sends a noteon command for note <i>note</i> at velocity <i>velocity</i></dd> 
<dt><b>k</b></dt> 
<dd>Kills a note (sends noteoff).</dd> 
<dt><b>K note</b></dt> 
<dd>Kills the note <i>note</i> (used for channel mode).</dd> 
<dt><b>r value</b></dt> 
<dd>Sets the pitch sense to <i>value</i></dd> 
<dt><b>w value</b></dt> 
<dd>Sets the putch wheel to <i>value</i></dd> 
<dt><b>t</b></dt> 
<dd><i>time</i> Waits for <i>time</i> hundredths of a second.</dd> 
<dt><b>c value</b></dt> 
<dd>Sets the panning value to <i>value</i></dd> 
<dt><b>v note velocity</b></dt> 
<dd>Changes the key pressure of <i>note</i> to velocity <i>velocity</i></dd> 
<dt><b>D mode</b></dt> 
<dd>Sets the debug mode of the driver to <i>mode</i>. Higher values of mode are more verbose.</dd> 
<dt><b>C mode</b></dt> 
<dd>Sets the chorus type to <i>mode</i></dd> 
<dt><b>R mode</b></dt> 
<dd>Sets the reverb type to <i>mode</i></dd> 
<dt><b>F parameter value</b></dt> 
<dd>Sends an effect command type <i>parameter</i>, with value <i>value</i></dd> 
<dt><b>I</b></dt> 
<dd>(Re-)Initializes the AWE32 driver and EMU8000 chip.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sfxload/">sfxload</a>(1), gusload(1), drvmidi(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Tom Lees &lt;tom@lpsg.demon.co.uk&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
