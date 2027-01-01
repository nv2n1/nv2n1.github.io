---
title: "PDL::Doc::Perldl(3)"
name: "pdl-doc-perldl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-doc-perldl/"
description: "PDL::Doc::Perldl – commands for accessing PDL doc database from 'perldl' shell"
---

<p>PDL::Doc::Perldl – commands for accessing PDL doc database from 'perldl' shell</p> <h2>DESCRIPTION</h2>
<p>This module provides a set of functions to access the PDL documentation database, for use from the <i>perldl</i> shell as well as the <i>pdldoc</i> command-line program.</p>
<p>Autoload files are also matched, via a search of the PDLLIB autoloader tree. That behavior can be switched off with the variable $PERLDL::STRICT_DOCS (true: don't search autoload tree; false: search the autoload tree.)</p>
<p>In the interest of brevity, functions that print module names (at the moment just &quot;apropos&quot; and &quot;usage&quot;) use some shorthand notation for module names. Currently-implemented shorthands are</p>
<ul> <li>P:: (short for PDL::)</li> <li>P::G:: (short for PDL::Graphics::)</li>
</ul>
<p>To turn this feature off, set the variable $PERLDL::long_mod_names to a true value. The feature is assumed to be on for the purposes of this documentation.</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Doc::Perldl; # Load all documentation functions</code></pre><h2>FUNCTIONS</h2> <h3>apropos</h3>
<p>Regex search PDL documentation database</p>

<pre> apropos 'text'
</pre>

<pre> pdl&gt; apropos 'pic'
 PDL::IO::Pic    P::IO::Pic  Module: image I/O for PDL
 grabpic3d       P::G::TriD  Grab a 3D image from the screen.
 rim             P::IO::Pic  Read images in most formats, with improved RGB handling.
 rpic            P::IO::Pic  Read images in many formats with automatic format detection.
 rpiccan         P::IO::Pic  Test which image formats can be read/written
 wim             P::IO::Pic  Write a pdl to an image file with selected type (or using filename extensions)
 wmpeg           P::IO::Pic  Write an image sequence (a (3,x,y,n) byte pdl) as an animation.
 wpic            P::IO::Pic  Write images in many formats with automatic format selection.
 wpiccan         P::IO::Pic  Test which image formats can be read/written
</pre>
<p>To find all the manuals that come with PDL, try</p>

<pre>  apropos 'manual:'
</pre>
<p>and to get quick info about PDL modules say</p>

<pre>  apropos 'module:'
</pre>
<p>You get more detailed info about a PDL function/module/manual with the &quot;help&quot; function</p> <h3>PDL::Doc::Perldl::search_docs</h3>
<p>Internal routine to search docs database and autoload files</p> <h3>PDL::Doc::Perldl::finddoc</h3>
<p>Internal interface to the PDL documentation searcher</p> <h3>find_autodoc</h3>
<p>Internal routine that finds and returns documentation in the PDL::AutoLoader path, if it exists.</p>
<p>You feed in a topic and it searches for the file &quot;${topic}.pdl&quot;. If that exists, then the filename gets returned in a match structure appropriate for the rest of finddoc.</p> <h3>usage, badinfo</h3>
<p>Prints usage information for a PDL function</p>

<pre> Usage: usage func
</pre>

<pre>  pdl&gt; usage inner
  inner           P::Primitive  Inner product over one dimension
    Signature:
      (a(n); b(n); [o]c())
       Types: (sbyte byte short ushort long ulong indx ulonglong longlong
         float double ldouble cfloat cdouble cldouble)
    Usage:
      $c = inner($a, $b);
      inner($a, $b, $c);  # all arguments given
      $c = $a-&gt;inner($b); # method call
      $a-&gt;inner($b, $c);
    Bad value support:
      If &quot;a() * b()&quot; contains only bad data,
      c() is set bad. Otherwise c() will have its bad flag cleared,
      as it will not contain any bad values.
</pre> <h3>sig</h3>
<p>prints signature of PDL function</p>

<pre> sig 'func'
</pre>
<p>The signature is the normal dimensionality of the function's arguments. Calling with different dimensions doesn't break -- it causes broadcasting. See PDL::PP and PDL::Broadcasting for details.</p>

<pre>  pdl&gt; sig 'outer'
    Signature: outer(a(n); b(m); [o]c(n,m))
</pre> <h3>whatis</h3>
<p>Describe a perl and/or PDL variable or expression. Useful for determining the type of an expression, identifying the keys in a hash or a data structure, or examining WTF an unknown object is.</p>

<pre> Usage: whatis $var
        whatis &lt;expression&gt;
</pre> <h3>help</h3>
<p>print documentation about a PDL function or module or show a PDL manual</p>
<p>In the case of multiple matches, the first command found is printed out, and the remaining commands listed, along with the names of their modules.</p>

<pre> Usage: help 'func'
</pre>

<pre> pdl&gt; help 'PDL::Tutorials' # show the guide to PDL tutorials
 pdl&gt; help 'PDL::Slices'    # show the docs in the PDL::Slices module
 pdl&gt; help 'slice'          # show docs on the 'slice' function
</pre>
