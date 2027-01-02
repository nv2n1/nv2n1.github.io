---
title: "skycat(1)"
name: "skycat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-skycat/"
description: "skycat – A tool for displaying astronomical images and catalogs"
---

<p>skycat – A tool for displaying astronomical images and catalogs</p>
 <h2>SYNOPSIS</h2>
<pre><code>skycat filename -option value ...</code></pre><h2>DESCRIPTION</h2>
<p>The ESO Skycat tool combines the image display capabilities of the RTD (Real-Time Display) with a set of classes for accessing astronomical catalogs locally and over the network using HTTP. The tool allows you to view FITS images from files or from the Digitized Sky Survey (DSS).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-file filename</b></dt> 
<dd>Specify a FITS file to display. '-' means read the file from the standard input. The '-file' part is optional, so you can also simply specify a file name. Image compression and decompression is done automatically, based on the file name suffix: .gzfits or .gfits for GZIP compression, .hfits for H-compress, and .cfits for UNIX compression.</dd> 
<dt><b>-cat bool</b></dt> 
<dd>If bool is 1, include 'Data-Servers' menu in the menubar (This is the default). The 'Data-Servers' menu gives you access to the ESO Archive extensions for browsing astronomical catalogs, plotting objects in the image window and getting images over the network from the image servers, such as the Digitized Sky server.</dd> 
<dt><b>-rtd bool</b></dt> 
<dd>If bool is 1, include the Real-Time menu in the menubar (default is 0). The Real-Time menu gives you access to the VLT Real-Time Display features, such as camera control and rapid frames. To use these features, the rtdServer daemon must be running on the local host. A client application, linked with the Rtd image event library can then send images via shared memory to be displayed in rapid succession.</dd> 
<dt><b>-float_panel bool</b></dt> 
<dd>If the option value is 1, the skycat info panel is put in a separate popup window, leaving more space for the image window (The default is off).</dd> 
<dt><b>-panel_layout &lt;saoimage | reverse | default&gt;</b></dt> 
<dd>With this option you can change the order of the zoom and pan windows in the layout. The default layout is: zoom window on the left, info panel in the center and pan window right. If &quot;-panel_layout saoimage&quot; is specified, a layout similar to saoimage is used (info panel, pan window, zoom window). If &quot;-panel_layout reverse&quot; is specified, the order of the windows is the reverse of the default.</dd> 
<dt><b>-remote bool</b></dt> 
<dd>If &quot;-remote 1&quot; is specified and a skycat process is already running, the existing skycat process is sent a message and asked to open a new window and the new skycat process exits immediately. This has the advantage of sharing the image colormap and using fewer system resources, however it depends on being able to use the Tcl send mechanism. For security reasons, Tcl send will not work if you are using &quot;xhost&quot; based X security. You need to use X-auth security. See the &quot;Tcl/Tk Tools&quot; book from O'Reilly for more on this topic.</dd> 
<dt><b>-min_scale n</b></dt> 
 
<dt><b>-max_scale n</b></dt> 
<dd>Specify the min and max scale values for the Magnification menu. Negative values shrink the image, positive values zoom in closer. The default values are -10 and 20.</dd> 
<dt><b>-port portnum</b></dt> 
<dd>Specify a port number to use for the remote RTD socket interface. See the Rtd User's Guide for details on this socket based interface. By default, a port number is chosen automatically and written to the file ~/.rtd-remote.</dd> 
<dt><b>-disp_image_icon bool</b></dt> 
<dd>If bool is 1 (default), display a miniature version of the image in the tool's icon window.</dd> 
<dt><b>-default_cmap &lt;cmap&gt;</b></dt> 
<dd>Specify the default colormap. This should be one of the names listed in the 'Colors' popup window (default is 'real').</dd> 
<dt><b>-default_itt &lt;itt&gt;</b></dt> 
<dd>Specify the default intensity transfer table. This should be one of the names listed in the 'Colors' popup window (default is 'ramp').</dd> 
<dt><b>-colorramp_height &lt;pixels&gt;</b></dt> 
<dd>This option can be used to change the height of color bar (the widget at the bottom of the screen displaying the image colors).</dd> 
<dt><b>-with_colorramp bool</b></dt> 
<dd>If bool is true, display the color bar (default).</dd> 
<dt><b>-with_zoom_window bool</b></dt> 
<dd>If bool is true, display the zoom window (default).</dd> 
<dt><b>-with_pan_window bool </b></dt> 
<dd>If bool is true, display the pan window (default).</dd> 
<dt><b>-dozoom bool</b></dt> 
<dd>If bool is true, turn the zoom window on automatically (default).  </dd>
</dl> <h2>MENU ITEMS</h2> <h3>File menu</h3>
<dl> 
<dt><b>Open...</b></dt> 
<dd>Open and display a (FITS) image file.</dd> 
<dt><b>Reopen...</b></dt> 
<dd>Reload the image display after the image has changed on disk.</dd> 
<dt><b>Save as...</b></dt> 
<dd>Save the current image to a file.</dd> 
<dt><b>Save region as...</b></dt> 
<dd>Save a section of the current image to a file.</dd> 
<dt><b>Print...</b></dt> 
<dd>Print the current image to a file or printer.</dd> 
<dt><b>Clear</b></dt> 
<dd>Clear the image display.</dd> 
<dt><b>New Window</b></dt> 
<dd>Display up a new main window.</dd> 
<dt><b>Close</b></dt> 
<dd>Close the main window and exit if there are no more windows.</dd> 
<dt><b>Exit</b></dt> 
<dd>Exit the application.  </dd>
</dl> <h3>View menu</h3>
<dl> 
<dt><b>Colors...</b></dt> 
<dd>Display a window for manipulating the image colormap.</dd> 
<dt><b>Cut Levels...</b></dt> 
<dd>Display a window for manipulating the image cut levels.</dd> 
<dt><b>Cuts...</b></dt> 
<dd>Display a graph of pixel values along a line drawn interactively over the image.</dd> 
<dt><b>Pick Object...</b></dt> 
<dd>Select an object or star in the image and display statistics.</dd> 
<dt><b>Fits Header...</b></dt> 
<dd>Display the FITS header for the current image.</dd> 
<dt><b>Pixel Table...</b></dt> 
<dd>Display a table of pixel values surrounding the mouse cursor.</dd> 
<dt><b>Magnification</b></dt> 
<dd>Set the magnification factor of the image display.</dd> 
<dt><b>Hide Control Panel</b></dt> 
<dd>Toggle the visibility of the upper control panel</dd> 
<dt><b>Hide Popup Windows</b></dt> 
<dd>Toggle the visibility of the popup windows.  </dd>
</dl> <h3>Graphics menu</h3>
<dl> 
<dt><b>Toolbox</b></dt> 
<dd>Display the line graphics toolbox.</dd> 
<dt><b>Mode =&gt;</b></dt> 
<dd>Select the drawing mode.</dd> 
<dt><b>Width =&gt;</b></dt> 
<dd>Set the line width for drawing.</dd> 
<dt><b>Arrow =&gt;</b></dt> 
<dd>Select the arrow mode for lines.</dd> 
<dt><b>ArrorShape =&gt;</b></dt> 
<dd>Select the arrow shape for lines.</dd> 
<dt><b>Fill =&gt;</b></dt> 
<dd>Select the fill color for drawing.</dd> 
<dt><b>Outline =&gt;</b></dt> 
<dd>Select the outline color for drawing.</dd> 
<dt><b>Stipple =&gt;</b></dt> 
<dd>Select the stipple pattern for filling objects.</dd> 
<dt><b>Font =&gt;</b></dt> 
<dd>Select the font to use for labels.</dd> 
<dt><b>Smooth =&gt;</b></dt> 
<dd>Set the smooth option for drawing polygons  </dd> 
<dt><b>Clear =&gt;</b></dt> 
<dd>Delete graphic objects.</dd> 
<dt><b>Delete =&gt;</b></dt> 
<dd>Delete selected graphic objects.</dd> 
<dt><b>Hide Graphics</b></dt> 
<dd>Toggle the visibility of the image line graphics  </dd>
</dl> <h3>Data-Servers</h3>
<dl> 
<dt><b>Catalogs =&gt;</b></dt> 
<dd>Select a catalog from the menu.</dd> 
<dt><b>Image Servers =&gt;</b></dt> 
<dd>Select an image server from the menu.</dd> 
<dt><b>Archives =&gt;</b></dt> 
<dd>Select an archive from the menu.</dd> 
<dt><b>Local Catalogs =&gt;</b></dt> 
<dd>Select a local catalog from the menu.  </dd>
</dl> <h3>Real-time menu (displayed when -rtd 1 is specified)</h3>
<dl> 
<dt><b>Attach Camera</b></dt> 
<dd>Attach the real-time camera - start receiving images.</dd> 
<dt><b>Detach Camera</b></dt> 
<dd>Detach the real-time camera - stop receiving images.</dd> 
<dt><b>Set Camera...</b></dt> 
<dd>Set the real-time camera name.</dd> 
<dt><b>Rapid Frame	</b></dt> 
<dd>Create a rapid frame by interactively drawing a rectangle on the image.  </dd>
</dl> <h3>Help menu</h3>
<dl> 
<dt><b>About Skycat...</b></dt> 
<dd>Display a window with information about this Skycat version.</dd> 
<dt><b>Help...</b></dt> 
<dd>Display information about Skycat in netscape (if netscape is available).  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>$SKYCAT_CONFIG </b></dt> 
<dd>If set, this is used as the URL to access the skycat configuration file, which contains the list of available catalogs and how to query them. By default, the configuration file is also searched for in $HOME/.skycat/skycat.cfg, and if that is not found, in the ESO default URL: http://archive.eso.org/skycat/skycat2.0.cfg.</dd> 
<dt><b>$SKYCAT_PLUGIN</b></dt> 
<dd>If set, this variable should be a colon separated list of files or directories containing skycat plugins. A skycat plugin is a Tcl script that defines a Tcl proc to be called for each instance of the main window. The script is sourced before any windows are created and can also load shared libraries dynamically to add new features. See the Skycat User's Guide (ftp://ftp.archive.eso.org/pub/skycat/docs) for more information.</dd>
</dl> <h2>FILES</h2>
<p>http://archive.eso.org/skycat/skycat2.0.cfg - default configuration file.</p> <h2>SEE ALSO</h2>
<p>rtd(1)</p>
