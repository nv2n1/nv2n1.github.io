---
title: "Arrange(1)"
name: "arrange"
section: "1"
letter: "a"
url: "/docs/linux/man/1-arrange/"
description: "Arrange – AfterStep module for arranging windows in a tiling or cascading order"
---

<p><b>Arrange</b> - AfterStep module for arranging windows in a tiling or cascading order</p>

  <h2>DESCRIPTION</h2>
<p>Arrange was developed to replace Tile and Cascade which were present in AfterStep 1.8 and stopped working with the introduction of AfterStep 2.0. Like Tile and Cascade Arrange can be used to tile or cascade windows subject to certain constraints.</p>
<p>By default Arrange will cascade windows located on the current screen.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-a</dt> 
<dd> <p>Causes all window styles to be affected, even ones with the WindowListSkip style.</p>  </dd> 
<dt>-alldesks</dt> 
<dd> <p>Causes windows on all desks to be effected.</p>  </dd> 
<dt>-desk</dt> 
<dd> <p>Causes all windows on the desk to be cascaded instead of the current screen only.</p>  </dd> 
<dt>-H</dt> 
<dd> <p>Causes windows to be tiled horizontaly. This will only have an effect if -tile is passed.</p>  </dd> 
<dt>-incx arg</dt> 
<dd> <p>Specifies a horizontal increment which is successively added to arranged windows. arg is a percentage of screen width, or pixel value if a p is suffixed. Default is 20p.</p>  </dd> 
<dt>-incy arg</dt> 
<dd> <p>Specifies a vertical increment which is successively added to arranged windows. arg is a percentage of screen height, or pixel value if a p is suffixed. Default is 20p.</p>  </dd> 
<dt>-m</dt> 
<dd> <p>Causes maximized windows to also be affected (implied by -all).</p>  </dd> 
<dt>-mn arg</dt> 
<dd> <p>Tiles up to arg windows in tile direction. If more windows exist, a new direction row or column is created (in effect, a matrix is created).</p>  </dd> 
<dt>-noraise</dt> 
<dd> <p>Inhibits window raising, leaving the depth ordering intact.</p>  </dd> 
<dt>-nostretch</dt> 
<dd> <p>Inhibits window expansion when using the -resize option. Win- dows will only shrink to fit the maximal width and height (if given).</p>  </dd> 
<dt>-pattern arg</dt> 
<dd> <p>Only arrange windows matching the supplied pattern.</p>  </dd> 
<dt>-r</dt> 
<dd> <p>Reverses the window sequence.</p>  </dd> 
<dt>-resize</dt> 
<dd> <p>Forces all windows to resize to the constrained width and height (if given).</p>  </dd> 
<dt>-s</dt> 
<dd> <p>Causes sticky windows to also be affected (implied by -all).</p>  </dd> 
<dt>-t</dt> 
<dd> <p>Causes transient windows to also be affected (implied by -all).</p>  </dd> 
<dt>-tile</dt> 
<dd> <p>Causes windows to be tiled not cascaded.</p>  </dd> 
<dt>-u</dt> 
<dd> <p>Causes untitled windows to also be affected (implied by -all).</p>   </dd>
</dl> <h2>INVOCATION</h2>
<p>Arrange can be invoked from the autoexec file or by binding the action &quot;Module Arrange [args]&quot; to a key-stroke in a feel file.</p>
 <h2>CONFIGURATION OPTIONS</h2>
<p>Command-line arguments passed to Arrange are described in the OPTIONS section.</p>
<p>Up to four numbers can be placed on the command line that are not switches. The first pair specify an x and y offset to start the first window (default is 0, 0). The second pair specify an absolute coordi- nate reference denoting the lower right bounding box for tiling. If any number is suffixed with the letter p, then it is taken to be a pixel value, otherwise it is interpreted as a screen percentage. Specifying zero for any parameter is equivalent to not specifying it.</p>

<p>This invocation will horizontally tile windows with a bounding box which starts at 10 by 10 percent into and down the screen and ends at 90 by 90 percent into and down the screen.</p>
<p>Arrange 10 10 90 90 -tile -H</p>

<p>It is probably not a good idea to delete windows while windows are being arranged.</p>
