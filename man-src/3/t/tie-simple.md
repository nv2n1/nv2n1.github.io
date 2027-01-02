---
title: "Tie::Simple(3)"
name: "tie-simple"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-simple/"
description: "Tie::Simple – Variable ties made easier: much, much, much easier..."
---

<p>Tie::Simple – Variable ties made easier: much, much, much easier...</p> <h2>VERSION</h2>
<p>version 1.04</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tie::Simple;
  tie $scalar, 'Tie::Simple', $data,
      FETCH     =&gt; sub { ... },
      STORE     =&gt; sub { ... };
  tie @array, 'Tie::Simple', $data,
      FETCH     =&gt; sub { ... },
      STORE     =&gt; sub { ... },
      FETCHSIZE =&gt; sub { ... },
      STORESIZE =&gt; sub { ... },
      EXTEND    =&gt; sub { ... },
      EXISTS    =&gt; sub { ... },
      DELETE    =&gt; sub { ... },
      CLEAR     =&gt; sub { ... },
      PUSH      =&gt; sub { ... },
      POP       =&gt; sub { ... },
      SHIFT     =&gt; sub { ... },
      UNSHIFT   =&gt; sub { ... },
      SPLICE    =&gt; sub { ... };
  tie %hash, 'Tie::Simple', $data,
      FETCH     =&gt; sub { ... },
      STORE     =&gt; sub { ... },
      DELETE    =&gt; sub { ... },
      CLEAR     =&gt; sub { ... },
      EXISTS    =&gt; sub { ... },
      FIRSTKEY  =&gt; sub { ... },
      NEXTKEY   =&gt; sub { ... };
  tie *HANDLE, 'Tie::Simple', $data,
      WRITE     =&gt; sub { ... },
      PRINT     =&gt; sub { ... },
      PRINTF    =&gt; sub { ... },
      READ      =&gt; sub { ... },
      READLINE  =&gt; sub { ... },
      GETC      =&gt; sub { ... },
      CLOSE     =&gt; sub { ... };</code></pre><h2>DESCRIPTION</h2>
<p>This module adds the ability to quickly create new types of tie objects without creating a complete class. It does so in such a way as to try and make the programmers life easier when it comes to single-use ties that I find myself wanting to use from time-to-time.</p>
<p>The &quot;Tie::Simple&quot; package is actually a front-end to other classes which really do all the work once tied, but this package does the dwimming to automatically figure out what you're trying to do.</p>
<p>I've tried to make this as intuitive as possible and dependent on other bits of Perl where I can to minimize the need for documentation and to make this extra, extra spiffy.</p> <h2>SIMPLE TYING</h2>
<p>To setup your quick tie, simply start with the typical tie statement on the variable you're tying. You should always tie to the &quot;Tie::Simple&quot; package and not directly to the other packages included with this module as those are only present as helpers (even though they are really the tie classes).</p>
<p>The type of tie depends upon the type of the first argument given to tie. This should be rather obvious from the &quot;SYNOPSIS&quot; above. Therefore, the arguments are:</p>
<dl> 
<dt>1.</dt> 
<dd>The variable to be tied.</dd> 
<dt>2.</dt> 
<dd>The string 'Tie::Simple'.</dd> 
<dt>3.</dt> 
<dd>A scalar value (hereafter called the &quot;local data&quot;).</dd> 
<dt>4.</dt> 
<dd>A list of name/CODE pairs.</dd>
</dl>
<p>At this point, you'll need to have some understanding of tying before you can continue. I suggest looking through perltie.</p>
<p>As you will note in the perltie documentation, every tie package defines functions whose first argument is called &quot;this&quot;. The third argument, local data, will take the place of &quot;this&quot; in all the subroutine calls you define in the name/CODE pair list. Each name should be the name of the function that would be defined for the appropriate tie-type if you were to do a full-blown package definition. The subroutine matched to that name will take the exact arguments specified in the perltie documentation, but instead of &quot;this&quot; it will be given the local data scalar value you set (which could even be &quot;undef&quot; if you don't need it).</p> <h2>TIES CAN BE SIMPLER STILL</h2>
<p>The synopsis above shows the typical subroutines you could define. (I left out the &quot;UNTIE&quot; and &quot;DESTROY&quot; methods, but you may define these if you need them, but be sure to read the perltie documentation on possible caveats.) However, the &quot;SYNOPSIS&quot; is way more complete then you probably need to be in most cases. This is because &quot;Tie::Simple&quot; does it's best to make use of some of the handy Perl built-ins which help with creating tie packages.</p> <h3>SCALARS</h3>
<p>If you are creating a scalar tie, then you can assume all the benefits of being a Tie::Scalar.</p> <h3>ARRAYS</h3>
<p>If you are creating an array tie, then you may assume all the benefits of being a Tie::Array.</p> <h3>HASHES</h3>
<p>If you are creating a hash tie, then you may assume all the benefits of being a Tie::Hash.</p> <h3>HANDLES</h3>
<p>If you are creating a handle tie, then you may assume all the benefits of being a Tie::Handle.</p> <h2>TO DO</h2>
<p>It sure would be nice if you could declare custom @ISA lists, wouldn't it? I'd like to add such a feature, but coming up with some custom &quot;SUPER::&quot; dispatch code or generating new &quot;anonymous&quot; packages are the only ways I can think to do it. I don't really have time to add such a feature just now.</p> <h2>SEE ALSO</h2>
<p>perltie, Tie::Scalar, Tie::Array, Tie::Hash, Tie::Handle</p> <h2>AUTHOR</h2>
<p>Andrew Sterling Hanenkamp &lt;hanenkamp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Qubling Software LLC.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
