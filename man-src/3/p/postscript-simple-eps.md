---
title: "PostScript::Simple::EPS(3)"
name: "postscript-simple-eps"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-simple-eps/"
description: "PostScript::Simple::EPS – EPS support for PostScript::Simple"
---

<p>PostScript::Simple::EPS – EPS support for PostScript::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>    use PostScript::Simple;
    
    # create a new PostScript object
    $p = new PostScript::Simple(papersize =&gt; "A4",
                                colour =&gt; 1,
                                units =&gt; "in");
    
    # create a new page
    $p-&gt;newpage;
    
    # add an eps file
    $p-&gt;add_eps({xsize =&gt; 3}, "test.eps", 1,1);
    $p-&gt;add_eps({yscale =&gt; 1.1, xscale =&gt; 1.8}, "test.eps", 4,8);
    # create an eps object
    $e = new PostScript::Simple::EPS(file =&gt; "test.eps");
    $e-&gt;rotate(90);
    $e-&gt;xscale(0.5);
    $p-&gt;add_eps($e, 3, 3); # add eps object to postscript object
    $e-&gt;xscale(2);
    $p-&gt;add_eps($e, 2, 5); # add eps object to postscript object again
    
    # write the output to a file
    $p-&gt;output("file.ps");</code></pre><h2>DESCRIPTION</h2>
<p>PostScript::Simple::EPS allows you to add EPS files into PostScript::Simple objects. Included EPS files can be scaled and rotated, and placed anywhere inside a PostScript::Simple page.</p>
<p>Remember when using translate/scale/rotate that you will normally need to do the operations in the reverse order to that which you expect.</p> <h2>PREREQUISITES</h2>
<p>This module requires &quot;PostScript::Simple&quot;, &quot;strict&quot;, &quot;Carp&quot; and &quot;Exporter&quot;.</p> <h3>EXPORT</h3>
<p>None.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new(options)&quot;</dt> 
<dd>Create a new PostScript::Simple::EPS object. The options that can be set are:</dd>
</dl> <dl> 
<dt>file</dt> 
<dd>EPS file to be included. This or &quot;source&quot; must exist when the &quot;new&quot; method is called.</dd> 
<dt>source</dt> 
<dd>PostScript code for the EPS document. Either this or &quot;file&quot; must be set when &quot;new&quot; is called.</dd> 
<dt>clip</dt> 
<dd>Set to 0 to disable clipping to the EPS bounding box. Default is to clip.</dd>
</dl> <p>Example:</p>

<pre>    $ps = new PostScript::Simple(landscape =&gt; 1,
                                 eps =&gt; 0,
                                 xsize =&gt; 4,
                                 ysize =&gt; 3,
                                 units =&gt; &quot;in&quot;);
    $eps = new PostScript::Simple::EPS(file =&gt; &quot;test.eps&quot;);
    $eps-&gt;scale(0.5);
</pre>
<p>Scale the EPS file by x0.5 in both directions.</p>

<pre>    $ps-&gt;newpage();
    $ps-&gt;importeps($eps, 1, 1);
</pre>
<p>Add the EPS file to the PostScript document at coords (1,1).</p>

<pre>    $ps-&gt;importepsfile(&quot;another.eps&quot;, 1, 2, 4, 4);
</pre>
<p>Easily add an EPS file to the PostScript document using bounding box (1,2),(4,4).</p>
<p>The methods &quot;importeps&quot; and &quot;importepsfile&quot; are described in the documentation of &quot;PostScript::Simple&quot;.</p> <h2>OBJECT METHODS</h2>
<p>All object methods return 1 for success or 0 in some error condition (e.g. insufficient arguments). Error message text is also drawn on the page.</p>
<dl> 
<dt>&quot;get_bbox&quot;</dt> 
<dd>Returns the EPS bounding box, as specified on the %%BoundingBox line of the EPS file. Units are standard PostScript points. <p>Example:</p>  <pre>    ($x1, $y1, $x2, $y2) = $eps-&gt;get_bbox();
    </pre> </dd> 
<dt>&quot;width&quot;</dt> 
<dd>Returns the EPS width, in PostScript points. <p>Example:</p>  <pre>  print &quot;EPS width is &quot; . abs($eps-&gt;width()) . &quot;\n&quot;;
    </pre> </dd> 
<dt>&quot;height&quot;</dt> 
<dd>Returns the EPS height, in PostScript points. <p>Example:</p> <p>To scale $eps to 72 points high, do:</p>  <pre>  $eps-&gt;scale(1, 72/$eps-&gt;height());
    </pre> </dd> 
<dt>&quot;scale(x, y)&quot;</dt> 
<dd>Scales the EPS file. To scale in one direction only, specify 1 as the other scale. To scale the EPS file the same in both directions, you may use the shortcut of just specifying the one value. <p>Example:</p>  <pre>    $eps-&gt;scale(1.2, 0.8); # make wider and shorter
    $eps-&gt;scale(0.5);      # shrink to half size
    </pre> </dd> 
<dt>&quot;rotate(deg)&quot;</dt> 
<dd>Rotates the EPS file by &quot;deg&quot; degrees anti-clockwise. The EPS file is rotated about it's own origin (as defined by it's bounding box). To rotate by a particular co-ordinate (again, relative to the EPS file, not the main PostScript document), use translate, too. <p>Example:</p>  <pre>    $eps-&gt;rotate(180);        # turn upside-down
    </pre> <p>To rotate 30 degrees about point (50,50):</p>  <pre>    $eps-&gt;translate(50, 50);
    $eps-&gt;rotate(30);
    $eps-&gt;translate(-50, -50);
    </pre> </dd> 
<dt>&quot;translate(x, y)&quot;</dt> 
<dd>Move the EPS file by &quot;x&quot;,&quot;y&quot; PostScript points. <p>Example:</p>  <pre>    $eps-&gt;translate(10, 10);      # move 10 points in both directions
    </pre> </dd> 
<dt>&quot;reset&quot;</dt> 
<dd>Clear all translate, rotate and scale operations. <p>Example:</p>  <pre>    $eps-&gt;reset();
    </pre> </dd> 
<dt>&quot;load&quot;</dt> 
<dd>Reads the EPS file into memory, to save reading it from file each time if inserted many times into a document. Can not be used with &quot;preload&quot;.</dd> 
<dt>&quot;preload(object)&quot;</dt> 
<dd>Experimental: defines the EPS at in the document prolog, and just runs a command to insert it each time it is used. &quot;object&quot; is a PostScript::Simple object. If the EPS file is included more than once in the PostScript file then this will probably shrink the filesize quite a lot. <p>Can not be used at the same time as &quot;load&quot;, or when using EPS objects defined from PostScript source.</p> <p>Example:</p>  <pre>    $p = new PostScript::Simple();
    $e = new PostScript::Simple::EPS(file =&gt; &quot;test.eps&quot;);
    $e-&gt;preload($p);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>This is software in development; some current functionality may not be as expected, and/or may not work correctly.</p> <h2>AUTHOR</h2>
<p>The PostScript::Simple::EPS module was written by Matthew Newton, after prods for such a feature from several people around the world. A useful importeps function that provides scaling and aspect ratio operations was gratefully received from Glen Harris, and merged into this module.</p>
<p>Copyright (C) 2002-2014 Matthew C. Newton</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details, available at http://www.gnu.org/licenses/gpl.html.</p> <h2>SEE ALSO</h2>
<p>PostScript::Simple</p>
