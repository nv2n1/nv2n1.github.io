---
title: "Tk::tixWm(3)"
name: "tk-tixwm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tixwm/"
description: "Tk::tixWm – Tix's addition to the standard TK wm command."
---

<p>Tk::tixWm – Tix's addition to the standard TK wm command.</p> <h2>SYNOPSIS</h2>
<p>$widget-&gt;wmCapture</p><p>$widget-&gt;wmRelease</p><h2>DESCRIPTION</h2>
<p>The <b>wmCapture</b> and the <b>wmRelease</b> methods change the toplevel attribute of Tk widgets.</p> <h2>METHODS</h2>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>wmCapture</b></dt> 
<dd>Converts the toplevel window specified by <i>$widget</i><i></i> into a non-toplevel widget. Normally this command is called to convert a Toplevel widget into a Frame widget. The newly-converted frame widget is un-mapped from the screen. To make it appear inside its parent, you must call a geometry manager (e.g. grid or pack) explicitly.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>wmRelease</b></dt> 
<dd>Makes the non-toplevel window specified by <i>$widget</i><i></i> into a toplevel widget. Normally this command is called to convert a Frame widget into a Toplevel widget, but it can also be used on any non-toplevel widget (e.g, label). The newly-converted toplevel window is in a <b>withdrawn</b> state. To make it appear on the screen, you must call <b>deiconify</b> after calling <b>wmRelease</b>. <p>Any data associated with <i>$widget</i><i></i> via <b>wm</b> methods (icon, protocol, command etc.) are released, and must be re-established if window is later re-captured.</p> </dd>
</dl> <h2>BUGS</h2>
<p><b>wmCapture</b> does not exist in the Win32 window manager code.</p>
<p>How these methods interact with perl/Tk's class hierarchy is not yet clear. In particular a <b>wmRelease</b>d window will not automatically ``<i>inherit</i>'' the <b>Tk::Wm</b> methods, however a <b>wmCapture</b>d window still will. (A <b>release</b>d <b>Label</b> might make a good candidate for an <b>Icon</b>.)</p> <h2>AUTHORS</h2>
<p>Ioi Kim Lam - ioi@graphics.cis.upenn.edu wrote original Tix version. Updated for tk8.0, Win32 and perl by Nick Ing-Simmons.</p> <h2>SEE ALSO</h2>
<p>Tk::Wm Tk::Mwm Tk::Frame Tk::Toplevel</p> <h2>KEYWORDS</h2>
<p>window manager, wm, TIX</p>
