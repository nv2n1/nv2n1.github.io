---
title: "FvwmIdent1(1)"
name: "fvwmident1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmident1/"
description: "FvwmIdent – the FVWM identify-window module"
---

<p>FvwmIdent – the FVWM identify-window module</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmIdent is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>The FvwmIdent module prompts the user to select a target window, if the module was not launched from within a window context in Fvwm. After that, it pops up a window with information about the window which was selected.</p>
<p>FvwmIdent reads the same .fvwmrc file as fvwm reads when it starts up, and looks for lines similar to &quot;*FvwmIdentFore green&quot;.</p>
 <h2>COPYRIGHTS</h2>
<p>The FvwmIdent program, and the concept for interfacing this module to the Window Manager, are all original work by Robert Nation and Nobutaka Suzuki.</p>
<p>Copyright 1994, Robert Nation and Nobutaka Suzuki. No guarantees or warranties or anything are provided or implied in any way whatsoever. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>

 <h2>INITIALIZATION</h2>
<p>During initialization, <i>FvwmIdent</i> will eventually search a configuration file which describes the colors and font to use. The configuration file is the same file that fvwm used during initialization.</p>
<p>If the FvwmIdent executable is linked to another name, ie ln -s FvwmIdent MoreIdentify, then another module called MoreIdentify can be started, with a completely different configuration than FvwmIdent, simply by changing the keyword FvwmIdent to MoreIdentify. This way multiple clutter-reduction programs can be used.</p>
 <h2>INVOCATION</h2>
<p>FvwmIdent can be invoked by binding the action 'Module FvwmIdent' to a menu or key-stroke in the .fvwmrc file. Fvwm will search directory specified in the ModulePath configuration option to attempt to locate FvwmIdent. Although nothing keeps you from launching FvwmIdent at start-up time, you probably don't want to.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>FvwmIdent reads the same .fvwmrc file as fvwm reads when it starts up, and looks for lines as listed below:</p>

<dl> 
<dt>*FvwmIdentFore <i>color</i></dt> 
<dd>Tells the module to use <i>color</i> instead of black for text.  </dd> 
<dt>*FvwmIdentBack <i>color</i></dt> 
<dd>Tells the module to use <i>color</i> instead of black for the window background.  </dd> 
<dt>*FvwmIdentFont <i>fontname</i></dt> 
<dd>Tells the module to use <i>fontname</i> instead of fixed for text.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Robert Nation and and Nobutaka Suzuki (nobuta-s@is.aist-nara.ac.jp).</p>
