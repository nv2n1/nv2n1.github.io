---
title: "Net::IPTrie::Node(3)"
name: "net-iptrie-node"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-iptrie-node/"
description: "Net::IPTrie::Node – Implements attributes and behavior for nodes inside the trie"
---

<p>Net::IPTrie::Node – Implements attributes and behavior for nodes inside the trie</p> <h2>SYNOPSIS</h2>
<pre><code> See Net::IPTrie</code></pre><h2>DESCRIPTION</h2>
<pre> See Net::IPTrie
</pre> <h2>CLASS METHODS</h2> <h3>new - Constructor</h3>
<pre>  Arguments:
    up       - Parent node
    left     - Left child node
    right    - Right child node
    address  - Address string
    prefix   - IP prefix (defaults to host mask)
    iaddress - Integer address
    data     - Scalar (could be a reference to any data structure)
  Returns:
    New Net::IPTrie::Node object
  Examples:
    my $n = Net::IPTrie::Node-&gt;new(up=&gt;$up, address=&gt;&quot;10.0.0.1&quot;)
</pre> <h2>INSTANCE METHODS</h2> <h3>parent - Find closest parent node with IP information</h3>
<pre>  Arguments: 
    None
  Returns:   
    Node object with address, or undef
  Examples:  
    my $parent = $node-&gt;parent;
</pre> <h3>delete - Delete an IP node from the tree</h3>
<pre>  Note: The node is actually emptied, not deleted
  Arguments: 
    None
  Returns:   
    Deleted (empty) Node object
  Examples:    
   my $n = $tr-&gt;find(&quot;10.0.0.1&quot;);
   $n-&gt;delete();
</pre> <h2>AUTHOR</h2>
<p>Carlos Vicente &lt;cvicente@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<pre> Net::IPTrie
</pre> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, Carlos Vicente &lt;cvicente@cpan.org&gt;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
