---
title: "Data::Swap(3)"
name: "data-swap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-swap/"
description: "Data::Swap – Swap type and contents of variables"
---

<p>Data::Swap – Swap type and contents of variables</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Swap;
    my $p = [];
    my $q = {};
    print "$p $q\n";            # ARRAY(0x965cc) HASH(0x966b0)
    swap $p, $q;                # swap referenced variables
    print "$p $q\n";            # HASH(0x965cc) ARRAY(0x966b0)
    my $x = {};
    my $y = $x;                 # $x and $y reference same var
    swap $x, [1, 2, 3];         # swap referenced var with an array
    print "@$y\n";              # 1 2 3
    use Data::Swap 'deref';
    my @refs = (\$x, \@y);
    $_++ for deref @refs;       # dereference a list of references
    # Note that I omitted \%z from the @refs because $_++ would fail 
    # on a key, but deref does work on hash-refs too of course.</code></pre><h2>DESCRIPTION</h2>
<p>This module allows you to swap the contents of two referenced variables, even if they have different types.</p>
<p>The main application is to change the base type of an object after it has been created, for example for dynamic loading of data structures:</p>

<pre>    swap $self, bless $replacement, $newclass;
</pre>
<p>This module additionally contain the function &quot;deref&quot; which acts like a generic list-dereferencing operator.</p> <h2>FUNCTIONS</h2> <h3>swap <i>REF1</i>, <i>REF2</i></h3>
<p>Swaps the contents (and if necessary, type) of two referenced variables.</p> <h3>deref <i>LIST</i></h3>
<p>Dereferences a list of scalar refs, array refs and hash refs. Mainly exists because you can't use &quot;map&quot; for this application, as it makes copies of the dereferenced values.</p> <h2>KNOWN ISSUES</h2>
<p>You can't &quot;swap&quot; an overloaded object with a non-overloaded one, unless you use Perl 5.10 or later.</p>
<p>Also, don't use &quot;swap&quot; to change the type of a directly accessible variable -- like &quot;swap \$x, \@y&quot;. That's just asking for segfaults. Unfortunately there is no good way for me to detect and prevent this.</p> <h2>AUTHOR</h2>
<p>Matthijs van Duin &lt;xmath@cpan.org&gt;</p>
<p>Copyright (C) 2003, 2004, 2007, 2008 Matthijs van Duin. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
