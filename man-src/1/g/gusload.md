---
title: "gusload(1)"
name: "gusload"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gusload/"
description: "gusload – load a GUS-format patch file into the AWE32 RAM"
---

<p>gusload – load a GUS-format patch file into the AWE32 RAM</p> <h2>SYNOPSIS</h2>
<pre><code>gusload [-D devidx] [-F name] [-iv] [-b bank] [-p preset] GUSpatch</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gusload</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p><b>gusload</b> is a program that will read a GUS-format patch file, and then upload it to the Linux AWE32 driver, to be used by other AWE32 utilities, e.g. drvmidi(1).</p> <h2>OPTIONS</h2>
<p>The program follows the usual UNIX command line syntax, but doesn't support long options (options starting with two dashes `-'). Here is a summary of the options is accepts:-</p>
<dl> 
<dt><b>-F [file]</b></dt> 
<dd>Specifies device file</dd> 
<dt><b>-D [index]</b></dt> 
<dd>Sets devices index. Use -1 for autoprobe</dd> 
<dt><b>-i</b></dt> 
<dd>Resets all samples.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-p [preset]</b></dt> 
<dd>Sets the instrument number to [preset]. Defaults to values specified in the patch file.</dd> 
<dt><b>-b [bank]</b></dt> 
<dd>Sets the &quot;bank&quot; that the instruments are loaded into. Defaults to bank 0.</dd> 
<dt><b>-k [keynote]</b></dt> 
<dd>Sets the fixed keynote for the instrument. Defaults to values specified in the patch file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-sfxload/">sfxload</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Tom Lees &lt;tom@lpsg.demon.co.uk&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
