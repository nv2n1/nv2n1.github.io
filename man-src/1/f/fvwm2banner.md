---
title: "Fvwm2Banner(1)"
name: "fvwm2banner"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2banner/"
description: "FvwmBanner – the Fvwm Banner module"
---

<p>FvwmBanner – the Fvwm Banner module</p> <h2>SYNOPSIS</h2>
<p>Module FvwmBanner</p><p>FvwmBanner can only be invoked by fvwm. Command line invocation of the FvwmBanner module will not work.</p><h2>DESCRIPTION</h2>
<p>FvwmBanner displays an Fvwm Logo in the center of the screen for 3 seconds.</p>
 <h2>COPYRIGHTS</h2>
<p>None.</p>
 <h2>INITIALIZATION</h2>
<p>Nothing interesting.</p>
 <h2>INVOCATION</h2>
<p>FvwmBanner can be invoked by the command 'Module FvwmBanner'. This can be bound to a menu or key-stroke in the .fvwm2rc file, but more likely you would do this in the StartFunction or InitFunction, for example:</p>
<pre>AddToFunc InitFunction &quot;I&quot; Module FvwmBanner
</pre>
<p>You can also give it an optional file parameter, like 'FvwmBanner doomface.xpm' or specify an alternate default pixmap via configuration options (see &quot;*FvwmBanner: Pixmap&quot; below). Fvwm will search the ImagePath to find the image, or you can use the full path to the image.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>*FvwmBanner: NoDecor</dt> 
<dd>Tells FvwmBanner to create a window that Fvwm will not manage and not decorate.  </dd> 
<dt>*FvwmBanner: Pixmap <i>file</i></dt> 
<dd>Tells FvwmBanner to display <i>file</i> instead of the built in pixmap.  </dd> 
<dt>*FvwmBanner: Timeout <i>sec</i></dt> 
<dd>Tells FvwmBanner to display for <i>sec</i> seconds instead of default of 3 seconds.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Robert Nation</p>
