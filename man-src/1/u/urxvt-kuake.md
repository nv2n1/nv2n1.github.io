---

title: "urxvt-kuake(1)"
name: "urxvt-kuake"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-kuake/"
description: "kuake – kuake-like hotkey terminal"
---

<p>kuake – kuake-like hotkey terminal</p> <h2>EXAMPLES</h2>
<pre>  urxvt -kuake-hotkey F10
  URxvt.kuake.hotkey: F10
</pre> <h2>DESCRIPTION</h2>
<p>A very primitive quake-console-like extension. It was inspired by a description of how the programs &quot;kuake&quot; and &quot;yakuake&quot; work: Whenever the user presses a global accelerator key (by default &quot;F10&quot;), the terminal will show or hide itself. Another press of the accelerator key will hide or show it again.</p>
<p>Initially, the window will not be shown when using this extension.</p>
<p>This is useful if you need a single terminal that is not using any desktop space most of the time but is quickly available at the press of a key.</p>
<p>The accelerator key is grabbed regardless of any modifiers, so this extension will actually grab a physical key just for this function.</p>
<p>If you want a quake-like animation, tell your window manager to do so (fvwm can do it).</p>
