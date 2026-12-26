---
title: "defaultcolormapofscreen(3)"
name: "defaultcolormapofscreen"
section: "3"
letter: "d"
url: "/docs/linux/man/3-defaultcolormapofscreen/"
description: "BlackPixelOfScreen, WhitePixelOfScreen, CellsOfScreen, DefaultColormapOfScreen, DefaultDepthOfScreen, DefaultGCOfScreen, DefaultVisualOfScreen, DoesBackingStore, DoesSaveUnders, DisplayOfScreen, XScreenNumberOfScreen, EventMaskOfScreen, HeightOfScreen, HeightMMOfScreen, MaxCmapsOfScreen, MinCmapsOfScreen, PlanesOfScreen, RootWindowOfScreen, WidthOfScreen, WidthMMOfScreen – screen information functions and macros"
---

<p>BlackPixelOfScreen, WhitePixelOfScreen, CellsOfScreen, DefaultColormapOfScreen, DefaultDepthOfScreen, DefaultGCOfScreen, DefaultVisualOfScreen, DoesBackingStore, DoesSaveUnders, DisplayOfScreen, XScreenNumberOfScreen, EventMaskOfScreen, HeightOfScreen, HeightMMOfScreen, MaxCmapsOfScreen, MinCmapsOfScreen, PlanesOfScreen, RootWindowOfScreen, WidthOfScreen, WidthMMOfScreen - screen information functions and macros</p> <h2>SYNTAX</h2>
<p>unsigned long BlackPixelOfScreen(Screen *<i>screen</i>);</p>
<p>unsigned long WhitePixelOfScreen(Screen *<i>screen</i>);</p>
<p>int CellsOfScreen(Screen *<i>screen</i>);</p>
<p>Colormap DefaultColormapOfScreen(Screen *<i>screen</i>);</p>
<p>int DefaultDepthOfScreen(Screen *<i>screen</i>);</p>
<p>GC DefaultGCOfScreen(Screen *<i>screen</i>);</p>
<p>Visual *DefaultVisualOfScreen(Screen *<i>screen</i>);</p>
<p>int DoesBackingStore(Screen *<i>screen</i>);</p>
<p>Bool DoesSaveUnders(Screen *<i>screen</i>);</p>
<p>Display *DisplayOfScreen(Screen *<i>screen</i>);</p>
<p>int XScreenNumberOfScreen(Screen *<i>screen</i>);</p>
<p>long EventMaskOfScreen(Screen *<i>screen</i>);</p>
<p>int HeightOfScreen(Screen *<i>screen</i>);</p>
<p>int HeightMMOfScreen(Screen *<i>screen</i>);</p>
<p>int MaxCmapsOfScreen(Screen *<i>screen</i>);</p>
<p>int MinCmapsOfScreen(Screen *<i>screen</i>);</p>
<p>int PlanesOfScreen(Screen *<i>screen</i>);</p>
<p>Window RootWindowOfScreen(Screen *<i>screen</i>);</p>
<p>int WidthOfScreen(Screen *<i>screen</i>);</p>
<p>int WidthMMOfScreen(Screen *<i>screen</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>screen</i></dt> 
<dd>Specifies the appropriate <b>Screen</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>BlackPixelOfScreen</b> macro returns the black pixel value of the specified screen.</p>
<p>The <b>WhitePixelOfScreen</b> macro returns the white pixel value of the specified screen.</p>
<p>The <b>CellsOfScreen</b> macro returns the number of colormap cells in the default colormap of the specified screen.</p>
<p>The <b>DefaultColormapOfScreen</b> macro returns the default colormap of the specified screen.</p>
<p>The <b>DefaultDepthOfScreen</b> macro returns the default depth of the root window of the specified screen.</p>
<p>The <b>DefaultGCOfScreen</b> macro returns the default GC of the specified screen, which has the same depth as the root window of the screen.</p>
<p>The <b>DefaultVisualOfScreen</b> macro returns the default visual of the specified screen.</p>
<p>The <b>DoesBackingStore</b> macro returns <b>WhenMapped</b>, <b>NotUseful</b>, or <b>Always</b>, which indicate whether the screen supports backing stores.</p>
<p>The <b>DoesSaveUnders</b> macro returns a Boolean value indicating whether the screen supports save unders.</p>
<p>The <b>DisplayOfScreen</b> macro returns the display of the specified screen.</p>
<p>The <b>XScreenNumberOfScreen</b> function returns the screen index number of the specified screen.</p>
<p>The <b>EventMaskOfScreen</b> macro returns the root event mask of the root window for the specified screen at connection setup.</p>
<p>The <b>HeightOfScreen</b> macro returns the height of the specified screen.</p>
<p>The <b>HeightMMOfScreen</b> macro returns the height of the specified screen in millimeters.</p>
<p>The <b>MaxCmapsOfScreen</b> macro returns the maximum number of installed colormaps supported by the specified screen.</p>
<p>The <b>MinCmapsOfScreen</b> macro returns the minimum number of installed colormaps supported by the specified screen.</p>
<p>The <b>PlanesOfScreen</b> macro returns the number of planes in the root window of the specified screen.</p>
<p>The <b>RootWindowOfScreen</b> macro returns the root window of the specified screen.</p>
<p>The <b>WidthOfScreen</b> macro returns the width of the specified screen.</p>
<p>The <b>WidthMMOfScreen</b> macro returns the width of the specified screen in millimeters.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-allplanes/">AllPlanes</a></b>(3), <b><a href="/docs/linux/man/3-imagebyteorder/">ImageByteOrder</a></b>(3), <b><a href="/docs/linux/man/3-iscursorkey/">IsCursorKey</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
