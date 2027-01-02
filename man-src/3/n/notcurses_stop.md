---
title: "notcurses_stop(3)"
name: "notcurses_stop"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_stop/"
description: "notcurses_stop – free up resources and restore initial terminal state"
---

<p>notcurses_stop – free up resources and restore initial terminal state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
int notcurses_stop(struct notcurses* nc);</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses_stop</b> frees up any resources associated with the <b>struct notcurses</b> provided as <b>nc</b>, and attempts to restore the terminal to its state prior to calling <b>notcurses_init(3)</b>. It also unregisters any signal handlers put into place by <b>notcurses_init(3)</b>. <b>nc</b> must not be used following the call, and all references to ncplanes, cells, etc. are invalidated.</p>
<p>Once the terminal has been reset, a summary of runtime and performance is printed, unless <b>NCOPTION_SUPPRESS_BANNERS</b> was provided to <b>notcurses_init(3)</b>.</p>
<p>The first step taken by <b>notcurses_stop</b> is a call to the internal function <b>notcurses_stop_minimal</b>. This is the same function called by the fatal signal handlers installed in the absence of <b>NCOPTION_NO_QUIT_SIGHANDLERS</b>. This function:</p>
<dl> 
<dt>•</dt> 
<dd>Disables the Notcurses signal handlers</dd> 
<dt>•</dt> 
<dd>Emits the <b>op</b> terminfo capability, if supported</dd> 
<dt>•</dt> 
<dd>Emits the <b>sgr0</b> terminfo capability, if supported</dd> 
<dt>•</dt> 
<dd>Emits the <b>oc</b> terminfo capability, if supported</dd> 
<dt>•</dt> 
<dd>Emits the <b>rmcup</b> terminfo capability, if supported (and if <b>NCOPTION_NO_ALTERNATE_SCREEN</b> was not provided).</dd> 
<dt>•</dt> 
<dd>Emits the <b>cnorm</b> terminfo capability, if supported</dd>
</dl>
<p>Respectively, these restore the default colorpair to its original value (<b>op</b>), turn off all text attributes (<b>sgr0</b>), restore the default palette (<b>oc</b>), exit the alternate screen (<b>rmcup</b>), and restore the cursor to its default appearance (<b>cnorm</b>).</p>
<p>It is legal to pass <b>NULL</b> to <b>notcurses_stop</b>. This is a no-op.</p> <h2>NOTES</h2>
<p>Behavior is undefined if other threads are working with <b>nc</b> when or after this function is called. It is unlikely to be good.</p> <h2>RETURN VALUES</h2>
<p>On success, 0 is returned. Otherwise, a negative value is returned.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_init(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
