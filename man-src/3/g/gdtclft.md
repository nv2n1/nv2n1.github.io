---
title: "gdtclft(3)"
name: "gdtclft"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gdtclft/"
description: "gdtclft – render images in various bitmap formats (GD, GD2, GIF, JPEG, PNG, WBMP, XBM)"
---

<p>gdtclft – render images in various bitmap formats (GD, GD2, GIF, JPEG, PNG, WBMP, XBM)</p> <h2>DESCRIPTION</h2>
<pre>                             TCL GD EXTENSION
   Thomas Boutell's Gd package provides a convenient way to generate
   bitmap images with a C program. If you, like me, prefer Tcl for CGI
   applications, you'll want my TCL GD extension.
                       A TCL INTERFACE TO THE GD PACKAGE
    Spencer W. Thomas
    Human Genome Center
    University of Michigan
    Ann Arbor, MI 48109
    spencer.thomas@med.umich.edu
    TrueType font support using the FreeType library was added by
    John Ellson (ellson@graphviz.org).
    Latest sources available from:
        http://www.graphviz.org/   (included with graphviz sources)
    FreeBSD port maintained by Mikhail Teterin (mi@aldan.algebra.com).
Overview
   This package provides a simple Tcl interface to the gd (bitmap drawing)
   package. It includes an interface to all the gd functions
   and data structures from Tcl commands.
Reference
   One Tcl command, 'gd', is added. All gd package actions are
   sub-commands (or &quot;options&quot; in Tcl terminology) of this command.
   Each active gd image is referred to with a &quot;handle&quot;. The handle is a
   name of the form gd# (e.g., gd0) returned by the gd create options.
   Almost all the gd commands take a handle as the first argument (after
   the option). All the drawing commands take a color_idx as the next
   argument.
   gd create &lt;width&gt; &lt;height&gt; ?true?
          Return a handle to a new gdImage that is width X height.
	  If &quot;true&quot; is specified, the new image is &quot;TrueColor&quot;.
   gd createTrueColor &lt;width&gt; &lt;height&gt;
          Return a handle to a new trueColor gdImage that is width X height.
   gd createFromGD &lt;file&gt;
   gd createFromGD2 &lt;file&gt;
   gd createFromGIF &lt;file&gt;
   gd createFromJPEG &lt;file&gt;
   gd createFromPNG &lt;file&gt;
   gd createFromWBMP &lt;file&gt;
   gd createFromXBM &lt;file&gt;
          Return a handle to a new gdImage created by reading a
          image in the indicate format from the filename or open TCL filehandle
	  (except for XPM, which only accepts filenames).
   gd destroy &lt;gdhandle&gt;
          Destroy the gdImage referred to by gdhandle.
   gd writeGD &lt;gdhandle&gt; &lt;file&gt;
   gd writeGD2 &lt;gdhandle&gt; &lt;file&gt;
   gd writeGIF &lt;gdhandle&gt; &lt;file&gt;
   gd writeJPEG &lt;gdhandle&gt; &lt;file&gt;
   gd writePNG &lt;gdhandle&gt; &lt;file&gt;
   gd writeWBMP &lt;gdhandle&gt; &lt;file&gt;
   gd writeXBM &lt;gdhandle&gt; &lt;file&gt;
          Write the image in gdhandle to filename or open TCL filehandle in the
	  format indicated.
   gd writePNGvar &lt;gdhandle&gt; &lt;varname&gt;
          Write the image in gdhandle to Tcl variable &quot;varname&quot; as a binary
          coded PNG object.
   gd interlace &lt;gdhandle&gt; &lt;on-off&gt;
          Make the output image interlaced (if on-off is true) or not (if
          on-off is false).
   gd color new &lt;gdhandle&gt; &lt;red&gt; &lt;green&gt; &lt;blue&gt;
          Allocate a new color with the given RGB values.  Returns the
          color_idx, or -1 on failure (256 colors already allocated).
   gd color exact &lt;gdhandle&gt; &lt;red&gt; &lt;green&gt; &lt;blue&gt;
          Find a color_idx in the image that exactly matches the given RGB
          color.  Returns the color_idx, or -1 if no exact match.
   gd color closest &lt;gdhandle&gt; &lt;red&gt; &lt;green&gt; &lt;blue&gt;
          Find a color in the image that is closest to the given RGB color.
          Guaranteed to return a color idx.
   gd color resolve &lt;gdhandle&gt; &lt;red&gt; &lt;green&gt; &lt;blue&gt;
          Return the index of the best possible effort to get a color.
          Guaranteed to return a color idx.   Equivalent to:
               if {[set idx [gd color exact $gd $r $g $b]] == -1} {
                   if {[set idx [gd color neW $Gd $r $g $b]] == -1} {
                       set idx [gd color closest $gd $r $g $b]
                   }
               }
   gd color free &lt;gdhandle&gt; &lt;color_idx&gt;
          Free the color at the given color_idx for reuse.
   gd color transparent &lt;gdhandle&gt; [&lt;color_idx&gt;]
          Mark the color at &lt;color_idx&gt; as the transparent background color. Or,
          return the transparent color_idx if no color_idx specified.
   gd color get &lt;gdhandle&gt; [&lt;color_idx&gt;]
          Return the RGB value at &lt;color_idx&gt;, or {} if it is not allocated.
          If &lt;color_idx&gt; is not specified, return a list of {color_idx R G B}
          values for all allocated colors.
   gd brush &lt;gdhandle&gt; &lt;brushhandle&gt;
          Set the brush image to be used for brushed lines. Transparent
          pixels in the brush will not change the image when the brush is
          applied.
   gd style &lt;gdhandle&gt; &lt;color_idx&gt; ...
          Set the line style to the list of color indices. This is
          interpreted in one of two ways. For a simple styled line, each
          color is applied to points along the line in turn. The
          transparent color_idx value may be used to leave gaps in the line.
          For a styled, brushed line, a 0 (or the transparent color_idx)
          means not to fill the pixel, and a non-zero value means to
          apply the brush.
   gd tile &lt;gdhandle&gt; &lt;tilehandle&gt;
          Set the tile image to be used for tiled fills. Transparent
          pixels in the tile will not change the underlying image during
          tiling.
          In all drawing functions, the color_idx is a number, or may
          be one of the strings styled, brushed, tiled, &quot;styled brushed&quot;
          or &quot;brushed styled&quot;. The style, brush, or tile currently in
          effect will be used. Brushing and styling apply to lines,
          tiling to filled areas.
   gd set &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x&gt; &lt;y&gt;
          Set the pixel at (x,y) to color &lt;color_idx&gt;.
   gd line &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x1&gt; &lt;y1&gt; &lt;x2&gt; &lt;y2&gt;
   gd rectangle &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x1&gt; &lt;y1&gt; &lt;x2&gt; &lt;y2&gt;
   gd fillrectangle &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x1&gt; &lt;y1&gt; &lt;x2&gt; &lt;y2&gt;
          Draw the outline of (resp. fill) a rectangle in color &lt;color_idx&gt;
          with corners at (x1,y1) and (x2,y2).
   gd arc       &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd fillarc   &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd openarc   &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd chord     &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd fillchord &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd openchord &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd pie       &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd fillpie   &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
   gd openpie   &lt;gdhandle&gt; &lt;color_idx&gt; &lt;cx&gt; &lt;cy&gt; &lt;width&gt; &lt;height&gt; &lt;start&gt; &lt;end&gt;
          All describe an arc based shape in color &lt;color_idx&gt;, centered at (cx,cy)
	  in a rectangle width x height, starting at start degrees and ending
	  at end degrees.
	  arc       - Just the curved line.
	  fillarc   - (Intended to be a fill between the curve and chord,
		      but gd doesn't do that) - Same as pie.
	  openarc   - Outline shape with curve and chord.
	  chord     - Straight line chord between the ends of the curve,
		      but without showing the curve.
	  fillchord - Filled triangle between chord and center.
	  openchord - Outline triangle between chord and center.
	  pie       - Filled pie segment between curve and center.
	  fillpie   - Same as pie.
	  openpie   - Outline pie segment between curve and center.
   gd polygon &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x1&gt; &lt;y1&gt; ...
   gd fillpolygon &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x1&gt; &lt;y1&gt; ...
          Draw the outline of, or fill, a polygon specified by the x, y
          coordinate list. There must be at least 3 points specified.
   gd fill &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x&gt; &lt;y&gt;
   gd fill &lt;gdhandle&gt; &lt;color_idx&gt; &lt;x&gt; &lt;y&gt; &lt;borderindex&gt;
          Fill with color &lt;color_idx&gt;, starting from (x,y) within a region of
          pixels all the color of the pixel at (x,y) (resp., within a
          border colored borderindex).
   gd size &lt;gdhandle&gt;
          Returns a list {width height} of the image.
   gd text &lt;gdhandle&gt; &lt;color_idx&gt; &lt;fontlist&gt; &lt;size&gt; &lt;angle&gt; &lt;x&gt; &lt;y&gt; &lt;string&gt;
          Draw text using &lt;fontlist&gt; in color &lt;color_idx&gt;,
          with pointsize &lt;size&gt;, rotation in radians &lt;angle&gt;, with lower left
          corner at (x,y).  String may contain UTF8 sequences like: &quot;&amp;#192;&quot;
          Returns 4 corner coords of bounding rectangle.
          Use gdhandle = {} to get boundary without rendering.
          Use negative of color_idx to disable antialiasing.
	  &lt;fontlist&gt; may contain either a full pathname of a font, including
	  &quot;.ttf&quot; extension, or it may contain a space-separated list of
	  alternate names for a font, without the &quot;.ttf&quot;.  e.g.
		&quot;Times-Roman times&quot;
          The file &lt;name&gt;.ttf corresponding to one of the alternate names
	  must be found in the built-in DEFAULT_FONTPATH, or in the
	  fontpath specified in a GDFONTPATH environment variable.
   gd copy &lt;desthandle&gt; &lt;srchandle&gt; &lt;destx&gt; &lt;desty&gt; &lt;srcx&gt; &lt;srcy&gt; &lt;w&gt; &lt;h&gt;
	  Copy a subimage from srchandle(srcx, srcy)
	  to desthandle(destx, desty), size w x h.
   gd copy &lt;desthandle&gt; &lt;srchandle&gt; &lt;destx&gt; &lt;desty&gt; &lt;srcx&gt; &lt;srcy&gt; \
       &lt;destw&gt; &lt;desth&gt; &lt;srcw&gt; &lt;srch&gt;
	  Copy a subimage from srchandle(srcx, srcy) 
          to desthandle(destx, desty), and resize the subimage 
	  from srcw by srch to destw by desth.
Examples
   The sample program from the gd documentation can be written thusly:
#!/bin/sh
# next line is a comment in tcl exec tclsh &quot;$0&quot; ${1+&quot;$@&quot;}
package require Gdtclft
################################################################
# Sample gdtcl program  - from gdtclft man page
#
# Create a 64 x 64 image
set im [gd create 64 64]
# Get black and white as colors.  Black is the background color because
# it is allocated first from a new image.
set black [gd color new $im 0 0 0]
set white [gd color new $im 255 255 255]
# Draw a line from upper left to lower right
gd line $im $white 0 0 63 63
# Open a file for writing (Tcl on Unix, at least, doesn't support 'wb' mode)
set out [open test.png w]
# Output the image to the disk file
gd writePNG $im $out
# Close the file
close $out
# Destroy the image in memory
gd destroy $im
  GDDEMO
   Here's the gddemo.c program translated to tcl.
#!/bin/sh
# next line is a comment in tcl exec tclsh &quot;$0&quot; ${1+&quot;$@&quot;}
package require Gdtclft
################################################################
#
# gddemo in tcl
#
# open demoin.png or die
if {[catch {open demoin.png r} in]} {
  puts stderr &quot;Can't load source image; this demo is much&quot;;
  puts stderr &quot;more impressive if demoin.png is available&quot;;
  exit
}
# Create output image 128 x 128
set im_out [gd create 128 128]
# First color is background
set white [gd color new $im_out 255 255 255]
# Set transparent
gd color transparent $im_out $white
# Load demoin.png and paste part of it into the output image.
set im_in [gd createFromPNG $in]
close $in
# Copy and shrink
gd copy $im_out $im_in 16 16 0 0 96 96 128 128
# Get some colors
set red [gd color new $im_out 255 0 0]
set green [gd color new $im_out 0 255 0]
set blue [gd color new $im_out 0 0 255]
# Draw a rectangle
gd line $im_out $green 8 8 120 8
gd line $im_out $green 120 8 120 120
gd line $im_out $green 120 120 8 120
gd line $im_out $green 8 120 8 8
# Text
gd text $im_out $red arial 20 0 16 16 hi
gd text $im_out $red arial 20 90 23 23 hi
# Circle
gd arc $im_out $blue 64 64 30 10 0 360
# Arc
gd arc $im_out $blue 64 64 20 20 45 135
# Flood fill
gd fill $im_out $blue 4 4
# Polygon
gd fillpolygon $im_out $green 32 0 0 64 64 64
# Brush. A fairly wild example also involving a line style!
if {$im_in != &quot;&quot;} {
  set brush [gd create 8 8];
  eval [concat gd copy $brush $im_in 0 0 0 0 [gd size $brush] [gd size $im_in]]
  gd brush $im_out $brush
  # Style so they won't overprint each other.
  gd style $im_out &quot;0 0 0 0 0 0 0 1&quot;
  gd line $im_out &quot;styled brushed&quot; 0 0 128 128
}
# Interlace the result for &quot;fade in&quot; in viewers that support it
gd interlace $im_out true
# Write PNG
set out [open demoout.png w]
gd writePNG $im_out $out
close $out
gd destroy $im_out
  GDSHOW
   A quick Tcl procedure to display a GD image using the xv program.
################################################################
# gdshow -- use xv to display an image.
#
# Waits until xv quits to return.
#
proc gdshow {gd} {
  set f [open &quot;|xv -&quot; w]
  catch {gd writePNG $gd $f}
  catch {close $f} xx
  if {$xx != {}} {
    error &quot;XV error: $xx&quot;
  }
}
</pre> <h2>SEE ALSO</h2><p> You will find Thomas Boutell's documentation for the underlying GD <br/> library quite useful, especially, if you are dealing with WBMP format.</p>
