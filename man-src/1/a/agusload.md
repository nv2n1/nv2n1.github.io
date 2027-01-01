---
title: "agusload(1)"
name: "agusload"
section: "1"
letter: "a"
url: "/docs/linux/man/1-agusload/"
description: "agusload – load a GUS-format patch file into the AWE32 RAM"
---

<p>agusload – load a GUS-format patch file into the AWE32 RAM</p> <h2>SYNOPSIS</h2>
<pre><code>agusload [- [-b bank] [-p preset] GUSpatch</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>agusload</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p><b>gusload</b> is a program that will read a GUS-format patch file, and then upload it to the Linux AWE32 driver, to be used by other AWE32 utilities, e.g. drvmidi(1).</p> <h2>OPTIONS</h2>
<p>The program follows the usual UNIX command line syntax, but doesn't support long options (options starting with two dashes `-'). Here is a summary of the options is accepts:-</p>
<dl> 
<dt><b>-D [file]</b></dt> 
<dd>Specifies hwdep device name</dd> 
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
<p><a href="/docs/linux/man/1-asfxload/">asfxload</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dmitry Eremin-Solenikov &lt;dbaryshkov@gmail.com&gt;, for the Debian GNU/Linux system.</p>
<p>The AWE32 driver and utilities were written by Takashi Iwai &lt;iwai@dragon.mm.t.u-tokyo.ac.jp&gt;.</p>
