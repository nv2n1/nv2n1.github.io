---
title: "stl_cylinders(1)"
name: "stl_cylinders"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stl_cylinders/"
description: "stl_cylinders – stl_cylinders outputs an STL file with multiple cylinders defined by a custom binary input file."
---

<p>stl_cylinders – stl_cylinders outputs an STL file with multiple cylinders defined by a custom binary input file.</p> <h2>DESCRIPTION</h2>
<p>stl_cylinders outputs an STL file with multiple cylinders defined by a custom binary input file.</p>
<p>usage: stl_cylinders [ <b>-r</b> &lt;radius&gt; ] [ <b>-s</b> &lt;segments&gt; ] &lt;input file&gt; &lt;output file&gt;</p>
<dl> 
 
<dd>Outputs an stl file made up of N cylinders defined by start and end points in the input file each with the specified radius and number of segments provided on the command line. The first 4 bytes of the input file represent how many cylinders to generate, N. The rest of the input file defines start and end points that define a line segment of the the central axis of the cylinder. Each segment is defined by 6, 4 byte floats. The first three are the X,Y,Z values of the start point and the second three are the X,Y,Z values of the end point. If the radius is omitted, it defaults to 1. If segments is omitted, it defaults to 32.</dd>
</dl>
