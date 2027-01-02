---
title: "FvwmWinList1(1)"
name: "fvwmwinlist1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmwinlist1/"
description: "FvwmWinList – the FVWM window list module"
---

<p>FvwmWinList – the FVWM window list module</p> <h2>SYNOPSIS</h2>
<pre><code>FvwmWinList is spawned by fvwm, so no command line invocation will work.</code></pre><h2>DESCRIPTION</h2>
<p>The FvwmWinList module provides a widow list made up of buttons, each corresponding to a window that FVWM is managing. Clicking on the buttons with any of the three mouse buttons will either do a default action or can be user configured. Like the other modules, FvwmWinList only works when fvwm is used as the window manager.</p>
 <h2>COPYRIGHTS</h2>
<p>The FvwmWinList module is the original work of Mike Finger.</p>
<p>Copyright 1994, Mike Finger. The author makes no guarantees or warranties of any kind about the use of this module. Use this modules at your own risk. You may freely use this module or any portion of it for any purpose as long as the copyright is kept intact.</p>
 <h2>INITIALIZATION</h2>
<p>During initialization, <i>FvwmWinList</i> will scan the same configuration file that FVWM used during startup to find the options that pertain to it. These options are discussed in a later section.</p>
 <h2>INVOCATION</h2>
<p>FvwmWinList can be invoked by fvwm during initialization by inserting the line 'Module FvwmWinList' in the .fvwmrc file.</p>
<p>FvwmWinList can also be bound to a keystroke, mouse button, or menu option to be invoked later, in this case using 'Transient' as an argument will cause FvwmWinList to resemble the built in window list.</p>
<p>FvwmWinList must reside in a directory that is listed in the ModulePath option of FVWM for it to be executed by FVWM.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>The following options can be placed in the .fvwmrc file</p>

<dl> 
<dt>*FvwmWinListGeometry <i>{+-}&lt;X&gt;x{+-}&lt;Y&gt;</i></dt> 
<dd>Specifies the location and gravity of the FvwmWinList window. At the current time, size is not supported and FvwmWinList will resize itself as buttons are added. If the NoAnchor option is not specified then the windows gravity corner will be anchored, and the window will grow in the opposite direction. (i.e. If the geometry is specified -5-5, that is SoutEastGravity. This will cause the window to draw up and to the left as windows are added)  </dd> 
<dt>*FvwmWinListFont <i>font</i></dt> 
<dd>Specifies the font to be used for labeling the buttons.  </dd> 
<dt>*FvwmWinListFore <i>color</i></dt> 
<dd>Specifies the color to use for the button names.  </dd> 
<dt>*FvwmWinListBack <i>color</i></dt> 
<dd>Specifies the color for the buttons.  </dd> 
<dt>*FvwmWinListUseSkipList</dt> 
<dd>Tells FvwmWinList to not show the windows that are listed on a WindowListSkip line if the configuration file.  </dd> 
<dt>*FvwmWinListNoAnchor</dt> 
<dd>By default, FvwmWinList will anchor the gravity corner so the window will grow in the opposite direction. This undoes that option.  </dd> 
<dt>*FvwmWinListUseIconNames</dt> 
<dd>Tells FvwmWinList to use the icon name of the window instead of the full window name. This is useful to keep the width of the window small.  </dd> 
<dt>*FvwmWinListAction <i>action response[,reponse...]</i></dt> 
<dd>Tells FvwmWinList to do <i>response</i> when <i>action</i> is done. The currently supported <i>action</i>s are: Click1, Click2, Click3. The currently supported <i>response</i>s are any fvwm built-in commands, including modules and functions.  </dd>
</dl> <h2>SAMPLE CONFIGURATION</h2>
<p>The following are excepts from a .fvwmrc file which describe FvwmWinList initialization commands:</p>

<pre>########
# Pop up the window list in tranient mode on button 3 press &amp; hold
Mouse 3   R   A   Module &quot;FvwmWinList&quot; FvwmWinList Transient
########################## Window-Lister ###############################
*FvwmWinListBack DarkOliveGreen
*FvwmWinListFore PaleGoldenRod
*FvwmWinListFont -*-new century schoolbook-bold-r-*-*-*-120-*-*-*-*-*-*
*FvwmWinListAction Click1 Iconify -1,Raise
*FvwmWinListAction Click2 Iconify
*FvwmWinListAction Click3 Module &quot;FvwmIdent&quot; FvwmIdent
*FvwmWinListUseSkipList
*FvwmWinListUseIconNames
*FvwmWinListGeometry -50-85
# I like it achored
#*FvwmWinListNoAnchor

</pre>
 <h2>AUTHOR</h2>
<p>Mike Finger (mfinger@mermaid.micro.umn.edu) <br/> (Mike_Finger@atk.com) <br/> (doodman on IRC, check the #linux channel)</p>
