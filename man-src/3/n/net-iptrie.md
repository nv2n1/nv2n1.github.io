---
title: "Net::IPTrie(3)"
name: "net-iptrie"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-iptrie/"
description: "Net::IPTrie – Perl module for building IPv4 and IPv6 address space hierarchies"
---

<p>Net::IPTrie – Perl module for building IPv4 and IPv6 address space hierarchies</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::IPTrie;
    my $tr = Net::IPTrie-&gt;new(version=&gt;4);  # IPv4
    my $n  = $tr-&gt;add(address=&gt;'10.0.0.0', prefix=&gt;8);
    my $a  = $tr-&gt;add(address=&gt;'10.0.0.1', data=&gt;$data) # prefix defaults to 32
    $a-&gt;parent-&gt;address eq $n-&gt;address and print "$a is within $n";
    # Addresses can be provided in integer (decimal) format
    # 10.0.0.7 == 167772167
    my $b = $tr-&gt;add(iaddress=&gt;'167772167', data=&gt;'blah');
    if ( my $c = $tr-&gt;find(address=&gt;"10.0.0.7" ) {
        print $c-&gt;data;  # should print "blah"
    }
   # If the IP does not exist:
   my $d = $tr-&gt;find(address=&gt;"10.0.0.8")
   print $d-&gt;address;  # should print "10.0.0.0", which is the closest parent block</code></pre><h2>DESCRIPTION</h2>
<pre> This module uses a radix tree (or trie) to quickly build the hierarchy of a given address space
 (both IPv4 and IPv6).  This allows the user to perform fast subnet or routing lookups.
 It is implemented exclusively in Perl.
</pre> <h2>CLASS METHODS</h2> <h3>new - Class Constructor</h3>
<pre>  Arguments: 
    Hash with the following keys:
    version - IP version (4|6)
  Returns:   
    New Net::IPTrie object
  Examples:    
    my $tr = Net::IPTrie-&gt;new(version=&gt;4);
</pre> <h2>INSTANCE METHODS</h2> <h3>version - Set or get IP version (4 or 6)</h3>
<pre>  Arguments: 
    IP version (4 or 6) - optional
  Returns:   
    version (4 or 6)
  Examples:  
    print $tr-&gt;version;
</pre> <h3>size - Set or get IP size (32 or 128)</h3>
<pre>  Arguments:   
    Size (32 or 128) - optional
  Returns:     
    Address size in bits (32 or 128)
  Examples:    
    print $tr-&gt;size;
</pre> <h3>find - Find an IP object in the trie</h3>
<pre>    If the given IP does not exist, there are two options:
    a) If the &quot;deep&quot; flag is off, the closest covering IP block is returned. This is
       the default behavior.
    b) If the &quot;deep&quot; flag is on, the node where the searched IP should be inserted is returned.  
       This is basically only useful for the &quot;add&quot; method.
  Arguments: 
    Hash with following keys:
      address  - String (i.e. &quot;10.0.0.1&quot;) address
      iaddress - Integer (i.e. &quot;167772161&quot;) address, IPv4 or IPv6.
      prefix   - Prefix Length (optional  - defaults to host mask)
      deep     - Flag (optional). If not found, return the node where object should be inserted.
  Returns:   
    Net::IPTrie::Node object.  
  Examples:    
    my $n = $tr-&gt;find(&quot;10.0.0.1&quot;, 32);
</pre> <h3>add - Add an IP to the trie</h3>
<pre>  Arguments: 
    Hash with following keys:
      address  - String address, IPv4 or IPv6 (i.e. &quot;10.0.0.1&quot;)  
      iaddress - Integer address, IPv4 or IPv6 (i.e. &quot;167772161&quot;) 
      prefix   - Prefix Length (optional - defaults to host mask)
      data     - Data (optional)
  Returns:   
     New Net::IPTrie::Node object
  Examples:    
    my $n = $tr-&gt;add(address=&gt;&quot;10.0.0.1&quot;, prefix=&gt;32, data=&gt;\$data);
</pre> <h3>traverse - Traverse every node in the tree</h3>
<pre>  Arguments: 
    root - node object (optional - defaults to tree root)
    code - coderef (will be passed the Net::IPTrie::Node object to act upon)
    mode - (depth_first only, for now)
  Returns:   
    Number of actual IP nodes visited
  Examples:    
    # Store all IP nodes in an array, ordered.
    my $list = ();
    my $code = sub { push @$list, shift @_ };
    my $count = $tr-&gt;traverse(code=&gt;$code);
</pre> <h2>AUTHOR</h2>
<p>Carlos Vicente &lt;cvicente@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Net::IPTrie::Node Net::Patricia</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, Carlos Vicente &lt;cvicente@cpan.org&gt;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
