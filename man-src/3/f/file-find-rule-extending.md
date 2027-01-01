---
title: "File::Find::Rule::Extending(3)"
name: "file-find-rule-extending"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-rule-extending/"
description: "File::Find::Rule::Extending – the mini-guide to extending File::Find::Rule"
---

<p>File::Find::Rule::Extending – the mini-guide to extending File::Find::Rule</p> <h2>SYNOPSIS</h2>
<pre><code> package File::Find::Rule::Random;
 use strict;
 
 # take useful things from File::Find::Rule
 use base 'File::Find::Rule';
 # and force our crack into the main namespace
 sub File::Find::Rule::random () {
     my $self = shift()-&gt;_force_object;
     $self-&gt;exec( sub { rand &gt; 0.5 } );
 }
 
 1;</code></pre><h2>DESCRIPTION</h2>
<p>File::Find::Rule went down so well with the buying public that everyone wanted to add extra features. With the 0.07 release this became a possibility, using the following conventions.</p> <h3>Declare your package</h3>
<pre> package File::Find::Rule::Random;
 use strict;
</pre> <h3>Inherit methods from File::Find::Rule</h3>
<pre> # take useful things from File::Find::Rule
 use base 'File::Find::Rule';
</pre>
<p><i>Force your madness into the main package</i></p>

<pre> # and force our crack into the main namespace
 sub File::Find::Rule::random () {
     my $self = shift()-&gt;_force_object;
     $self-&gt;exec( sub { rand &gt; 0.5 } );
 }
</pre>
<p>Yes, we're being very cavalier here and defining things into the main File::Find::Rule namespace. This is due to lack of imaginiation on my part - I simply can't find a way for the functional and oo interface to work without doing this or some kind of inheritance, and inheritance stops you using two File::Find::Rule::Foo modules together.</p>
<p>For this reason try and pick distinct names for your extensions. If this becomes a problem then I may institute a semi-official registry of taken names.</p> <h3>Taking no arguments.</h3>
<p>Note the null prototype on random. This is a cheat for the procedural interface to know that your sub takes no arguments, and so allows this to happen:</p>

<pre> find( random =&gt; in =&gt; '.' );
</pre>
<p>If you hadn't declared &quot;random&quot; with a null prototype it would have consumed &quot;in&quot; as a parameter to it, then got all confused as it doesn't know about a '.' rule.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Rule</p>
<p>File::Find::Rule::MMagic was the first extension module, so maybe check that out.</p>
