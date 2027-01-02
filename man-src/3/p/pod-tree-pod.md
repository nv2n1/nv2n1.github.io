---
title: "Pod::Tree::Pod(3)"
name: "pod-tree-pod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tree-pod/"
description: "Pod::Tree::Pod – Convert a Pod::Tree back to a POD"
---

<p>Pod::Tree::Pod – Convert a Pod::Tree back to a POD</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Tree::Pod;
  $tree =  Pod::Tree-&gt;new;
    
  $dest =  IO::File-&gt;new;
  $dest = "file.pod";
  $pod  =  Pod::Tree::Pod-&gt;new($tree, $dest);
  $pod-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::Tree::Pod&quot; converts a Pod::Tree back to a POD. The destination is fixed when the object is created. The &quot;translate&quot; method does the actual translation.</p>
<p>For convenience, Pod::Tree::Pod can write the POD to a variety of destinations. The &quot;new&quot; method resolves the <i></i><i>$dest</i><i></i> argument.</p> <h3>Destination resolution</h3>
<p>&quot;Pod::Tree::Pod&quot; can write HTML to either of 2 destinations. &quot;new&quot; resolves <i></i><i>$dest</i><i></i> by checking these things, in order:</p>
<dl> 
<dt>1.</dt> 
<dd>If <i></i><i>$dest</i><i></i> is a reference, then it is taken to be an &quot;IO::File&quot; object that is already open on the file where the POD will be written.</dd> 
<dt>2.</dt> 
<dd>If <i></i><i>$dest</i><i></i> is not a reference, then it is taken to be the name of the file where the POD will be written.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><i></i><i>$pod</i><i></i> = &quot;new&quot; &quot;Pod::Tree::Pod&quot; <i></i><i>$tree</i><i></i>, <i></i><i>$dest</i><i></i></dt> 
<dd>Creates a new &quot;Pod::Tree::Pod&quot; object. <p><i></i><i>$tree</i><i></i> is a &quot;Pod::Tree&quot; object that represents a POD. <i></i><i>$pod</i><i></i> writes the POD to <i></i><i>$dest</i><i></i>. See &quot;Destination resolution&quot; for details.</p> </dd> 
<dt><i></i><i>$pod</i><i></i>-&gt;&quot;translate&quot;</dt> 
<dd>Writes the text of the POD. This method should only be called once.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Pod::Tree::Pod::new: not enough arguments&quot;</dt> 
<dd>(F) &quot;new&quot; called with fewer than 2 arguments.</dd> 
<dt>&quot;Pod::Tree::HTML::new: Can't open $dest: $!&quot;</dt> 
<dd>(F) The destination file couldn't be opened.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>•</dt> 
<dd>The destination doesn't actually have to be an &quot;IO::File&quot; object. It may be any object that has a &quot;print&quot; method.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), &quot;Pod::Tree&quot;, &quot;Pod::Tree::Node&quot;</p> <h2>AUTHOR</h2>
<p>Steven McDougall, swmcd@world.std.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2003 by Steven McDougall. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
