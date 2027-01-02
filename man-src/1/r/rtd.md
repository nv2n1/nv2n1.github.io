---
title: "rtd(1)"
name: "rtd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtd/"
description: "rtd – real-time image display application"
---

<p>rtd – real-time image display application</p>
 <h2>SYNOPSIS</h2>
<pre><code>rtd options filename</code></pre><h2>DESCRIPTION</h2>
<p>The rtd application is used to display FITS images in real-time. The application is based on &quot;rtdimage&quot;, a Tk image extension for displaying FITS images.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-file name</b></dt> 
<dd>&quot;name&quot; specifies a FITS format file to load and display.</dd> 
<dt><b>-subsample bool</b></dt> 
<dd>If bool is true, subsampling is used when shrinking the image, i.e.: if the image is shrunk by 1/3, only every third pixel is displayed. Otherwise, the maximum value is taken from the group of pixels.</dd> 
<dt><b>-sampmethod n</b> (experimental)</dt> 
<dd>If option 'subsample' is false, the following methods can be used for displaying a shrunk image (i.e. an image with a scale factor &lt; 1):</dd>
</dl>
<dl> 
<dt>0</dt> 
<dd>max value of all pixels in a NxN box (default)</dd> 
<dt>1</dt> 
<dd>min value of all pixels in a NxN box</dd> 
<dt>2</dt> 
<dd>mean value of all pixels in a NxN box</dd> 
<dt>3</dt> 
<dd>median value of all pixels in a NxN box</dd> 
<dt>4</dt> 
<dd>max value of pixels on a diagonal cross in a NxN box</dd> 
<dt>5</dt> 
<dd>min value of pixels on a diagonal cross in a NxN box</dd> 
<dt>6</dt> 
<dd>mean value of pixels on a diagonal cross in a NxN box</dd> 
<dt>7</dt> 
<dd>median value of pixels on a diagonal cross in a NxN box</dd> 
<dt>8</dt> 
<dd>median value of pixels in a chess-board like box</dd> 
<dt>9</dt> 
<dd>median value of a 3x3 box</dd>
</dl>
<dl> 
<dt><b>-usexshm bool</b></dt> 
<dd>If bool is true (default), attempt to use X shared memory for the image display, if available. This improves performance considerably, but is only available when working on the system console.  </dd> 
<dt><b>-usexsync bool</b></dt> 
<dd>If true, try to use X synchronisation.  </dd> 
<dt><b>-verbose bool</b></dt> 
<dd>If bool is true, diagnostic messages are printed out to show what is going on internally (for debugging use).  </dd> 
<dt><b>-default_cmap</b></dt> 
<dd>This option sets the default colormap file to use when starting up. Only the root of the filename should be specified for this option, for example: &quot;ramp&quot; for a grey level colormap. For a list of available colormap files, see the colormaps directory in the rtd release.  </dd> 
<dt><b>-min_colors n</b></dt> 
 
<dt><b>-max_colors n</b></dt> 
<dd>Specify the min and max number of colors to allocate before using a private colormap.  </dd> 
<dt><b>-default_itt</b></dt> 
<dd>This option is similar to -default_cmap, except it sets the default ITT (intensity transfer table) file to use at startup. ITT files are also stored in the colormaps directory.  </dd> 
<dt><b>-xscale xs</b></dt> 
 
<dt><b>-yscale ys</b></dt> 
<dd>Set the default scaling factors (default: 1).  </dd> 
<dt><b>-camera name</b></dt> 
<dd>Set the camera name for real-time image events: default: taken from the RTD_CAMERA environment variable, if set, otherwise set to RTDSIMULATOR, for simulation test mode.  </dd> 
<dt><b>-zoom_factor number</b></dt> 
<dd>Set the scale factor for the zoom window (default 5 x the original image).  </dd> 
<dt><b>-colorramp_height h</b></dt> 
<dd>Set the height of the colorramp subwindow (default: 20).  </dd> 
<dt><b>-with_zoom_window bool</b></dt> 
<dd>If bool is true (default), add a zoom window.  </dd> 
<dt><b>-with_pan_window bool</b></dt> 
<dd>If bool is true (default), add a panning window.  </dd> 
<dt><b>-dozoom bool</b></dt> 
<dd>If true, turn on zoom window.  </dd> 
<dt><b>-disp_image_icon bool</b></dt> 
<dd>If true, display a copy (view) of the image as an icon.  </dd> 
<dt><b>-drag_scroll bool</b></dt> 
<dd>If true, set bindings to scroll with the middle mouse button.  </dd> 
<dt><b>-scrollbars bool</b></dt> 
<dd>If true, display scrollbars to scroll the image.  </dd> 
<dt><b>-port port</b></dt> 
<dd>Default port for remote connections (0 means system chooses a <br/> port).  </dd> 
<dt><b>-debug bool</b></dt> 
<dd>Debugging flag: enables real-time simulation with testProg <br/> (below).  </dd> 
<dt><b>-testprog path</b></dt> 
<dd>For testing: name of test program used to generate real-time updates (tRtd).  </dd> 
<dt><b>-interval n</b></dt> 
<dd>For testing: interval between updates in ms.  </dd> 
<dt><b>-with_perftest bool</b></dt> 
<dd>If true, display performance tester utility in menu bar.  </dd> 
<dt><b>-with_warp bool</b></dt> 
<dd>Option to warp the mouse pointer.  </dd>
</dl> <h2>FILES</h2>
<p>$RTD_LIBRARY/../demos/rtd.tcl</p>
 <h2>SEE ALSO</h2>
<p>rtdServer(1),RtdClient(1),RtdCubeDisplay(1),skycat(1)</p>
