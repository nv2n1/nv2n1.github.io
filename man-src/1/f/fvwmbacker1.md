---
title: "FvwmBacker1(1)"
name: "fvwmbacker1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmbacker1/"
description: "FvwmBacker – the FVWM background changer module"
---

<p>FvwmBacker – the FVWM background changer module</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmBacker is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>The FvwmBacker module provides functionality to change the background when changing desktops. Any command can be executed to change the backgrounds. The commands used to change the backgrounds must exit after changing the root window, (i.e. 'xv -root zzz.gif' does not, without the -quit option) otherwise FvwmBacker will hang.</p>
 <h2>COPYRIGHTS</h2>
<p>The FvwmBacker module is the original work of Mike Finger.</p>
<p>Copyright 1994, Mike Finger. The author makes no guarantees or warranties of any kind about the use of this module. Use this modules at your own risk. You may freely use this module or any portion of it for any purpose as long as the copyright is kept intact.</p>
 <h2>INITIALIZATION</h2>
<p>During initialization, <i>FvwmBacker</i> will scan the same configuration file that FVWM used during startup to find the options that pertain to it. These options are discussed in a later section.</p>
 <h2>INVOCATION</h2>
<p>FvwmBacker can be invoked by fvwm during initialization by inserting the line 'Module FvwmBacker' in the .fvwmrc file.</p>
<p>FvwmBacker must reside in a directory that is listed in the ModulePath option of FVWM for it to be executed by FVWM.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>The follow option is the only only support at present</p>

<dl> 
<dt>*FvwmWinListDesk <i>DeskNumber command</i></dt> 
<dd>Specifies the <i>command</i> to execute when the specified <i>DeskNumber</i> becomes active. <p>If the command begins with <i>-solid</i> FvwmBacker uses the next argument as a color in the X database and sets the background to that color without generating a system call to xsetroot. Only single word color names may be used.</p>  </dd>
</dl> <h2>SAMPLE CONFIGURATION</h2>
<p>The following are excepts from a .fvwmrc file which describe FvwmBacker initialization commands:</p>

<pre>####
# Set Up Backgrounds for different desktops.
####
*FvwmBackerDesk 0 -solid steelblue
*FvwmBackerDesk 1 -solid midnightblue
*FvwmBackerDesk 2 -solid yellow
*FvwmBackerDesk 3 xpmroot /usr/include/X11/pixmaps/background2.xpm

</pre>
 <h2>AUTHOR</h2>
<p>Mike Finger (mfinger@mermaid.micro.umn.edu) <br/> (Mike_Finger@atk.com) <br/> (doodman on IRC, check the #linux channel)</p> <h2>Modified by</h2>
<p>Andrew Davison (davison@cs.monash.edu.au)</p>
