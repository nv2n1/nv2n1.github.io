---
title: "Tie::RefHash::Weak(3)"
name: "tie-refhash-weak"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-refhash-weak/"
description: "Tie::RefHash::Weak – A Tie::RefHash subclass with weakened references in the keys."
---

<p>Tie::RefHash::Weak – A Tie::RefHash subclass with weakened references in the keys.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Tie::RefHash::Weak;
        tie my %h, 'Tie::RefHash::Weak';
        # OR:
        use Tie::RefHash::Weak 'fieldhash';
        fieldhash my %h;
        { # new scope
                my $val = "foo";
                $h{\$val} = "bar"; # key is weak ref
        
                print join(", ", keys %h); # contains \$val, returns regular reference
        }
        # $val goes out of scope, refcount goes to zero
        # weak references to \$val are now undefined
        keys %h; # no longer contains \$val
        # see also Tie::RefHash</code></pre><h2>DESCRIPTION</h2>
<p>The Tie::RefHash module can be used to access hashes by reference. This is useful when you index by object, for example.</p>
<p>The problem with Tie::RefHash, and cross indexing, is that sometimes the index should not contain strong references to the objecs. Tie::RefHash's internal structures contain strong references to the key, and provide no convenient means to make those references weak.</p>
<p>This subclass of Tie::RefHash has weak keys, instead of strong ones. The values are left unaltered, and you'll have to make sure there are no strong references there yourself.</p> <h2>FUNCTIONS</h2>
<p>For compatibility with Hash::Util::FieldHash, this module will, upon request, export the following two functions. You may also write &quot;use Tie::RefHash::Weak ':all'&quot;.</p>
<dl> 
<dt>fieldhash %hash</dt> 
<dd>This ties the hash and returns a reference to it.</dd> 
<dt>fieldhashes \%hash1, \%hash2 ...</dt> 
<dd>This ties each hash that is passed to it as a reference. It returns the list of references in list context, or the number of hashes in scalar context.</dd>
</dl> <h2>THREAD SAFETY</h2>
<p>Tie::RefHash version 1.32 and above have correct handling of threads (with respect to changing reference addresses). If your module requires Tie::RefHash::Weak to be thread aware you need to depend on both Tie::RefHash::Weak and Tie::RefHash version 1.32 (or later).</p>
<p>Version 0.02 and later of Tie::RefHash::Weak depend on a thread-safe version of Tie::RefHash anyway, so if you are using the latest version this should already be taken care of for you.</p> <h2>5.10.0 COMPATIBILITY</h2>
<p>Due to a minor change in Perl 5.10.0 a bug in the handling of magic freeing was uncovered causing segmentation faults.</p>
<p>This has been patched but not released yet, as of 0.08.</p> <h2>CAVEAT</h2>
<p>You can use an LVALUE reference (such as &quot;\substr ...&quot;) as a hash key, but due to a bug in perl (see &lt;http://rt.perl.org/rt3/Public/Bug/Display.html?id=46943&gt;) it might not be possible to weaken a reference to it, in which case the hash element will never be deleted automatically.</p> <h2>AUTHORS</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>some maintenance by Hans Dieter Pearcey &lt;hdp@pobox.com&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<pre>        Copyright (c) 2004 Yuval Kogman. All rights reserved
        This program is free software; you can redistribute
        it and/or modify it under the same terms as Perl itself.
</pre> <h2>SEE ALSO</h2>
<p>Tie::RefHash, Class::DBI (the live object cache), &quot;Perl_magic_killbackrefs&quot; in mg.c</p>
