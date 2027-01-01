---
title: "Clone::PP(3)"
name: "clone-pp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clone-pp/"
description: "Clone::PP – Recursively copy Perl datatypes"
---

<p>Clone::PP – Recursively copy Perl datatypes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Clone::PP qw(clone);
  
  $item = { 'foo' =&gt; 'bar', 'move' =&gt; [ 'zig', 'zag' ]  };
  $copy = clone( $item );
  $item = [ 'alpha', 'beta', { 'gamma' =&gt; 'vlissides' } ];
  $copy = clone( $item );
  $item = Foo-&gt;new();
  $copy = clone( $item );</code></pre><p>Or as an object method:</p><pre><code>  require Clone::PP;
  push @Foo::ISA, 'Clone::PP';
  
  $item = Foo-&gt;new();
  $copy = $item-&gt;clone();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a general-purpose clone function to make deep copies of Perl data structures. It calls itself recursively to copy nested hash, array, scalar and reference types, including tied variables and objects.</p>
<p>The <b>clone()</b> function takes a scalar argument to copy. To duplicate arrays or hashes, pass them in by reference:</p>

<pre>  my $copy = clone(\@array);    my @copy = @{ clone(\@array) };
  my $copy = clone(\%hash);     my %copy = %{ clone(\%hash) };
</pre>
<p>The <b>clone()</b> function also accepts an optional second parameter that can be used to limit the depth of the copy. If you pass a limit of 0, clone will return the same value you supplied; for a limit of 1, a shallow copy is constructed; for a limit of 2, two layers of copying are done, and so on.</p>

<pre>  my $shallow_copy = clone( $item, 1 );
</pre>
<p>To allow objects to intervene in the way they are copied, the <b>clone()</b> function checks for a couple of optional methods. If an object provides a method named &quot;clone_self&quot;, it is called and the result returned without further processing. Alternately, if an object provides a method named &quot;clone_init&quot;, it is called on the copied object before it is returned.</p> <h2>BUGS</h2>
<p>Some data types, such as globs, regexes, and code refs, are always copied shallowly.</p>
<p>References to hash elements are not properly duplicated. (This is why two tests in t/dclone.t that are marked &quot;todo&quot;.) For example, the following test should succeed but does not:</p>

<pre>  my $hash = { foo =&gt; 1 }; 
  $hash-&gt;{bar} = \{ $hash-&gt;{foo} }; 
  my $copy = clone( \%hash ); 
  $hash-&gt;{foo} = 2; 
  $copy-&gt;{foo} = 2; 
  ok( $hash-&gt;{bar} == $copy-&gt;{bar} );
</pre>
<p>To report bugs via the CPAN web tracking system, go to &quot;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Clone-PP&quot; or send mail to &quot;Dist=Clone-PP#rt.cpan.org&quot;, replacing &quot;#&quot; with &quot;@&quot;.</p> <h2>SEE ALSO</h2>
<p>Clone - a baseclass which provides a &quot;clone()&quot; method.</p>
<p>MooseX::Clone - find-grained cloning for Moose objects.</p>
<p>The &quot;dclone()&quot; function in Storable.</p>
<p>Data::Clone - polymorphic data cloning (see its documentation for what that means).</p>
<p>Clone::Any - use whichever of the cloning methods is available.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Clone-PP&gt;</p> <h2>AUTHOR AND CREDITS</h2>
<p>Developed by Matthew Simon Cavalletto at Evolution Softworks. More free Perl software is available at &quot;www.evoscript.org&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003 Matthew Simon Cavalletto. You may contact the author directly at &quot;evo@cpan.org&quot; or &quot;simonm@cavalletto.org&quot;.</p>
<p>Code initially derived from Ref.pm. Portions Copyright 1994 David Muir Sharnoff.</p>
<p>Interface based by Clone by Ray Finch with contributions from chocolateboy. Portions Copyright 2001 Ray Finch. Portions Copyright 2001 chocolateboy.</p>
<p>You may use, modify, and distribute this software under the same terms as Perl.</p>
