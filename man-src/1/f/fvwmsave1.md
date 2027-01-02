---
title: "FvwmSave1(1)"
name: "fvwmsave1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmsave1/"
description: "FvwmSave – the FVWM desktop-layout saving module"
---

<p>FvwmSave – the FVWM desktop-layout saving module</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmSave is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>When called, this module will attempt to save your current desktop layout into a file called new.xinitrc. Ideally, this file will look just like .xinitrc, but in reality, you will have to edit it to get a usable configuration, so be sure to keep a backup of your old .xinitrc.</p>
<p>Your applications must supply certain hints to the X window system. Emacs, for example, does not, so FvwmSave can't get any information from it.</p>
<p>Also, FvwmSave assumes that certain command line options are globally accepted by applications, which may not be the case.</p>
 <h2>COPYRIGHTS</h2>
<p>The NoClutter program, and the concept for interfacing this module to the Window Manager, are all original work by Robert Nation</p>
<p>Copyright 1994, Robert Nation. No guarantees or warranties or anything are provided or implied in any way whatsoever. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>

 <h2>INITIALIZATION</h2>
<p>During initialization, <i>NoClutter</i> will eventually search a configuration file which describes the time-outs and actions to take. The configuration file is the same file that fvwm used during initialization.</p>
<p>If the NoClutter executable is linked to another name, ie ln -s NoClutter OtherClutter, then another module called OtherClutter can be started, with a completely different configuration than NoClutter, simply by changing the keyword NoClutter to OtherClutter. This way multiple clutter-reduction programs can be used.</p>
 <h2>INVOCATION</h2>
<p>NoClutter can be invoked by inserting the line 'Module NoClutter' in the .fvwmrc file. This can be placed on a line by itself, if NoClutter is to be spawned during fvwm's initialization, or can be bound to a menu or mouse button or keystroke to invoke it later. Fvwm will search directory specified in the ModulePath configuration option to attempt to locate NoClutter.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>NoClutter reads the same .fvwmrc file as fvwm reads when it starts up, and looks for lines similar to &quot;*NoClutter 3600 Iconify&quot;. The format of these lines is &quot;*NoClutter [time] [command]&quot;, where command is any fvwm built-in command, and time is the time in seconds between when a window looses focus and when the command is executed. At most 3 actions can be specified.</p>

 <h2>AUTHOR</h2>
<p>Robert Nation and Mr. Per Persson &lt;pp@solace.mh.se&gt; (Omnion on IRC)</p>
