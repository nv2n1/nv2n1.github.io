---
title: "xmismotifwmrunning(3)"
name: "xmismotifwmrunning"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmismotifwmrunning/"
description: "XmIsMotifWMRunning – A function that determines whether the window manager is running \"XmIsMotifWMRunning\""
---

<p><b>XmIsMotifWMRunning</b> – A function that determines whether the window manager is running &quot;XmIsMotifWMRunning&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmIsMotifWMRunning(
Widget shell);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmIsMotifWMRunning</b> lets a user know whether the Motif Window Manager is running on a screen that contains a specific widget hierarchy. This function first sees whether the <b>_MOTIF_WM_INFO</b> property is present on the root window of the shell's screen. If it is, its window field is used to query for the presence of the specified window as a child of root.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the shell whose screen will be tested for <b>mwm</b>'s presence.</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if MWM is running.</p>
