---

title: "urxvt-extensions(1)"
name: "urxvt-extensions"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-extensions/"
description: "urxvt-extensions – briefly list urxvt perl extensions"
---

<p>urxvt-extensions – briefly list urxvt perl extensions</p> <h2>SYNOPSIS</h2>
<pre><code>   urxvt -pe extension-name</code></pre><h2>DESCRIPTION</h2>
<p>This manpage briefly lists the rxvt-unicode extensions available in this version of rxvt-unicode. For information on how to write urxvt extensions, see the urxvt-extensions manpage.</p>
<p>Extensions that use resources for configuration are loaded automatically when their resources are specified as command-line switches. Any extension can be loaded explicitly with the &quot;-pe&quot; switch.</p> <h2>EXTENSION LIST</h2>
<p>background - manage terminal background</p>
<p>bell-command - execute a command when the bell rings</p>
<p>block-graphics-to-ascii - map block graphics to ascii characters</p>
<p>clickthrough - make window &quot;transparent&quot; with respect to input events</p>
<p>clipboard-osc - implement the clipboard operating system command sequence</p>
<p>confirm-paste - ask for confirmation before pasting control characters</p>
<p>digital-clock - display a digital clock overlay</p>
<p>eval - evaluate arbitrary perl code using actions</p>
<p>example-refresh-hooks - example of how to use refresh hooks</p>
<p>keysym-list - implement the &quot;list&quot; keysym expansion.</p>
<p>kuake - kuake-like hotkey terminal</p>
<p>matcher - match strings in terminal output and change their rendition</p>
<p>option-popup - option menu</p>
<p>overlay-osc - implement OSC to manage overlays</p>
<p>readline - improve readline editing</p>
<p>remote-clipboard - manage a shared and possibly remote clipboard</p>
<p>searchable-scrollback - incremental scrollback search</p>
<p>selection - more intelligent selection</p>
<p>selection-autotransform - automatically transform select text</p>
<p>selection-pastebin - automatic pastebin upload</p>
<p>selection-popup - selection management pop-up</p>
<p>selection-to-clipboard - copy the selection to the clipboard each time a selection is made</p>
<p>tabbed - tabbed interface to urxvt</p>
<p>xim-onthespot - implement XIM &quot;on-the-spot&quot; behaviour</p>
<p>font-size - interactive font size setter</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-urxvt/">urxvt</a></b>(1), <b><a href="/docs/linux/man/3-urxvtperl/">urxvtperl</a></b>(3)</p>
