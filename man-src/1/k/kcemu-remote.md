---
title: "kcemu-remote(1)"
name: "kcemu-remote"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcemu-remote/"
description: "kcemu-remote – A remote controller for the KC 85/4 Emulator"
---

<p>kcemu-remote – A remote controller for the KC 85/4 Emulator</p> <h2>SYNOPSIS</h2>
<pre><code>kcemu-remote command [param1=value1] [param2=value2] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>kcemu-remote</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p><b>kcemu-remote</b> can control an already running KCemu by sending commands. The communication is done via the X Window System and is network transparent as long as the X Window Display can be accessed.</p>
 <h2>EXAMPLE COMMANDS</h2>
<dl> 
<dt><b>emu-reset</b></dt> 
<dd>Reset the emulator.</dd> 
<dt><b>emu-power-on</b></dt> 
<dd>Power-On Reset the emulator.</dd> 
<dt><b>emu-quit</b></dt> 
<dd>Exit the emulator.</dd> 
<dt><b>kc-image-load filename=/absolute/path/to/imagefile</b></dt> 
<dd>Load a program into the emulator (if the given file is not found a filerequester will pop up).</dd> 
<dt><b>kc-image-run filename=/absolute/path/to/imagefile</b></dt> 
<dd>Just like kc-image-load but tries to start the program after it is loaded.</dd> 
<dt><b>floppy-attach filename=/absolute/path/to/diskimage</b></dt> 
<dd>The only way to change disk images for now (the user interface is not functional ;-)).</dd> 
<dt><b>keyboard-replay test=text_to_insert</b></dt> 
<dd>Send the text to the emulator.</dd>
</dl> <h2>BUGS</h2>
<p>There is no error handling and it's not possible to specify an emulator instance if more than one emulator is running.</p> <h2>SEE ALSO</h2>
<p>kcemu(1x), kctape(1), kc2tap(1), kc2wav(1), kc2img(1), kc2raw(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Torsten Paul &lt;Torsten.Paul@gmx.de&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
