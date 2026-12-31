---

title: "urxvt-tabbed(1)"
name: "urxvt-tabbed"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-tabbed/"
description: "tabbed – tabbed interface to urxvt"
---

<p>tabbed – tabbed interface to urxvt</p> <h2>DESCRIPTION</h2>
<p>This transforms the terminal into a tabbar with additional terminals, that is, it implements what is commonly referred to as &quot;tabbed terminal&quot;. The topmost line displays a &quot;[NEW]&quot; button, which, when clicked, will add a new tab, followed by one button per tab.</p>
<p>Clicking a button will activate that tab. Pressing <b>Shift-Left</b> and <b>Shift-Right</b> will switch to the tab left or right of the current one, while <b>Shift-Down</b> creates a new tab. Pressing <b>Ctrl-Left</b> and <b>Ctrl-Right</b> will renumber the current tab by moving it to the left or to the right.</p>
<p>The tabbar itself can be configured similarly to a normal terminal, but with a resource class of &quot;URxvt.tabbed&quot;. In addition, it supports the following four resources (shown with defaults):</p>

<pre>   URxvt.tabbed.tabbar-fg: &lt;colour-index, default 3&gt;
   URxvt.tabbed.tabbar-bg: &lt;colour-index, default 0&gt;
   URxvt.tabbed.tab-fg:    &lt;colour-index, default 0&gt;
   URxvt.tabbed.tab-bg:    &lt;colour-index, default 1&gt;
</pre>
<p>See <i>COLOR AND GRAPHICS</i> in the <b><a href="/docs/linux/man/1-urxvt/">urxvt</a></b>(1) manpage for valid indices.</p>
