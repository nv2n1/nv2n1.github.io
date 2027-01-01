---
title: "PPI::Transform::UpdateCopyright(3)"
name: "ppi-transform-updatecopyright"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppi-transform-updatecopyright/"
description: "PPI::Transform::UpdateCopyright – Demonstration PPI::Transform class"
---

<p>PPI::Transform::UpdateCopyright – Demonstration PPI::Transform class</p> <h2>SYNOPSIS</h2>
<pre><code>  my $transform = PPI::Transform::UpdateCopyright-&gt;new(
      name =&gt; 'Adam Kennedy'
  );
  
  $transform-&gt;file('Module.pm');</code></pre><h2>DESCRIPTION</h2>
<p><b>PPI::Transform::UpdateCopyright</b> provides a demonstration of a typical PPI::Transform class.</p>
<p>This class implements a document transform that will take the name of an author and update the copyright statement to refer to the current year, if it does not already do so.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $transform = PPI::Transform::UpdateCopyright-&gt;new(
      name =&gt; 'Adam Kennedy'
  );
</pre>
<p>The &quot;new&quot; constructor creates a new transform object for a specific author. It takes a single &quot;name&quot; parameter that should be the name (or longer string) for the author.</p>
<p>Specifying the name is required to allow the changing of a subset of copyright statements that refer to you from a larger set in a file.</p> <h3>name</h3>
<p>The &quot;name&quot; accessor returns the author name that the transform will be searching for copyright statements of.</p> <h2>TO DO</h2>
<p>- May need to overload some methods to forcefully prevent Document objects becoming children of another Node.</p> <h2>SUPPORT</h2>
<p>See the support section in the main module.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2011 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
