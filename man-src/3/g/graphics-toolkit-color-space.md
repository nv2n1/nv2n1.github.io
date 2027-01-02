---
title: "Graphics::Toolkit::Color::Space(3)"
name: "graphics-toolkit-color-space"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphics-toolkit-color-space/"
description: "Graphics::Toolkit::Color::Space – base class of all color spaces"
---

<p>Graphics::Toolkit::Color::Space – base class of all color spaces</p> <h2>SYNOPSIS</h2>
<p>This class is the low level API of this distribution. Every instance represent one color space, containing all specific informations about the names, shapes and sizes of the axis and all specific algorithms, such as converter and (de-) formatter. Because these are all instances of the same class, they can be treated the same from the outside.</p><pre><code>    use Graphics::Toolkit::Color::Space;
    my $def = Graphics::Toolkit::Color::Space-&gt;new (
                        name =&gt; 'demo',              # space name, defaults to axis initials
                       alias =&gt; 'alias',             # second space name
                        axis =&gt; [qw/one two three/], # long axis names
                       short =&gt; [qw/1 2 3/],         # short names, defaults to first char of long
                        type =&gt; [qw/linear circular angular/], # axis type
                       range =&gt; [1, [-2, 2], [-3, 3]],         # axis value range
                   precision =&gt; [-1, 0, 1],                    # precision of value output
                      suffix =&gt; ['', '', '%'],                 # suffix of value in output
    );
    $def-&gt;add_converter(    'RGB',   \&amp;to_rgb, \&amp;from_rgb );
    $def-&gt;add_formatter(   'name',   sub {...} );
    $def-&gt;add_deformatter( 'name',   sub {...} );
    $def-&gt;add_constraint(  'name', 'error', sub {...}, sub {} );
    $def-&gt;set_value_formatter( sub {...}, sub {...}, )</code></pre><h2>DESCRIPTION</h2>
<p>This package provides the API for constructing custom color spaces. Please name them Graphics::Toolkit::Color::Space::Instance::MyName. These instances are supposed to be loaded by Graphics::Toolkit::Color::Space::Hub. So if you are an author of your own color space, you have to call *::Hub::add_space manually at runtime or submit you color space as merge request and I add your space into the list of automatically loaded spaces.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor takes eight named arguments, of which only &quot;axis&quot; is required. The values of these arguments have to be in most cases an ARRAY references, which have one element for each axis of this space. Sometimes are also strings acceptable, either because its about the name of the space or its a property that is the same for all axis (dimensions).</p>
<p>The argument <b>axis</b> defines the long names of all axis, which will set also the numbers of dimensions of this space. Each axis will have also a shortcut name, which is per default the first letter of the full name. If you prefer other shortcuts, define them via the <b>short</b> argument.</p>
<p>The concatenation of the upper-cased long name initials (in the order given with the &quot;axis&quot; argument) is the default name of this space. More simply: red, green blue becomes RGB. But you can override that by using the <b>name</b> argument or even use <b>alias</b> if there is a secong longer name, under which the space is known.</p>
<p>If no argument under the name <b>type</b> is provided, then all dimensions will be <i>linear</i> (Euclidean). But you might want to change that for some axis to be <i>circular</i> or it's alias <i>angular</i>. This will influenc how the methods <i>clamp</i> ans <i>delta</i> work. A third option for the <i>type</i> argument is <i>no</i>, which indicates that you can not treat the values of this dimension as numbers and they will be ignored for the most part.</p>
<p>Under the argument <b>range</b> you can set the numeric limits of each dimension. If none are provided, normal ranges (0 .. 1) are assumed. One number is understood as the upper limit of all dimensions and the lower bound being zero. An ARRAY ref with two number set the lower and upper bound of each dimension, but you can also provide an ARRAY ref filled with numbers or ARRAY ref defining the bounds for each dimension. You can also use the string <i>'normal'</i> to indicate normal ranges (0 .. 1) and the word <i>'percent'</i> to indicate integer valued ranges of 0 .. 100.</p>
<p>The argument <b>precision</b> defines how many decimals a value of that dimension has to have. Zero makes the values practically an integer and negative values express the demand for the maximally available precision. The default precision is -1, except when min and max value of the range are int. Then the default precision will be zero as well - except for normal ranges. With them the default precision is again -1.</p>
<p>The argument <b>suffix</b> is only interesting if color values has to have a suffix like <i>'%'</i> in '63%'. Its defaults to the empty string.</p> <h3>add_converter</h3>
<p>Takes three arguments:</p>
<p>1. A name of a space the values will be converter from and to (usually just 'RGB').</p>
<p>2. &amp; 3. Two CODE refs of the actual converter methods, which have to take the normalized values as a list and return normalized values as a list. The first CODE converts to the named (by first argument) space and the second from the named into the name space the objects implements.</p> <h3>add_formatter</h3>
<p>Takes two arguments: name of the format and CODE ref that takes the denormalized values as a list and returns whatever the formatter wishes to provide, which then the GTC method <i>values</i> can provide.</p> <h3>add_deformatter</h3>
<p>Same as <i>add_formatter</i> but the CODE does here the opposite transformation, providing a format reading ability for the GTC constructor.</p> <h3>add_constraint</h3>
<p>This method enables you cut off corners from you color space. It has to get four arguments. 1 a constraint name. 2. an error message, that gets shown if a color has one of these illegal values that are inside the normal ranges but outside of this constraint. 3. a CODE ref of a routine that gets a tuple and gives a perly true if the constraint was violated. 4. another routine that can remedy violating values.</p> <h3>set_value_formatter</h3>
<p>This method was introduced for the <i>NCol</i> space, where one value is partially represented by letters. When reading a <i>NCol</i> color definition from an input, this value has to be translated into a number, so it can be then processed as other numerical values. That will be done by the first routine, given by this method. The second routine does just the translation back, when the values has to become an output.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2023-25 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
