---
title: "Imager::Transform(3)"
name: "imager-transform"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-transform/"
description: "Imager::Transform – This module provides a library of transformations that use the Imager transform2() function."
---

<pre>  Imager::Transform - a library of register machine image transformations
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # get a list of transformations
  my @funcs = Imager::Transform-&gt;list;
  # create a transformation object
  my $tran = Imager::Transform-&gt;new($name);
  # describe it
  print $tran-&gt;describe;
  # a list of constant names
  my @constants = $tran-&gt;constants;
  # information about some of the constants
  my @info = $tran-&gt;constants(@constants);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a library of transformations that use the Imager <b>transform2()</b> function.</p>
<p>The aim is to provide a place to collect these transformations.</p>
<p>At some point there might be an interface to add new functions, but there's not a whole lot of point to that.</p>
<p>The interface is a little sparse as yet.</p> <h2>METHODS</h2>
<dl> 
<dt>my @names = Imager::Transform-&gt;list</dt> 
<dd>Returns a list of the transformations.</dd> 
<dt>my $desc = Imager::Transform-&gt;describe($name);</dt> 
 
<dt>my $desc = $tran-&gt;<b>describe()</b></dt> 
<dd>Describes a transformation specified either by name (as a class method) or by reference (as an instance method). <p>The class method returns undef if there is no such transformation.</p> </dd> 
<dt>my $tran = Imager::Transform-&gt;new($name)</dt> 
<dd>Create a new transformation object. Returns undef if there is no such transformation.</dd> 
<dt>my @inputs = $tran-&gt;inputs;</dt> 
 
<dt>my $inputs = $tran-&gt;inputs;</dt> 
<dd>Returns a list of input image descriptions, or the number of them, depending on content. <p>The list contains hash references, which current contain only one member, &quot;desc&quot;, a description of the use of the input image.</p> </dd> 
<dt>$tran-&gt;constants</dt> 
<dd>Returns a list of names of constants that can be set for the transformation.</dd> 
<dt>$tran-&gt;constants($name, $name, ...)</dt> 
<dd>Returns a hashref for each named constant, which contains the default in key &quot;default&quot; and a description in key &quot;desc&quot;.</dd> 
<dt>my $out = $tran-&gt;transform(\%opts, \%constants, @imgs)</dt> 
<dd>Perform the image transformation. <p>Returns the new image on success, or undef on failure, in which case you can use $tran-&gt;errstr to get an error message.</p> </dd> 
<dt>$tran-&gt;errstr</dt> 
<dd>The error message, if any from the last image transformation.</dd>
</dl> <h2>BUGS</h2>
<p>Needs more transformations.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <i>transform.perl</i></p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;</p>
