---

title: "setleds(1)"
name: "setleds"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setleds/"
description: "setleds – set the keyboard leds"
---

<p>setleds – set the keyboard leds</p> <h2>SYNOPSIS</h2>
<pre><code>setleds [-v] [-L] [-D] [-F] [{+|-}num] [{+|-}caps] [{+|-}scroll]</code></pre><h2>DESCRIPTION</h2>
<p><b>Setleds</b> reports and changes the led flag settings of a VT (namely NumLock, CapsLock and ScrollLock). Without arguments, <b>setleds</b> prints the current settings. With arguments, it sets or clears the indicated flags (and leaves the others unchanged). The settings before and after the change are reported if the -v flag is given.</p>
<p>The led flag settings are specific for each VT (and the VT corresponding to stdin is used).</p>
<p>By default (or with option -F), <b>setleds</b> will only change the VT flags (and their setting may be reflected by the keyboard leds).</p>
<p>With option -D, <b>setleds</b> will change both the VT flags and their default settings (so that a subsequent reset will not undo the change). This might be useful for people who always want to have numlock set.</p>
<p>With option -L, <b>setleds</b> will not touch the VT flags, but only change the leds. From this moment on, the leds will no longer reflect the VT flags (but display whatever is put into them). The command <b>setleds -L</b> (without further arguments) will restore the situation in which the leds reflect the VT flags.</p>
<p>One might use <b>setleds</b> in /etc/rc to define the initial and default state of NumLock, e.g. by <br/> <br/> INITTY=/dev/tty[1-8] <br/> for tty in $INITTY; do <br/> <br/> setleds -D +num &lt; $tty <br/> <br/> done <br/>
</p> <h2>OPTIONS</h2>
<dl> 
<dt>-num +num</dt> 
<dd>Clear or set NumLock. (At present, the NumLock setting influences the interpretation of keypad keys. Pressing the NumLock key complements the NumLock setting.)</dd> 
<dt>-caps +caps</dt> 
<dd>Clear or set CapsLock. (At present, the CapsLock setting complements the Shift key when applied to letters. Pressing the CapsLock key complements the CapsLock setting.)</dd> 
<dt>-scroll +scroll</dt> 
<dd>Clear or set ScrollLock. (At present, pressing the ScrollLock key (or ^S/^Q) stops/starts console output.)</dd>
</dl> <h2>BUGS</h2>
<p>In keyboard application mode the NumLock key does not influence the NumLock flag setting.</p> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1)</p>
