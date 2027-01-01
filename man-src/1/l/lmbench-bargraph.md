---
title: "lmbench-bargraph(1)"
name: "lmbench-bargraph"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lmbench-bargraph/"
description: "bargraph – compile bar graphs into pic input"
---

<p>bargraph – compile bar graphs into pic input</p> <h2>SYNOPSIS</h2>
<pre><code>bargraph [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>bargraph</b> is a perl script which takes a set of Y data with labels and generates a (human readable) pic script that will produce the bar graph. The output (pic input) is commented and is designed such that you should be able to go in and adjust it to fit your document should you need to do so.</p>
<p>The input data format is:</p>

<pre>3 foo bar 
9 bigger foo 
&quot;Silly example
</pre>
<p>with output like</p>

<pre>
                    bigger
                     foo
                 +----------+
                 |          |
      foo        |          |
      bar        |          |
  +----------+   |          |
  |          |   |          |
  +----------+   +----------+
-------------------------------
       3              9
        Silly example
</pre> <h2>OPTIONS</h2>
<p>The following command line options are available</p>
<dl> 
<dt>-big</dt> 
<dd>Make the x/y defaults be 7.5 inches, crank up the title size, and don't put a spacer at the top. Used for printing a graph on a full page.</dd> 
<dt>-nobox</dt> 
<dd>Do not put an outline box around the bargraph.</dd>
</dl> <h2>CONTROL OPTIONS</h2>
<p>The following may be included in the graph to control the format of the graph. They must be at the beginning of a line and by themselves.</p>
<dl> 
<dt>%ps &lt;ps&gt;</dt> 
<dd>point size. Default is 10.</dd> 
<dt>%ft &lt;ft&gt;</dt> 
<dd>font. Default is CB.</dd> 
<dt>%labelgap &lt;val&gt;</dt> 
<dd>the space in inches between fill labels. The bars may be filled with different fill values (no patterns yet, pic doesn't do that). If you want to label these, the labels are labelgap inches apart. Default is 1.5 inches.</dd> 
<dt>%xsize &lt;val&gt;</dt> 
<dd>the width of the graph in inches. Default is 7 inches.</dd> 
<dt>%ysize &lt;val&gt;</dt> 
<dd>the height of the graph in inches. Default is 6 inches.</dd> 
<dt>%Title n|s &lt;title&gt;</dt> 
<dd>the title of the bargraph. The title option is followed by a a &quot;n&quot;orth (top) or &quot;s&quot;outh (bottom) indicator which controls placement of the title. No default.</dd> 
<dt>%titleplus &lt;val&gt;</dt> 
<dd>increases the size of the title in pointsize. Default is 0.</dd> 
<dt>%boxpercent &lt;val&gt;</dt> 
<dd>a value between 0 and 100 that controls how closely the bars are to each other. A value of 100 means the bars touch. Default is 75.</dd> 
<dt>%worse &lt;D&gt; &lt;W&gt;</dt> 
<dd>An idiot arrow is drawn to indicate which way is worse. &lt;D&gt; is the direction and must be &quot;up&quot; or &quot;down&quot;. &lt;W&gt; is the location specifier and must be one of &quot;n&quot;orth, &quot;w&quot;est, &quot;e&quot;ast, &quot;s&quot;outh, &quot;nw&quot; northwest, ne, sw, se, etc.</dd> 
<dt>%better &lt;D&gt; &lt;W&gt;</dt> 
<dd>An idiot arrow is drawn to indicate which way is better. &lt;D&gt; is the direction and must be &quot;up&quot; or &quot;down&quot;. &lt;W&gt; is the location specifier and must be one of &quot;n&quot;orth, &quot;w&quot;est, &quot;e&quot;ast, &quot;s&quot;outh, &quot;nw&quot; northwest, ne, sw, se, etc.</dd> 
<dt>%fakemax</dt> 
<dd>pretend that one data point was this big when autoscaling. THis is used to make a series of bargraphs be all drawn to the same scale.</dd>
</dl> <h2>FILL CONTROL</h2>
<p>Each datum may be follwed by a fill specifier as follows</p>
<p>3 foo bar %fill.5</p>
<p>Labels may be specified to group a set of data that all have the same data. If a line appears like</p>
<p>%label.5 The foo bar data</p>
<p>then you get a label below the graph.</p> <h2>SEE ALSO</h2>
<p><b>gtroff</b>(1), <b>graph</b>(1), <b><a href="/docs/linux/man/1-gpic/">gpic</a></b>(1)</p> <h2>TODO</h2>
<p>Make a -horizontal option that prints the graphs the other way.</p>
<p>Hack pick to get access to postscripts stipple patterns.</p> <h2>BUGS</h2>
<p>This isn't done. It isn't integrated with the groff preprocessor yet. It doesn't know about .GS/.GE thingys. I use it to manually generate a pic file and then include that. I have to talk to James to see if he wants it as part of the gpic stuff.</p>
