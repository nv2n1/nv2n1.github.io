---
title: "PDL::Graphics::PGPLOT(3)"
name: "pdl-graphics-pgplot"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-pgplot/"
description: "PDL::Graphics::PGPLOT – PGPLOT enhanced interface for PDL"
---

<p>PDL::Graphics::PGPLOT – PGPLOT enhanced interface for PDL</p> <h2>SYNOPSIS</h2>
<pre><code> pdl&gt; $x = pdl [1..100]
 pdl&gt; $y = sqrt($x)
 pdl&gt; line $y
 pdl&gt; hold
 Graphics on HOLD
 pdl&gt; $c = sin($x/10)*2 + 4
 pdl&gt; line $c</code></pre><h2>DESCRIPTION</h2>
<p>&quot;PDL::Graphics::PGPLOT&quot; is a convenience interface to the PGPLOT commands, implemented using the object oriented PGPLOT plotting package in PDL::Graphics::PGPLOT::Window. See the documentation for that package for in-depth information about the usage of these commands and the options they accept.</p>
<p>The list of currently availably commands:</p>

<pre> imag       -  Display an image (uses pgimag()/pggray() as appropriate)
 im         -  Shorthand to display an image with aspect ratio of 1
 fits_imag  -  Display a FITS image with appropriate transforms &amp; labels
 cont       -  Display image as contour map
 fits_cont  -  Display a FITS image in scientific coordinates as a contour map
 vect       -  Display 2 images as a vector field
 fits_vect  -  Display 2 FITS images in sci. coordinates as a vector field
 ctab       -  Load an image colour table
 ctab_info  -  Get information about currently loaded colour table
 line       -  Plot vector as connected points
 points     -  Plot vector as points
 errb       -  Plot error bars
 bin        -  Plot vector as histogram (e.g. bin(hist($data)) )
 hi2d       -  Plot image as 2d histogram (not very good IMHO...)
 poly       -  Draw a polygon
 text       -  Write text in the plot area
 label_axes -  Print axis titles
 legend     -  Create a legend with different texts, linestyles etc.
 cursor     -  Interactively read cursor positions.
 circle     -  Draw a circle
 ellipse    -  Draw an ellipse.
</pre>
<p>Device manipulation commands:</p>

<pre> hold         -  Hold current plot window range - allows overlays etc.
 release      -  Release back to autoscaling of new plot window for each
                 command
 rel          -  short alias for 'release'
 env          -  Define a plot window, put on 'hold'
 dev          -  Explicitly set a new PGPLOT graphics device
 new_window   -  Create a new plot window (use of dev is recommended)
 focus_window -  Change focus to a new window
 window_list  -  Get a list of currently existing plot windows
 close_window -  Close an open window
</pre> <h2>FUNCTIONS</h2>
<p>The following is a list of the functions that are private to this package, for the other functions please read the PDL::Graphics::PGPLOT::Window documentation.</p> <h3>dev</h3>
<p>Open PGPLOT graphics device</p>

<pre> Usage: dev $device, [$nx,$ny, $opt];
</pre>
<p>$device is a PGPLOT graphics device such as &quot;/xserve&quot; or &quot;/ps&quot;, if omitted defaults to last used device (or value of env var &quot;PGPLOT_DEV&quot; if first time). $nx, $ny specify sub-panelling. The function returns the id of the newly created window - this can subsequently be used as argument to &quot;focus_window&quot; to select the window.</p>
<p>The result of this command can be modified using options. The options recognised are the same as for &quot;new_window&quot; - which primarily and in addition it is possible to set the default values for a window that are defined in PDL::Graphics::PGPLOTOptions, see this for details but see below for a synopsis.</p>
<p>In addition &quot;dev&quot; recognises the option &quot;NewWindow&quot; which allows the user to specify that a &quot;dev&quot; command is to create a new window rather than closing the previous. This allows a large number of output destinations to be open at the same time, which occasionally can be convenient.</p>
<p>Here is a quick summary of the most useful additional options that can be given:</p>
<dl> 
<dt>Device</dt> 
<dd>Alternative to $device.</dd> 
<dt>AspectRatio</dt> 
<dd>The aspect ratio of the output window</dd> 
<dt>WindowWidth</dt> 
<dd>The width of the plot window in inches</dd> 
<dt>AxisColour</dt> 
<dd>The axis colour to be used as default for plots in this window. In the same way it is possible to set the default character size (&quot;CharSize&quot;) and axis and box styles. See PDL::Graphics::PGPLOTOptions for details.</dd> 
<dt>WindowName</dt> 
<dd>The name of a window. This name can subsequently be used to refer to the window instead of its ID, making interactive use somewhat more intuitive.</dd>
</dl>
<p>To open a X-window output that will stay on screen:</p>

<pre>  $win = dev('/xs');
</pre>
<p>To open two windows, one small and square, one large and wide:</p>

<pre>  $win1 = dev('/xs', {Aspect =&gt; 1, WindowWidth =&gt; 4});
  $win2 = dev('/xs', {Aspect =&gt; 0.5, WindowWidth =&gt; 10});
</pre> <h3>new_window</h3>
<p>Open a PGPLOT graphics device</p>

<pre>  $win = new_window($dev, $nx, $ny, $opt);
</pre>
<p>This function is identical to &quot;dev&quot; except that it always creates a new window. This means that the user is required to close all windows explicitly using &quot;close_window&quot;. All functionality is otherwise like &quot;dev&quot; so see the documentation for &quot;dev&quot; for details of use.</p> <h3>close_window</h3>
<p>Close a PGPLOT output device</p>

<pre> $id = dev($ENV{PGPLOT_DEV});
 points $x, $y; # etc
 close_window($id);
</pre>
<p>This function closes a PGPLOT output device created with &quot;dev&quot; or &quot;new_window&quot;. It requires the id of the window to close. If $id is left undefined, the currently focussed window is deleted and focus is transferred to the lowest numbered window in existence. If many windows have been created and deleted this might not be what you expect, so it is recommended to make an explicit call to &quot;focus_window&quot; after any call to &quot;close_window&quot;.</p>
<p>The $id will probably need to have been passed through &quot;dev&quot; (see usage). On X Windows, for &quot;/XSERVE&quot;, the window won't get closed, but it will with &quot;/XWINDOW&quot;.</p> <h3>_get_windownumber</h3>
<p>Internal function to obtain the ID of a window. This allows the user to refer to a window with its name.</p> <h3>focus_window</h3>
<p>Switch to another output window.</p>

<pre> Usage: focus_window($id);
</pre>
<p>This command is used to switch output focus to another window created by &quot;dev&quot; or &quot;new_window&quot;. The window can be referred to either by its ID or by its name.</p>

<pre>  $win1 = dev('/xs', {WindowName =&gt; 'X-output'});
  $win2 = dev('test.ps/ps', {WindowName =&gt; 'PS-output'});
  focus_window('X-output');  # Or focus_window($win1);
  &lt;.. Commands ..&gt;
  focus_window($win2);       # Or focus_window('PS-output');
  &lt;.. Commands ..&gt;
</pre> <h3>window_list</h3>
<p>Return a list of ID numbers and names of the windows currently opened using &quot;dev&quot; or &quot;new_window&quot;.</p>

<pre> Usage: ($numbers, $names)=window_list();
</pre>
<p>$numbers and $names are anonymous arrays giving the ID numbers and names of the open windows respectively.</p>
