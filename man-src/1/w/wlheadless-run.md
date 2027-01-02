---
title: "wlheadless-run(1)"
name: "wlheadless-run"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wlheadless-run/"
description: "wlheadless-run – Run a Wayland client on a dedicated headless Wayland compositor."
---

<p>wlheadless-run – Run a Wayland client on a dedicated headless Wayland compositor.</p> <h2>SYNOPSIS</h2>
<pre><code>wlheadless-run [-c compositor ] [compositor option ...] -- client [client options ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>wlheadless-run</i> is used to spawn a given Wayland client on a dedicated Wayland compositor running headless.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c COMPOSITOR</b></dt> 
<dd>Use the compositor class implementation. Currently supported compositor classes are <i>weston</i>, <i>kwin</i>, <i>mutter</i>, <i>gnome-kiosk</i>, <i>cage</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>wlheadless.conf</i></dt> 

</dl>
<p>Sets the default compositor to use.</p>
<p>The file is searched in <b>wlheadless</b> directory relative to the paths specified in the standard environment variables <b>XDG_DATA_HOME</b> and <b>XDG_DATA_DIRS</b>.</p>
<p>[DEFAULT] <br/> Compositor = weston</p> <h2>SEE ALSO</h2>
<p><i>weston</i>(1), <i>cage</i>(1), <i><a href="/docs/linux/man/1-mutter/">mutter</a></i>(1)</p>
