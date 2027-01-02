---
title: "PostScript::File::Functions(3)"
name: "postscript-file-functions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-file-functions/"
description: "PostScript::File::Functions – Collection of useful PostScript functions"
---

<p>PostScript::File::Functions – Collection of useful PostScript functions</p> <h2>VERSION</h2>
<p>This document describes version 2.23 of PostScript::File::Functions, released October 10, 2015 as part of PostScript-File version 2.23.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PostScript::File;
  my $ps = PostScript::File-&gt;new;
  $ps-&gt;use_functions(qw( setColor showCenter ));
  $ps-&gt;add_to_page("1 setColor\n" .
                   "400 400 (Hello, World!) showCenter\n");</code></pre><h2>DESCRIPTION</h2>
<p>PostScript::File::Functions provides a library of handy PostScript functions that can be used in documents created with PostScript::File. You don't normally use this module directly; PostScript::File's &quot;use_functions&quot; method loads it automatically.</p> <h2>POSTSCRIPT FUNCTIONS</h2> <h3>boxPath</h3>
<pre>  LEFT TOP RIGHT BOTTOM boxPath
</pre>
<p>Given the coordinates of the sides of a box, this creates a new, closed path starting at the bottom right corner, across to the bottom left, up to the top left, over to the top right, and then back to the bottom right.</p> <h3>clipBox</h3>
<pre>   LEFT TOP RIGHT BOTTOM clipBox
</pre>
<p>This clips to the box defined by the coordinates.</p> <h3>drawBox</h3>
<pre>   LEFT TOP RIGHT BOTTOM drawBox
</pre>
<p>This calls boxPath to and then strokes the path using the current pen.</p> <h3>fillBox</h3>
<pre>  LEFT TOP RIGHT BOTTOM COLOR fillBox
</pre>
<p>This fills the path created by boxPath with &quot;COLOR&quot;, which can be anything accepted by setColor.</p> <h3>hLine</h3>
<pre>  WIDTH X Y hline
</pre>
<p>Stroke a horizontal line with the current pen with the left endpoint at position &quot;X, Y&quot;, extending &quot;WIDTH&quot; points rightwards.</p> <h3>setColor</h3>
<pre>  RGB-ARRAY|BW-NUMBER setColor
</pre>
<p>This combines &quot;setgray&quot; and &quot;setrgbcolor&quot; into a single function. You can provide either an array of 3 numbers for &quot;setrgbcolor&quot;, or a single number for &quot;setgray&quot;. The &quot;str&quot; in PostScript::File function was designed to format the parameter to this function.</p> <h3>showCenter</h3>
<pre>  X Y STRING showCenter
</pre>
<p>This prints &quot;STRING&quot; centered horizontally at position X using baseline Y and the current font.</p> <h3>showLeft</h3>
<pre>  X Y STRING showLeft
</pre>
<p>This prints &quot;STRING&quot; left justified at position X using baseline Y and the current font.</p> <h3>showLines</h3>
<pre>  X Y LINES SPACING FUNC showLines
</pre>
<p>This calls &quot;FUNC&quot; for each element of &quot;LINES&quot;, which should be an array of strings. &quot;FUNC&quot; is called with &quot;X Y STRING&quot; on the stack, and it must pop those off. &quot;SPACING&quot; is subtracted from &quot;Y&quot; after every line. &quot;FUNC&quot; will normally be &quot;showCenter&quot;, &quot;showLeft&quot;, or &quot;showRight&quot;.</p> <h3>showRight</h3>
<pre>  X Y STRING showRight
</pre>
<p>This prints &quot;STRING&quot; right justified at position X using baseline Y and the current font.</p> <h3>vLine</h3>
<pre>  HEIGHT X Y vline
</pre>
<p>Stroke a vertical line with the current pen with the bottom endpoint at position &quot;X, Y&quot;, extending &quot;HEIGHT&quot; points upwards.</p> <h2>METHODS</h2>
<p>While you don't normally deal with PostScript::File::Functions objects directly, it is possible. The following methods are available:</p> <h3>new</h3>
<pre>  $funcs = PostScript::File::Functions-&gt;new;
</pre>
<p>The constructor takes no parameters.</p> <h3>add</h3>
<pre>  $funcs-&gt;add('functionRequested', ...);
</pre>
<p>Add one or more functions to the procset to be generated. All dependencies of the requested functions are added automatically. See &quot;POSTSCRIPT FUNCTIONS&quot; for the list of available functions.</p> <h3>add_to_file</h3>
<pre>  $funcs-&gt;add_to_file($ps, $basename);
</pre>
<p>This is short for</p>

<pre>  $ps-&gt;add_procset( $funcs-&gt;generate_procset($basename) );
</pre>
<p>$ps should normally be a PostScript::File object. See &quot;add_procset&quot; in PostScript::File.</p> <h3>generate_procset</h3>
<pre>  ($name, $code, $version) = $funcs-&gt;generate_procset($basename);
</pre>
<p>This collects the requested functions into a block of PostScript code.</p>
<p>$name is a suitable name for the procset, created by appending the ids of the requested functions to $basename. If $basename is omitted, it defaults to the class name with &quot;::&quot; replaced by &quot;_&quot;.</p>
<p>$code is a block of PostScript code that defines the functions. It contains no comments or excess whitespace.</p>
<p>$version is the version number of the procset.</p>
<p>In scalar context, returns $code.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;%s is not an available function&quot;</dt> 
<dd>You requested a function that this version of PostScript::File::Functions doesn't provide.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>PostScript::File::Functions requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-PostScript-File AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=PostScript-File&gt;.</p>
<p>You can follow or contribute to PostScript-File's development at &lt;https://github.com/madsen/postscript-file&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
