---
title: "Perl::Critic::Policy::Plicease::ProhibitArrayAssignAref(3)"
name: "perl-critic-policy-plicease-prohibitarrayassignaref"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-plicease-prohibitarrayassignaref/"
description: "Perl::Critic::Policy::Plicease::ProhibitArrayAssignAref – Don't assign an anonymous arrayref to an array"
---

<p>Perl::Critic::Policy::Plicease::ProhibitArrayAssignAref – Don't assign an anonymous arrayref to an array</p> <h2>VERSION</h2>
<p>version 100.00</p> <h2>DESCRIPTION</h2>
<p>This policy is a fork of Perl::Critic::Policy::ValuesAndExpressions::ProhibitArrayAssignAref. It differs from the original by not having a dependency on List::MoreUtils. It is unfortunately still licensed as GPL3.</p>
<p>It asks you not to assign an anonymous arrayref to an array</p>

<pre>    @array = [ 1, 2, 3 ];       # bad
</pre>
<p>The idea is that it's rather unclear whether an arrayref is intended, or might have meant to be a list like</p>

<pre>    @array = ( 1, 2, 3 );
</pre>
<p>This policy is under the &quot;bugs&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic) for the chance &quot;[]&quot; is a mistake, and since even if it's correct it will likely make anyone reading it wonder.</p>
<p>A single arrayref can still be assigned to an array, but with parens to make it clear,</p>

<pre>    @array = ( [1,2,3] );       # ok
</pre>
<p>Dereferences or array and hash slices (see &quot;Slices&quot; in perldata) are recognised as an array target and treated similarly,</p>

<pre>    @$ref = [1,2,3];            # bad assign to deref
    @{$ref} = [1,2,3];          # bad assign to deref
    @x[1,2,3] = ['a','b','c'];  # bad assign to array slice
    @x{'a','b'} = [1,2];        # bad assign to hash slice
</pre> <h3>List Assignment Parens</h3>
<p>This policy is not a blanket requirement for &quot;()&quot; parens on array assignments. It's normal and unambiguous to have a function call or &quot;grep&quot; etc without parens.</p>

<pre>    @array = foo();                    # ok
    @array = grep {/\.txt$/} @array;   # ok
</pre>
<p>The only likely problem from lack of parens in such cases is that the &quot;,&quot; comma operator has lower precedence than &quot;=&quot; (see perlop), so something like</p>

<pre>    @array = 1,2,3;   # oops, not a list
</pre>
<p>means</p>

<pre>    @array = (1);
    2;
    3;
</pre>
<p>Normally the remaining literals in void context provoke a warning from Perl itself.</p>
<p>An intentional single element assignment is quite common as a statement, for instance</p>

<pre>    @ISA = 'My::Parent::Class';   # ok
</pre>
<p>And for reference the range operator precedence is high enough,</p>

<pre>    @array = 1..10;               # ok
</pre>
<p>But of course parens are needed if concatenating some disjoint ranges with the comma operator,</p>

<pre>    @array = (1..5, 10..15);      # parens needed
</pre>
<p>The &quot;qw&quot; form gives a list too</p>

<pre>    @array = qw(a b c);           # ok
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>Perl::Critic</dt> 
 
<dt>Perl::Critic::Policy::ValuesAndExpressions::ProhibitArrayAssignAref</dt> 

</dl> <h2>HOME PAGE</h2>
<dl> 
<dt>&lt;https://github.com/uperl/Perl-Critic-Policy-Plicease-ProhibitArrayAssignAref&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Policy-Plicease-ProhibitArrayAssignAref is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Policy-Plicease-ProhibitArrayAssignAref is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Policy-Plicease-ProhibitArrayAssignAref. If not, see &lt;http://www.gnu.org/licenses&gt;.</p> <h2>AUTHOR</h2>
<p>Original author: Kevin Ryde</p>
<p>Current maintainer: Graham Ollis &lt;plicease@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011-2021 by Kevin Ryde.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
