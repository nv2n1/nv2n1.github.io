---
title: "Geometry::Primitive(3)"
name: "geometry-primitive"
section: "3"
letter: "g"
url: "/docs/linux/man/3-geometry-primitive/"
description: "Geometry::Primitive – Primitive Geometry Entities"
---

<p>Geometry::Primitive – Primitive Geometry Entities</p> <h2>SYNOPSIS</h2>
<p>Geometry::Primitive is a device and library agnostic system for representing geometric entities such as points, lines and shapes. It provides simple objects and many convenience methods you would expect from a simple geometry library.</p><pre><code>    use Geometry::Primitive::Point;
    my $foo = Geometry::Primitive::Point-&gt;new(x =&gt; 1, y =&gt; 3);
    ...</code></pre><h2>DISCLAIMER</h2>
<p>I'm not a math guy. I hate math. I will likely learn a lot in the process of making this library. If you are a math person you will probably look at this and find many things missing or wrong. Patches are <b>encouraged</b>. I will likely find that I've done something completely wrong having taken geometry over 10 years ago. C'est la vie.</p> <h2>ENTITIES</h2>
<dl> 
<dt>Arc</dt> 
 
<dt>Bezier</dt> 
 
<dt>Circle</dt> 
 
<dt>Ellipse</dt> 
 
<dt>Line</dt> 
 
<dt>Point</dt> 
 
<dt>Polygon</dt> 
 
<dt>Rectangle</dt> 

</dl> <h2>SERIALIZATON</h2>
<p>All of the entities in this library support serialization via MooseX::Storage. This is primarily to support serialization in consumers of this library, but may be useful for other purposes. All classes are set to JSON format and File IO.</p> <h2>AUTHOR</h2>
<p>Cory Watson, &quot;&lt;gphat@cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Many of the ideas here come from my experience using the Cairo library.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-geometry-primitive at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Geometry-Primitive&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
