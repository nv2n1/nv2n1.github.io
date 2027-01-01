---
title: "SbViewportRegion(3)"
name: "sbviewportregion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbviewportregion/"
description: "SbViewportRegion – class for representing a viewport"
---

<p>SbViewportRegion – class for representing a viewport</p> <h2>INHERITS FROM</h2>
<p>SbViewportRegion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbViewportRegion.h&gt;</code></pre><p>Methods from class SbViewportRegion:</p><pre><code>SbViewportRegion()
SbViewportRegion(short width, short height)
SbViewportRegion(SbVec2s winSize)
SbViewportRegion(const SbViewportRegion &amp;vpReg)
void setWindowSize(short width, short height)
void setWindowSize(SbVec2s winSize)
void setViewport(float left, float bottom, float width, float height)
void setViewport(SbVec2f origin, SbVec2f size)
void setViewportPixels(short left, short bottom, short width, short height)
void setViewportPixels(SbVec2s origin, SbVec2s size)
const SbVec2s &amp; getWindowSize() const
const SbVec2f &amp; getViewportOrigin() const
const SbVec2s &amp; getViewportOriginPixels() const
const SbVec2f &amp; getViewportSize() const
const SbVec2s &amp; getViewportSizePixels() const
float getViewportAspectRatio() const
void scaleWidth(float ratio)
void scaleHeight(float ratio)
void setPixelsPerInch(float ppi)
float getPixelsPerInch() const
float getPixelsPerPoint() const
friend int operator ==(const SbViewportRegion &amp;reg1, const SbViewportRegion &amp;reg2)</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the active viewport region in a display window. It contains the screen-space size of the window as well as the origin and size of the viewport within the window. By default, the viewport is the same as the full window. Methods allow the viewport to be set either in terms of screen-space pixels or as normalized coordinates, where (0,0) is the lower-left corner of the window and (1,1) is the upper-right corner.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbViewportRegion</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbViewportRegion</b><b>(short width, short height)</b> <br/> <br/> <b>	</b><b></b><b>SbViewportRegion</b><b>(SbVec2s winSize)</b> <br/> <br/> <b>	</b><b></b><b>SbViewportRegion</b><b>(const SbViewportRegion &amp;vpReg)</b> <br/> <br/> Constructors of various kinds.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setWindowSize</b><b>(short width, short height)</b> <br/> <br/> Changes window size to given width and height in pixels.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setWindowSize</b><b>(SbVec2s winSize)</b> <br/> <br/> Changes window size to given width and height in pixels, given as <b>SbVec2s</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewport</b><b>(float left, float bottom, float width, float height)</b> <br/> <br/> Sets viewport to given region, specified as normalized window coordinates: (0,0) is the lower-left corner, (1,1) is the upper-right.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewport</b><b>(SbVec2f origin, SbVec2f size)</b> <br/> <br/> Sets viewport to region with given origin (lower-left corner) and size, given as normalized coordinate vectors.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportPixels</b><b>(short left, short bottom, short width, short height)</b> <br/> <br/> Sets viewport to given region, specified as pixel coordinates in window: (0,0) is the lower-left corner.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportPixels</b><b>(SbVec2s origin, SbVec2s size)</b> <br/> <br/> Sets viewport to region with given origin (lower-left corner) and size, given as pixel coordinates.</p>
<p> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getWindowSize</b><b>() const</b> <br/> <br/> Returns window size in pixels.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>getViewportOrigin</b><b>() const</b> <br/> <br/> Returns viewport origin in normalized coordinates.</p>
<p> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getViewportOriginPixels</b><b>() const</b> <br/> <br/> Returns viewport origin in pixels.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>getViewportSize</b><b>() const</b> <br/> <br/> Returns viewport size in normalized coordinates.</p>
<p> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getViewportSizePixels</b><b>() const</b> <br/> <br/> Returns viewport size in pixels.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getViewportAspectRatio</b><b>() const</b> <br/> <br/> Returns aspect ratio (width/height) of viewport.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>scaleWidth</b><b>(float ratio)</b> <br/> <br/> <b>void	</b><b></b><b>scaleHeight</b><b>(float ratio)</b> <br/> <br/> Scales viewport within window to be the given ratio of its current width or height, leaving the resulting viewport centered about the same point as the current one.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPixelsPerInch</b><b>(float ppi)</b> <br/> <br/> <b>float	</b><b></b><b>getPixelsPerInch</b><b>() const</b> <br/> <br/> Sets/returns the pixel-per-inch ratio for the display device the viewport is part of. The default value is 72 (1 pixel per printer's point).</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getPixelsPerPoint</b><b>() const</b> <br/> <br/> Convenience function that returns number of pixels per printer's point.</p>
<p> <br/> <br/> <b>friend int	</b><b></b><b>operator ==</b><b>(const SbViewportRegion &amp;reg1, const SbViewportRegion &amp;reg2)</b> <br/> <br/> Equality comparison operator.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec2f, SbVec2s</b></p>
