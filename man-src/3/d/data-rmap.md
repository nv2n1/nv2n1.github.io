---
title: "Data::Rmap(3)"
name: "data-rmap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-rmap/"
description: "Data::Rmap – recursive map, apply a block to a data structure"
---

<p>Data::Rmap – recursive map, apply a block to a data structure</p> <h2>SYNOPSIS</h2>
<pre><code> $ perl -MData::Rmap -e 'print rmap { $_ } 1, [2,3], \\4, "\n"'
 1234
 $ perl -MData::Rmap=:all
 rmap_all { print (ref($_) || "?") ,"\n" } \@array, \%hash, \*glob;
 # OUTPUT (Note: a GLOB always has a SCALAR, hence the last two items)
 # ARRAY
 # HASH
 # GLOB
 # SCALAR
 # ?
 # Upper-case your leaves in-place
 $array = [ "a", "b", "c" ];
 $hash  = { key =&gt; "a value" };
 rmap { $_ = uc $_; } $array, $hash;
 use Data::Dumper; $Data::Dumper::Terse=1; $Data::Dumper::Indent=0;
 print Dumper($array), " ", Dumper($hash), "\n";
 # OUTPUT
 # ['A','B','C'] {'key' =&gt; 'A VALUE'}
 # Simple array dumper.
 # Uses $self-&gt;recurse method to alter traversal order
 ($dump) = rmap_to {
    return "'$_'" unless ref($_); # scalars are quoted and returned
    my $self = shift;
    # use $self-&gt;recurse to grab results and wrap them
    return '[ ' . join(', ', $self-&gt;recurse() ) . ' ]';
  } ARRAY|VALUE,  [ 1, [ 2, [ [ 3 ], 4 ] ], 5 ];
 print "$dump\n";
 # OUTPUT
 # [ '1', [ '2', [ [ '3' ], '4' ] ], '5' ]</code></pre><h2>DESCRIPTION</h2>
<pre> rmap BLOCK LIST
</pre>
<p>Recursively evaluate a BLOCK over a list of data structures (locally setting $_ to each element) and return the list composed of the results of such evaluations. $_ can be used to modify the elements.</p>
<p>Data::Rmap currently traverses HASH, ARRAY, SCALAR and GLOB reference types and ignores others. Depending on which rmap_* wrapper is used, the BLOCK is called for only scalar values, arrays, hashes, references, all elements or a customizable combination.</p>
<p>The list of data structures is traversed pre-order in a depth-first fashion. That is, the BLOCK is called for the container reference before is it called for it's elements (although see &quot;recurse&quot; below for post-order). The values of a hash are traversed in the usual &quot;values&quot; order which may affect some applications.</p>
<p>If the &quot;cut&quot; subroutine is called in the BLOCK then the traversal stops for that branch, say if you &quot;cut&quot; an array then the code is never called for it's elements (or their sub-elements). To simultaneously return values and cut, simply pass the return list to cut: &quot;cut('add','to','returned');&quot;</p>
<p>The first parameter to the BLOCK is an object which maintains the state of the traversal. Methods available on this object are described in &quot;State Object&quot; below.</p> <h2>EXPORTS</h2>
<p>By default:</p>

<pre> rmap, rmap_all, cut
</pre>
<p>Optionally:</p>

<pre> rmap_scalar rmap_hash rmap_array rmap_code rmap_ref rmap_to
 :types =&gt; [ qw(NONE VALUE HASH ARRAY SCALAR REF CODE ALL) ],
 :all =&gt; ... # everything
</pre> <h2>Functions</h2>
<p>The various names are just wrappers which select when to call the code BLOCK. rmap_all always calls it, the others are more selective while rmap_to takes an extra parameter permitting you to provide selection criteria. Furthermore, you can always just rmap_all and skip nodes which are not of interest.</p>
<dl> 
<dt>rmap_to { ... } $want, @data_structures;</dt> 
<dd>Most general first. <p>Recurse the @data_structures and apply the BLOCK to elements selected by $want. The $want parameter is the bitwise &quot;or&quot; of whatever types you choose (imported with :types):</p>  <pre> VALUE  - non-reference scalar, eg. 1
 HASH   - hash reference
 ARRAY  - array reference
 SCALAR - scalar reference, eg. \1
 REF    - higher-level reference, eg. \\1, \\{}
          B&lt;NOT&gt; any reference type, see &lt;Scalar::Util&gt;'s reftype:
          perl -MScalar::Util=reftype -le 'print map reftype($_), \1, \\1'
 GLOB   - glob reference, eg. \*x
          (scalar, hash and array recursed, code too as of 0.63)
 ALL    - all of the above (not CODE)
 CODE   - code references (as of 0.63)
 NONE   - none of the above
    </pre> <p>So to call the block for arrays and scalar values do:</p>  <pre> use Data::Rmap ':all';         # or qw(:types rmap_to)
 rmap { ... } ARRAY|VALUE, @data_structures;
    </pre> <p>(ALL | CODE) and (ALL &amp; !GLOB) might also be handy.</p> <p>The remainder of the wrappers are given in terms of the $want for rmap_to.</p> </dd> 
<dt>rmap { ... } @list;</dt> 
<dd>Recurse and call the BLOCK on non-reference scalar values. $want = VALUE</dd> 
<dt>rmap_all BLOCK LIST</dt> 
<dd>Recurse and call the BLOCK on everything. $want = ALL</dd> 
<dt>rmap_scalar { ... } @list</dt> 
<dd>Recurse and call the BLOCK on non-collection scalars. $want = VALUE|SCALAR|REF</dd> 
<dt>rmap_hash</dt> 
<dd>Recurse and call the BLOCK on hash refs. $want = HASH</dd> 
<dt>rmap_array</dt> 
<dd>Recurse and call the BLOCK on array refs. $want = ARRAY</dd> 
<dt>rmap_code</dt> 
<dd>Recurse and call the BLOCK on code refs. $want = CODE</dd> 
<dt>rmap_ref</dt> 
<dd>Recurse and call the BLOCK on all &quot;normal&quot; references: $want = HASH|ARRAY|SCALAR|REF <p>Note: rmap_ref isn't the same as rmap_to {} REF</p> </dd> 
<dt>cut(@list)</dt> 
<dd>Don't traverse sub-elements and return the @list immediately. For example, if $_ is an ARRAY reference, then the array's elements are not traversed. <p>If there's two paths to an element, both will need to be cut.</p> </dd>
</dl> <h2>State Object</h2>
<p>The first parameter to the BLOCK is an object which maintains most of the traversal state (except current node, which is $_). <i>You will ignore it most of the time</i>. The &quot;recurse&quot; method may be useful. Other methods should only be used in throw away tools, see TODO</p>
<p>Methods:</p>
<dl> 
<dt>recurse</dt> 
<dd>Process child nodes of $_ now and return the result. <p>This makes it easier to perform post-order and in-order processing of a structure. Note that since the same &quot;seen list&quot; is used, the child nodes aren't reprocessed.</p> </dd> 
<dt>code</dt> 
<dd>The code reference of the BLOCK itself. Possible useful in some situations.</dd> 
<dt>seen</dt> 
<dd>Reference to the HASH used to track where we have visited. You may want to modify it in some situations (though I haven't yet). Beware circular references. The (current) convention used for the key is in the source.</dd> 
<dt>want</dt> 
<dd>The $want state described in rmap_to.</dd>
</dl> <h2>EXAMPLES</h2>
<pre> # command-line play
 $ perl -MData::Rmap -le 'print join &quot;:&quot;, rmap { $_ } 1,2,[3..5],\\6'
 1:2:3:4:5:6
 # Linearly number questions on a set of pages
 my $qnum = 1;
 rmap_hash {
     $_-&gt;{qnum} = $qnum++ if($_-&gt;{qn});
 } @pages;
 # Grep recursively, finding ALL objects
 use Scalar::Util qw(blessed);
 my @objects = rmap_ref {
     blessed($_) ? $_ : ();
 } $data_structure;
 # Grep recursively, finding public objects (note the cut)
 use Scalar::Util qw(blessed);
 my @objects = rmap_ref {
     blessed($_) ?  cut($_) : ();
 } $data_structure;
 # Return a modified structure
 # (result flattening means we must cheat by cloning then modifying)
 use Storable qw(dclone);
 use Lingua::EN::Numbers::Easy;
 $words = [ 1, \2, { key =&gt; 3 } ];
 $nums = dclone $words;
 rmap { $_ = $N{$_} || $_ } $nums;
 # Make an assertion about a structure
 use Data::Dump;
 rmap_ref {
    blessed($_) &amp;&amp; $_-&gt;isa('Question') &amp;&amp; defined($_-&gt;name)
        or die &quot;Question doesn't have a name:&quot;, dump($_);
 } @pages;
 # Traverse a tree using localize state
 $tree = [
     one =&gt;
     two =&gt;
     [
         three_one =&gt;
         three_two =&gt;
         [
             three_three_one =&gt;
         ],
         three_four =&gt;
     ],
     four =&gt;
     [
         [
             five_one_one =&gt;
         ],
     ],
 ];
 @path = ('q');
 rmap_to {
     if(ref $_) {
         local(@path) = (@path, 1); # ARRAY adds a new level to the path
         $_[0]-&gt;recurse(); # does stuff within local(@path)'s scope
     } else {
         print join('.', @path), &quot; = $_ \n&quot;; # show the scalar's path
     }
     $path[-1]++; # bump last element (even when it was an aref)
 } ARRAY|VALUE, $tree;
 # OUTPUT
 # q.1 = one
 # q.2 = two
 # q.3.1 = three_one
 # q.3.2 = three_two
 # q.3.3.1 = three_three_one
 # q.3.4 = three_four
 # q.4 = four
 # q.5.1.1 = five_one_one
 # replace CODE with &quot;&lt;CODE&gt;&quot;
 $ perl -MData::Rmap=:all -E 'say join &quot;:&quot;, rmap_code { &quot;&lt;CODE&gt;&quot; } sub{},sub{}'
 &lt;CODE&gt;:&lt;CODE&gt;
 # look inside code refs with PadWalker
 $ perl -MData::Rmap=:all -MSub::Identify=:all -MPadWalker=:all -MSub::Name
   use 5.10.0;
   my $s = sub {}; sub A::a { $s };
   say join &quot;, &quot;,
    rmap_code {
        sub_fullname($_),                       # name string
        map { $_[0]-&gt;recurse } closed_over($_)  # then recurse the sub innards
    } \*A::a, subname b =&gt; sub { $s };
   # A::a, main::__ANON__, main::b
</pre> <h2>Troubleshooting</h2>
<p>Beware comma after block:</p>

<pre> rmap { print }, 1..3;
               ^-------- bad news, you get an empty list:
 rmap(sub { print $_; }), 1..3;
</pre>
<p>If you don't import a function, perl's confusion may produce:</p>

<pre> $ perl -MData::Rmap -le 'rmap_scalar { print } 1'
 Can't call method &quot;rmap_scalar&quot; without a package or object reference...
 $ perl -MData::Rmap -le 'rmap_scalar { $_++ } 1'
 Can't call method &quot;rmap_scalar&quot; without a package or object reference...
</pre>
<p>If there's two paths to an element, both will need to be cut.</p>
<p>If there's two paths to an element, one will be taken randomly when there is an intervening hash.</p>
<p>Autovivification can lead to &quot;Deep recursion&quot; warnings if you test &quot;exists $_-&gt;{this}{that}&quot; instead of &quot;exists $_-&gt;{this} &amp;&amp; exists $_-&gt;{this}{that}&quot; as you may follow a long chain of &quot;this&quot;s Alternatively use the &quot;no autovivification&quot; pragma to avoid this problem.</p> <h2>TODO</h2>
<p>put for @_ in wrapper to allow parameters in a different wrapper, solve localizing problem.</p>
<p>Store custom localized data about the traversal. Seems too difficult and ugly when compare to doing it at the call site. Should support multiple reentrancy so avoid the symbol table.</p>
<p>&quot;rmap_args { } $data_structure, @args&quot; form to pass parameters. Could potentially help localizing needs. (Maybe only recurse last item)</p>
<p>Benchmark. Use array based object and/or direct access internally.</p>
<p>Think about permitting different callback for different types. The prototype syntax is a bit too flaky....</p>
<p>Ensure that no memory leaks are possible, leaking the closure.</p> <h2>SEE ALSO</h2>
<p>map, grep, Storable's dclone, Scalar::Util's reftype and blessed</p>
<p>Faint traces of treemap:</p>

<pre> http://www.perlmonks.org/index.pl?node_id=60829
</pre>
<p>Update: various alternatives have appear over the years, Data::Visitor has a list.</p> <h2>AUTHOR</h2>
<p>Brad Bowman &lt;rmap@bereft.net&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2004- Brad Bowman (&lt;rmap@bereft.net&gt;). All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic and perlgpl.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
