---
title: "Text::vCard::Node(3)"
name: "text-vcard-node"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-vcard-node/"
description: "Text::vCard::Node – Object for each node (line) of a vCard"
---

<p>Text::vCard::Node – Object for each node (line) of a vCard</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::vCard::Node;
  my %data = (
    'param' =&gt; {
      'HOME,PREF' =&gt; 'undef',
    },
    'value' =&gt; ';;First work address - street;Work city;London;Work PostCode;CountryName',
  );
  my $node = Text::vCard::Node-&gt;new({
    node_type =&gt; 'address', # Auto upper cased
    fields =&gt; ['po_box','extended','street','city','region','post_code','country'],
    data =&gt; \%data,
  });</code></pre><h2>DESCRIPTION</h2>
<p>Package used by Text::vCard so that each element: ADR, N, TEL etc are objects.</p>
<p>You should not need to use this module directly, Text::vCard does it all for you.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  my $node = Text::vCard::Node-&gt;new({
    node_type =&gt; 'address', # Auto upper cased
    fields =&gt; \['po_box','extended','street','city','region','post_code','country'],
    data =&gt; \%data,
  });
</pre> <h3><b>value()</b></h3>
<pre>  # Get the value for a standard single value node 
  my $value = $node-&gt;value();
  # Or set the value
  $node-&gt;value('New value');
</pre> <h3><b>other()</b>'s</h3>
<pre>  # The fields supplied in the conf area also methods.  
  my $po_box = $node-&gt;po_box(); # if the node was an ADR.
  
  # Set the value.
  my $street = $node-&gt;street('73 Sesame Street');
</pre> <h3>node_type</h3>
<p>Returns the type of the node itself, e.g. ADR.</p> <h3><b>unit()</b></h3>
<pre>  my @units = @{ $org_node-&gt;unit() };
  $org_node-&gt;unit( [ 'Division', 'Department', 'Sub-department' ] );
</pre>
<p>As ORG allows unlimited numbers of 'units' as well as and organisation 'name', this method is a specific case for accessing those values, they are always returned as an array reference, and should always be set as an array reference.</p> <h3><b>types()</b></h3>
<pre>  my @types = $node-&gt;types();
  # or
  my $types = $node-&gt;types();
</pre>
<p>This method will return an array or an array ref depending on the calling context of types associated with the $node, undef is returned if there are no types.</p>
<p>All types returned are lower case.</p> <h3><b>is_type()</b></h3>
<pre>  if ( $node-&gt;is_type($type) ) {
      # ...
  }
</pre>
<p>Given a type (see <b>types()</b> for a list of those set) this method returns 1 if the $node is of that type or undef if it is not.</p> <h3><b>is_pref()</b>;</h3>
<pre>  if ( $node-&gt;is_pref() ) {
      print &quot;Preferred node&quot;;
  }
</pre>
<p>This method is the same as is_type (which can take a value of 'pref') but it specific to if it is the preferred node. This method is used to sort when returning lists of nodes.</p> <h3><b>add_types()</b></h3>
<pre>  $address-&gt;add_types('home');
  my @types = qw(home work);
  $address-&gt;add_types( \@types );
</pre>
<p>Add a type to an address, it can take a scalar or an array ref.</p> <h3><b>remove_types()</b></h3>
<pre>  $address-&gt;remove_types('home');
  my @types = qw(home work);
  $address-&gt;remove_types( \@types );
</pre>
<p>This method removes a type from an address, it can take a scalar or an array ref.</p>
<p>undef is returned when in scalar context and the type does not match, or when in array ref context and none of the types match, true is returned otherwise.</p> <h3><b>group()</b></h3>
<pre>  my $group = $node-&gt;group();
</pre>
<p>If called without any arguments, this method returns the group name if a node belongs to a group. Otherwise undef is returned.</p>
<p>If an argument is supplied then this is set as the group name.</p>
<p>All group names are always lowercased.</p>
<p>For example, Apple Address book used 'itemN' to group it's custom X-AB... nodes with a TEL or ADR node.</p> <h3><b>export_data()</b></h3>
<p>NOTE: This method is deprecated and should not be used. It will be removed in a later version.</p>

<pre>  my $value = $node-&gt;export_data();
</pre>
<p>This method returns the value string of a node. It is only needs to be called when exporting the information back out to ensure that it has not been altered.</p> <h3>as_string</h3>
<p>Returns the node as a formatted string.</p> <h3>NOTES</h3>
<p>If a node has a param of 'quoted-printable' then the value is escaped (basically converting Hex return into \r\n as far as I can see).</p> <h2>AUTHOR</h2>
<p>Leo Lapworth, LLAP@cuckoo.org Eric Johnson (kablamo), github ~!at!~ iijo dot org</p> <h2>SEE ALSO</h2>
<p>Text::vCard Text::vCard::Addressbook, vCard vCard, vCard::AddressBook vCard::AddressBook,</p>
