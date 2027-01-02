---
title: "FvwmPager1(1)"
name: "fvwmpager1"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwmpager1/"
description: "FvwmPager – the FVWM Pager module"
---

<p>FvwmPager – the FVWM Pager module</p> <h2>SYNOPSIS</h2>
<p>FvwmPager is spawned by fvwm, so no command line invocation will work. From within the .fvwmrc file, FvwmPager is spawned as follows:</p><pre><code>Module FvwmPager 0 3</code></pre><p>or from within an fvwm pop-up menu:</p><pre><code>Popup "Module-Popup"
	Title	"Modules"
	Module	"GoodStuff"	GoodStuff
	Module	"NoClutter"	FvwmClean
	Module	"FvwmIdentify"	FvwmIdent
	Module  "Banner"        FvwmBanner
	Module	"Debug"		FvwmDebug
	Module  "SaveDesktop"   FvwmSave
	Module  "Pager"         FvwmPager 0 3
EndPopup</code></pre><p>where "0" is the first desktop to show, and "3" is the last.</p><h2>DESCRIPTION</h2>
<p>The FvwmPager module shows a miniature view of the Fvwm desktops which are specified in the command line. This is a useful reminder of where your active windows are. Windows in the pager are shown in the same color as their fvwm decorations.</p>
<p>The pager can be used to change your viewport into the current desktop, to change desktops, or to move windows around.</p>
<p>Pressing mouse button 1 in the pager will cause you viewport to change to the selected page of the selected desk. If you click with button 1 in the desk-label area, you will switch desks but not pages within the desk.</p>
<p>Dragging mouse button 2 on a miniature view of a window will cause that window to be move to the location where you release the mouse button, but your viewport will not change. If you drag the window out of the pager and onto your desktop, a full size image of the window will appear for you to place. There is no way to pick up a full size image of the window and move it into the pager, however. Since some mice do not have button 2, I have made provisions to drag windows in the pager by using pressing modifier-1 (usually Alt) and dragging with button 3.</p>
<p>Clicking mouse button 3 on a location within the current desktop will cause the viewport to move to the selected location, but will not align the viewport to a page boundary. Dragging button 3 will cause the viewport to move as you drag. Button 3 operations are limited to the current desktop only.</p>
<p>When iconified, the pager will work as a fully functional current page only pager. Windows and viewports can be moved within the icon of the pager. Users will want to make sure that they have no lines similar to</p>
<pre>Icon &quot;Fvwm Pager&quot; whatever

</pre><p>in their .fvwmrc files.</p>
 <h2>COPYRIGHTS</h2>
<p>The FvwmClean program, and the concept for interfacing this module to the Window Manager, are all original work by Robert Nation.</p>
<p>Copyright 1994, Robert Nation. No guarantees or warranties or anything are provided or implied in any way whatsoever. Use this program at your own risk. Permission to use this program for any purpose is given, as long as the copyright is kept intact.</p>

 <h2>INITIALIZATION</h2>
<p>During initialization, <i>FvwmPager</i> will eventually search a configuration file which describes the time-outs and actions to take. The configuration file is the same file that fvwm used during initialization.</p>
<p>If the FvwmPager executable is linked to another name, ie ln -s FvwmPager OtherPager, then another module called OtherPager can be started, with a completely different configuration than FvwmPager, simply by changing the keyword FvwmPager to OtherPager. This way multiple pager programs can be used.</p>
 <h2>KEYBOARD FOCUS CONTROL</h2>
<p>You can direct the keyboard focus to any window on the current desktop by clicking with button 2 on its image in the pager. The window does not need to be visible, but it does need to be on the current page.</p>
 <h2>INVOCATION</h2>
<p>The invocation method was shown in the synopsis section</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>FvwmPager reads the same .fvwmrc file as fvwm reads when it starts up, and looks for certain configuration options:</p>

<dl> 
<dt>*FvwmPagerGeometry <i>geometry</i></dt> 
<dd>Completely or partially specifies the pager windows location and geometry, in standard X11 notation. In order to maintain an undistorted aspect ratio, you might want to leave out either the width or height dimension of the geometry specification  </dd> 
<dt>*FvwmPagerRows <i>rows</i></dt> 
<dd>Tells fvwm how many rows of desks to use when laying out the pager window.  </dd> 
<dt>*FvwmPagerColumns <i>columns</i></dt> 
<dd>Tells fvwm how many columnss of desks to use when laying out the pager window.  </dd> 
<dt>*FvwmPagerIconGeometry <i>geometry</i></dt> 
<dd>Specifies a size (optional) and location (optional) for the pager's icon window. Since there is no easy way for FvwmPager to determine the height of the icon's label, you will have to make an allowance for the icon label height when using negative y-coordinates in the icon location specification (used to specify a location relative to the bottom instead of the top of the screen).  </dd> 
<dt>*FvwmPagerStartIconic</dt> 
<dd>Causes the pager to start iconified.  </dd> 
<dt>*FvwmPagerFont <i>font-name</i></dt> 
<dd>Specified a font to use to label the desktops. If <i>font_name</i> is &quot;none&quot; then no desktop labels will be displayed.  </dd> 
<dt>*FvwmPagerSmallFont <i>font-name</i></dt> 
<dd>Specified a font to use to label the window names in the pager. If not specified, the window labels will be omitted. Window labels seem to be fairly useless for desktop scales of 32 or greater.  </dd> 
<dt>*FvwmPagerFore <i>color</i></dt> 
<dd>Specifies the color to use to write the desktop labels, and to draw the page-grid lines.  </dd> 
<dt>*FvwmPagerBack <i>color</i></dt> 
<dd>Specifies the background color for the window.  </dd> 
<dt>*FvwmPagerHilight <i>color</i></dt> 
<dd>The active page and desk label will be highlighted by using this background pattern instead of the normal background.  </dd> 
<dt>*FvwmPagerLabel <i>desk label</i></dt> 
<dd>Assigns the text <i>label</i> to desk <i>desk</i> in the pager window. Useful for assigning symbolic names to desktops, ie <pre>*FvwmPagerLabel 1 Mail
*FvwmPagerLabel 2 Maker
*FvwmPagerLabel 2 Matlab

    </pre>  </dd> 
<dt>DeskTopScale <i>number</i></dt> 
<dd>If the geometry is not specified, then a desktop reduction factor is used to calculate the pager's size. Things in the pager window are shown at 1/<i>number</i> of the actual size.   </dd>
</dl> <h2>AUTHOR</h2>
<p>Robert Nation</p>
