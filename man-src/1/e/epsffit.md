---

title: "epsffit(1)"
name: "epsffit"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epsffit/"
description: "epsffit"
---

<p>epsffit</p> <h2>SYNOPSIS</h2>
<pre><code>epsffit [OPTION...] LLX LLY URX URY [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>Fit an Encapsulated PostScript file to a given bounding box.</p>

<dl> 
<dt><b>LLX</b></dt> 
<dd>x coordinate of lower left corner of the box  </dd> 
<dt><b>LLY</b></dt> 
<dd>y coordinate of lower left corner of the box  </dd> 
<dt><b>URX</b></dt> 
<dd>x coordinate of upper right corner of the box  </dd> 
<dt><b>URY</b></dt> 
<dd>y coordinate of upper right corner of the box  </dd> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--center</b>, <b>--centre</b></dt> 
<dd>center the image in the given bounding box  </dd> 
<dt><b>-r</b>, <b>--rotate</b></dt> 
<dd>rotate the image by 90 degrees counter-clockwise  </dd> 
<dt><b>-a</b>, <b>--aspect</b></dt> 
<dd>adjust the aspect ratio to fit the bounding box  </dd> 
<dt><b>-m</b>, <b>--maximize</b>, <b>--maximise</b></dt> 
<dd>rotate the image to fill more of the page if possible  </dd> 
<dt><b>-s</b>, <b>--showpage</b></dt> 
<dd>append a /showpage to the file to force printing  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
