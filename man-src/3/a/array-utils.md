---
title: "Array::Utils(3)"
name: "array-utils"
section: "3"
letter: "a"
url: "/docs/linux/man/3-array-utils/"
description: "Array::Utils – small utils for array manipulation"
---

<p>Array::Utils – small utils for array manipulation</p> <h2>SYNOPSIS</h2>
<pre><code>        use Array::Utils qw(:all);
        
        my @a = qw( a b c d );
        my @b = qw( c d e f );
        # symmetric difference
        my @diff = array_diff(@a, @b);
        # intersection
        my @isect = intersect(@a, @b);
        
        # unique union
        my @unique = unique(@a, @b);
        
        # check if arrays contain same members
        if ( !array_diff(@a, @b) ) {
                # do something
        }
        
        # get items from array @a that are not in array @b
        my @minus = array_minus( @a, @b );</code></pre><h2>DESCRIPTION</h2>
<p>A small pure-perl module containing list manipulation routines. The module emerged because I was tired to include same utility routines in numerous projects.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;unique&quot;</dt> 
<dd>Returns an array of unique items in the arguments list.</dd> 
<dt>&quot;intersect&quot;</dt> 
<dd>Returns an intersection of two arrays passed as arguments, keeping the order of the second parameter. A nice side effect of this function can be exploited in situations as:  <pre>        @atreides = qw( Leto Paul Alia 'Leto II' );
        @mylist = qw( Alia Leto );
        @mylist = intersect( @mylist, @atreides );  # and @mylist is ordered as Leto,Alia
    </pre> </dd> 
<dt>&quot;array_diff&quot;</dt> 
<dd>Return symmetric difference of two arrays passed as arguments.</dd> 
<dt>&quot;array_minus&quot;</dt> 
<dd>Returns the difference of the passed arrays A and B (only those array elements that exist in A and do not exist in B). If an empty array is returned, A is subset of B. <p>Function was proposed by Laszlo Forro &lt;salmonix@gmail.com&gt;.</p> </dd>
</dl> <h2>BUGS</h2>
<p>None known yet</p> <h2>AUTHOR</h2>
<p>Sergei A. Fedorov &lt;zmij@cpan.org&gt;</p>
<p>I will be happy to have your feedback about the module.</p> <h2>COPYRIGHT</h2>
<p>This module is Copyright (c) 2007 Sergei A. Fedorov. All rights reserved.</p>
<p>You may distribute under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p> <h2>WARRANTY</h2>
<p>This is free software. IT COMES WITHOUT WARRANTY OF ANY KIND.</p>
