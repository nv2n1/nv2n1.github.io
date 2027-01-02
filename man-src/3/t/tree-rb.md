---
title: "Tree::RB(3)"
name: "tree-rb"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tree-rb/"
description: "Tree::RB – Perl implementation of the Red/Black tree, a type of balanced binary search tree."
---

<p>Tree::RB – Perl implementation of the Red/Black tree, a type of balanced binary search tree.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tree::RB;
    my $tree = Tree::RB-&gt;new;
    $tree-&gt;put('France'  =&gt; 'Paris');
    $tree-&gt;put('England' =&gt; 'London');
    $tree-&gt;put('Hungary' =&gt; 'Budapest');
    $tree-&gt;put('Ireland' =&gt; 'Dublin');
    $tree-&gt;put('Egypt'   =&gt; 'Cairo');
    $tree-&gt;put('Germany' =&gt; 'Berlin');
    $tree-&gt;put('Alaska' =&gt; 'Anchorage'); # D'oh! Alaska isn't a Country
    $tree-&gt;delete('Alaska');
    print scalar $tree-&gt;get('Ireland'); # 'Dublin'
    print $tree-&gt;size; # 6
    print $tree-&gt;min-&gt;key; # 'Egypt' 
    print $tree-&gt;max-&gt;key; # 'Ireland' 
    print $tree-&gt;nth(0)-&gt;key;  # 'Egypt' 
    print $tree-&gt;nth(-1)-&gt;key; # 'Ireland' 
    # print items, ordered by key
    my $it = $tree-&gt;iter;
    while(my $node = $it-&gt;next) {
        printf "key = %s, value = %s\n", $node-&gt;key, $node-&gt;val;
    }
    # print items in reverse order
    $it = $tree-&gt;rev_iter;
    while(my $node = $it-&gt;next) {
        printf "key = %s, value = %s\n", $node-&gt;key, $node-&gt;val;
    }
    # Hash interface
    tie my %capital, 'Tree::RB';
    # or do this to store items in descending order 
    tie my %capital, 'Tree::RB', sub { $_[1] cmp $_[0] };
    $capital{'France'}  = 'Paris';
    $capital{'England'} = 'London';
    $capital{'Hungary'} = 'Budapest';
    $capital{'Ireland'} = 'Dublin';
    $capital{'Egypt'}   = 'Cairo';
    $capital{'Germany'} = 'Berlin';
    # print items in order
    while(my ($key, $val) = each %capital) {
        printf "key = $key, value = $val\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is a Perl implementation of the Red/Black tree, a type of balanced binary search tree.</p>
<p>A tied hash interface is also provided to allow ordered hashes to be used.</p>
<p>See the Wikipedia article at &lt;http://en.wikipedia.org/wiki/Red-black_tree&gt; for further information about Red/Black trees.</p> <h2>INTERFACE</h2> <h3>new([CODEREF])</h3>
<p>Creates and returns a new tree. If a reference to a subroutine is passed to <b>new()</b>, the subroutine will be used to override the tree's default lexical ordering and provide a user a defined ordering.</p>
<p>This subroutine should be just like a comparator subroutine used with sort, except that it doesn't do the $a, $b trick.</p>
<p>For example, to get a case insensitive ordering</p>

<pre>    my $tree = Tree::RB-&gt;new(sub { lc $_[0] cmp lc $_[1]});
    $tree-&gt;put('Wall'  =&gt; 'Larry');
    $tree-&gt;put('Smith' =&gt; 'Agent');
    $tree-&gt;put('mouse' =&gt; 'micky');
    $tree-&gt;put('duck'  =&gt; 'donald');
    my $it = $tree-&gt;iter;
    while(my $node = $it-&gt;next) {
        printf &quot;key = %s, value = %s\n&quot;, $node-&gt;key, $node-&gt;val;
    }
</pre> <h3>resort(CODEREF)</h3>
<p>Changes the ordering of nodes within the tree. The new ordering is specified by a comparator subroutine which must be passed to <b>resort()</b>.</p>
<p>See &quot;new&quot; for further information about the comparator.</p> <h3><b>size()</b></h3>
<p>Returns the number of nodes in the tree.</p> <h3><b>root()</b></h3>
<p>Returns the root node of the tree. This will either be undef if no nodes have been added to the tree, or a Tree::RB::Node object. See the Tree::RB::Node manual page for details on the Node object.</p> <h3><b>min()</b></h3>
<p>Returns the node with the minimal key.</p> <h3><b>max()</b></h3>
<p>Returns the node with the maximal key.</p> <h3>nth(INDEX)</h3>
<p>Returns the node at the given (zero based) index, or undef if there is no node at that index. Negative indexes can be used, with -1 indicating the last node, -2 the penultimate node and so on.</p> <h3>lookup(KEY, [MODE])</h3>
<p>When called in scalar context, lookup(KEY) returns the value associated with KEY.</p>
<p>When called in list context, lookup(KEY) returns a list whose first element is the value associated with KEY, and whose second element is the node containing the key/value.</p>
<p>An optional MODE parameter can be passed to <b>lookup()</b> to influence which key is returned.</p>
<p>The values of MODE are constants that are exported on demand by Tree::RB</p>

<pre>    use Tree::RB qw[LUEQUAL LUGTEQ LULTEQ LUGREAT LULESS LUNEXT LUPREV];
</pre>
<dl> 
<dt>LUEQUAL</dt> 
<dd>This is the default mode. Returns the node exactly matching the key, or &quot;undef&quot; if not found.</dd> 
<dt>LUGTEQ</dt> 
<dd>Returns the node exactly matching the specified key, if this is not found then the next node that is greater than the specified key is returned.</dd> 
<dt>LULTEQ</dt> 
<dd>Returns the node exactly matching the specified key, if this is not found then the next node that is less than the specified key is returned.</dd> 
<dt>LUGREAT</dt> 
<dd>Returns the node that is just greater than the specified key - not equal to. This mode is similar to LUNEXT except that the specified key need not exist in the tree.</dd> 
<dt>LULESS</dt> 
<dd>Returns the node that is just less than the specified key - not equal to. This mode is similar to LUPREV except that the specified key need not exist in the tree.</dd> 
<dt>LUNEXT</dt> 
<dd>Looks for the key specified, if not found returns &quot;undef&quot;. If the node is found returns the next node that is greater than the one found (or &quot;undef&quot; if there is no next node). <p>This can be used to step through the tree in order.</p> </dd> 
<dt>LUPREV</dt> 
<dd>Looks for the key specified, if not found returns &quot;undef&quot;. If the node is found returns the previous node that is less than the one found (or &quot;undef&quot; if there is no previous node). <p>This can be used to step through the tree in reverse order.</p> </dd>
</dl> <h3>get(KEY)</h3>
<p><b>get()</b> is an alias for <b>lookup()</b>.</p> <h3>iter([KEY])</h3>
<p>Returns an iterator object that can be used to traverse the tree in order.</p>
<p>The iterator object supports a 'next' method that returns the next node in the tree or undef if all of the nodes have been visited.</p>
<p>See the synopsis for an example.</p>
<p>If a key is supplied, the iterator returned will traverse the tree in order starting from the node with key greater than or equal to the specified key.</p>

<pre>    $it = $tree-&gt;iter('France');
    my $node = $it-&gt;next;
    print $node-&gt;key; # -&gt; 'France'
</pre> <h3>rev_iter([KEY])</h3>
<p>Returns an iterator object that can be used to traverse the tree in reverse order.</p>
<p>If a key is supplied, the iterator returned will traverse the tree in order starting from the node with key less than or equal to the specified key.</p>

<pre>    $it = $tree-&gt;rev_iter('France');
    my $node = $it-&gt;next;
    print $node-&gt;key; # -&gt; 'France'
    $it = $tree-&gt;rev_iter('Finland');
    my $node = $it-&gt;next;
    print $node-&gt;key; # -&gt; 'England'
</pre> <h3>hseek(KEY, [{-reverse =&gt; 1|0}])</h3>
<p>For tied hashes, determines the next entry to be returned by each.</p>

<pre>    tie my %capital, 'Tree::RB';
    $capital{'France'}  = 'Paris';
    $capital{'England'} = 'London';
    $capital{'Hungary'} = 'Budapest';
    $capital{'Ireland'} = 'Dublin';
    $capital{'Egypt'}   = 'Cairo';
    $capital{'Germany'} = 'Berlin';
    tied(%capital)-&gt;hseek('Germany');
    ($key, $val) = each %capital;
    print &quot;$key, $val&quot;; # -&gt; Germany, Berlin
</pre>
<p>The direction of iteration can be reversed by passing a hashref with key '-reverse' and value 1 to hseek after or instead of KEY, e.g. to iterate over the hash in reverse order:</p>

<pre>    tied(%capital)-&gt;hseek({-reverse =&gt; 1});
    $key = each %capital;
    print $key; # -&gt; Ireland
</pre>
<p>The following calls are equivalent</p>

<pre>    tied(%capital)-&gt;hseek('Germany', {-reverse =&gt; 1});
    tied(%capital)-&gt;hseek({-key =&gt; 'Germany', -reverse =&gt; 1});
</pre> <h3>put(KEY, VALUE)</h3>
<p>Adds a new node to the tree.</p>
<p>The first argument is the key of the node, the second is its value.</p>
<p>If a node with that key already exists, its value is replaced with the given value and the old value is returned. Otherwise, undef is returned.</p> <h3>delete(KEY)</h3>
<p>If the tree has a node with the specified key, that node is deleted from the tree and returned, otherwise &quot;undef&quot; is returned.</p> <h2>DEPENDENCIES</h2>
<p>enum</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Please report any bugs or feature requests via the GitHub web interface at &lt;https://github.com/arunbear/perl5-red-black-tree/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Arun Prasad &quot;&lt;arunbear@cpan.org&gt;&quot;</p>
<p>Some documentation has been borrowed from Benjamin Holzman's Tree::RedBlack and Damian Ivereigh's libredblack (&lt;http://libredblack.sourceforge.net/&gt;).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks for bug reports go to Anton Petrusevich, Wes Thompson, Petre Mierlutiu, Tomer Vromen, Christopher Gurnee and Ole Bjorn Hessen.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Arun Prasad &quot;&lt;arunbear@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
