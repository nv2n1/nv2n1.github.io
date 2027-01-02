---
title: "Graphics::Primitive::Canvas(3)"
name: "graphics-primitive-canvas"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-primitive-canvas/"
description: "Graphics::Primitive::Canvas – Component composed of paths"
---

<p>Graphics::Primitive::Canvas – Component composed of paths</p> <h2>DESCRIPTION</h2>
<p>Graphics::Primitive::Canvas is a component for drawing arbitrary things. It holds Paths and Operations.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Graphics::Primitive::Canvas;
  my $canvas = Graphics::Primitive::Canvas-&gt;new;
  $canvas-&gt;move_to($point); # or just $x, $y
  $canvas-&gt;do($op);</code></pre><h2>DESCRIPTION</h2>
<p>The Canvas is a container for multiple Paths. It has a <i>path</i> that is the operative path for all path-related methods. You can treat the Canvas as if it was a path, calling methods like <i>line_to</i> or <i>move_to</i>.</p>
<p>When you are ready to perform an operation on the path, call the <i>do</i> method with the operation you want to call as an argument. Drawing a line and stroking it would look like:</p>

<pre>  $canvas-&gt;move_to(0, 0);
  $canvas-&gt;line_to(10, 10);
  my $op = Graphics::Primitive::Operation::Stroke-&gt;new;
  $stroke-&gt;brush-&gt;color(
      Graphics::Color::RGB-&gt;new(red =&gt; 0, blue =&gt; 1, green =&gt; 1)
  );
  $canvas-&gt;do($op);
</pre>
<p>When you instantiate a Canvas a newly instantiated path resides in <i>path</i>. After you call <i>do</i> that current path is moved to the <i>paths</i> list and new path is placed in <i>current_path</i>. If you want to keep the path around you can call <i>save</i> before <i>do</i> then call <i>restore</i> to put a saved copy of the path back into <i>path</i>.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt><i>new</i></dt> 
<dd>Creates a new Graphics::Primitive::Canvas</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt><i>do</i></dt> 
<dd>Given an operation, pushes the current path onto the path stack.  <pre>  FIXME: Example
    </pre> </dd> 
<dt><i>path</i></dt> 
<dd>The current path this canvas is using.</dd> 
<dt><i>path_count</i></dt> 
<dd>Count of paths in <i>paths</i>.</dd> 
<dt><i>paths</i></dt> 
<dd>Arrayref of hashrefs representing paths combined with their operations:  <pre>  [
    {
        path =&gt; $path,
        op   =&gt; $op
    },
  ]
    </pre> </dd> 
<dt><i>restore</i></dt> 
<dd>Replace the current path by popping the top path from the saved path list.</dd> 
<dt><i>save</i></dt> 
<dd>Copy the current path and push it onto the stack of saved paths.</dd> 
<dt><i>saved_paths</i></dt> 
<dd>List of saved paths. Add to the list with <i>save</i> and pop from it using <i>restore</i>.</dd> 
<dt><i>saved_path_count</i></dt> 
<dd>Count of paths saved in <i>saved_paths</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>Cory Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2010 by Cory G Watson.</p>
<p>You can redistribute and/or modify this code under the same terms as Perl itself.</p>
