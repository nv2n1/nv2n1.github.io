---
title: "Set::NestedGroups::Member(3)"
name: "set-nestedgroups-member"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-nestedgroups-member/"
description: "Set::NestedGroup::Member – Set of nested groups"
---

<p>Set::NestedGroup::Member – Set of nested groups</p> <h2>SYNOPSIS</h2>
<pre><code>  use Set::NestedGroup;
  $acl = new Set::NestedGroup;
  $acl-&gt;add('user','group');
  $acl-&gt;add('group','parentgroup');
  $list=$acl-&gt;list();
  for(my $i=0;$i&lt;$list-&gt;rows();$i++){
    my ($member,$group)=$list-&gt;next();
    print "$member=$group\n";   
  }</code></pre><h2>DESCRIPTION</h2>
<p>Set::NestedGroup::Member objects are returns from a Set::NestedGroup object's <b>list()</b> method.</p> <h2>METHODS</h2>
<dl> 
<dt>rows ()</dt> 
<dd>Returns the number of rows this has. May be used to construct a loop to extract all the data.</dd> 
<dt>next ()</dt> 
<dd>Returns a list comprising of the next member &amp; group. Returns undef when the list is exhausted.</dd>
</dl> <h2>AUTHOR</h2>
<p>Alan R. Barclay, gorilla@elaine.drink.com</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Set::NestedGroup</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 73:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 83:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
