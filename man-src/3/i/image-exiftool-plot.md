---
title: "Image::ExifTool::Plot(3)"
name: "image-exiftool-plot"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-plot/"
description: "Image::ExifTool::Plot – Plot tag values in SVG format"
---

<p>Image::ExifTool::Plot – Plot tag values in SVG format</p> <h2>DESCRIPTION</h2>
<p>Output plots in SVG format based on ExifTool tag information.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new Plot object.</p>

<pre>    $plot = Image::ExifTool::Plot-&gt;new;
</pre> <h3>Settings</h3>
<p>Change plot settings.</p>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Plot object reference <p>1) Comma-delimited string of options</p> </dd> 
<dt>Options:</dt> 
<dd> <pre>  &quot;Type=Line&quot;           - plot type (Line, Scatter or Histogram)
  &quot;Style=Line&quot;          - data style (Line, Marker and/or Fill)
  &quot;NBins=20&quot;            - number of bins for histogram plot
  &quot;Size=800 600&quot;        - width,height of output image
  &quot;Margin=60 15 15 30&quot;  - left,top,right,bottom margins around plot area
  &quot;Legend=0 0&quot;          - x,y offset to shift plot legend
  &quot;TxtPad=10 10&quot;        - padding between text and x,y scale
  &quot;LineSpacing=20&quot;      - spacing between text lines
  &quot;Stroke=1&quot;            - plot stroke width and marker-size scaling factor
  Title, XLabel, YLabel - plot title and x/y axis labels (no default)
  XMin, XMax            - x axis minimum/maximum (autoscaling if not set)
  YMin, YMax            - y axis minimum/maximum
  Multi                 - number of columns when drawing multiple plots,
                          followed optional number of datasets for each
                          plot (1 by default) using any separator
  Split                 - flag to split strings of numbers into lists
                          (&gt; 1 to split into lists of N items)
  &quot;Grid=darkgray&quot;       - grid color
  &quot;Text=black&quot;          - color of text and plot border
  &quot;Bkg=&quot;                - background color (default is transparent)
  &quot;Cols=red green blue black orange gray fuchsia brown turquoise gold&quot;
                        - colors for plot data
  &quot;Marks=circle square triangle diamond star plus pentagon left down right&quot;
                        - marker-shape names for each dataset
    </pre> </dd>
</dl> <h3>AddPoints</h3>
<p>Add points to be plotted.</p>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Plot object reference <p>1) Tag information hash reference from ExifTool</p> <p>2) List of tag keys to plot</p> </dd>
</dl> <h3>Draw</h3>
<p>Draw the SVG plot to the specified output file.</p>
<dl> 
<dt>Inputs:</dt> 
<dd>0) Plot object reference <p>1) Output file reference</p> </dd> 
<dt>Notes:</dt> 
<dd>On return, the Plot Error and Warn members contain error or warning strings if there were any problems. If an Error is set, then the output SVG is invalid.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>&lt;https://exiftool.org/plot.html&gt;</dt> 

</dl>
