---
title: "Text::vCard(3)"
name: "text-vcard"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-vcard/"
description: "Text::vCard – Edit and create vCards (RFC 2426)"
---

<p>Text::vCard – Edit and create vCards (RFC 2426)</p> <h2>WARNING</h2>
<p>vCard and vCard::AddressBook are built on top of this module and provide a more intuitive user interface. Please try those modules first.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::vCard;
  my $cards
      = Text::vCard-&gt;new( { 'asData_node' =&gt; $objects_node_from_asData, } );</code></pre><h2>DESCRIPTION</h2>
<p>A vCard is an electronic business card.</p>
<p>This package is for a single vCard (person / record / set of address information). It provides an API to editing and creating vCards, or supplied a specific piece of the Text::vFile::asData results it generates a vCard with that content.</p>
<p>You should really use Text::vCard::Addressbook as this handles creating vCards from an existing file for you.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use Text::vCard;
  my $new_vcard = Text::vCard-&gt;new();
  my $existing_vcard
      = Text::vCard-&gt;new( { 'asData_node' =&gt; $objects_node_from_asData, } );
</pre> <h3><b>add_node()</b></h3>
<pre>  my $address = $vcard-&gt;add_node( { 'node_type' =&gt; 'ADR', } );
</pre>
<p>This creates a new address (a Text::vCard::Node object) in the vCard which you can then call the address methods on. See below for what options are available.</p>
<p>The node_type parameter must conform to the vCard spec format (e.g. ADR not address)</p> <h3><b>get()</b></h3>
<p>The following method allows you to extract the contents from the vCard.</p>

<pre>  # get all elements
  $nodes = $vcard-&gt;get('tel');
  # Just get the home address
  my $nodes = $vcard-&gt;get(
      {   'node_type' =&gt; 'addresses',
          'types'     =&gt; 'home',
      }
  );
  # get all phone number that matches several types
  my @types = qw(work home);
  my $nodes = $vcard-&gt;get(
      {   'node_type' =&gt; 'tel',
          'types'     =&gt; \@types,
      }
  );
</pre>
<p>Either an array or array ref is returned, containing Text::vCard::Node objects. If there are no results of 'node_type' undef is returned.</p>
<p>Supplied with a scalar or an array ref the methods return a list of nodes of a type, where relevant. If any of the elements is the preferred element it will be returned as the first element of the list.</p> <h3><b>get_simple_type()</b></h3>
<p>The following method is a convenience wrapper for accessing simple elements.</p>

<pre>  $value = $vcard-&gt;get_simple_type( 'email', [ 'internet', 'work' ] );
</pre>
<p>If multiple elements match, then only the first is returned. If the object isn't found, or doesn't have a simple value, then undef is returned.</p>
<p>The argument type may be omitted, it can be a scalar, or it can be an array reference if multiple types are selected.</p> <h3>nodes</h3>
<pre>  my $addresses = $vcard-&gt;get( { 'node_type' =&gt; 'address' } );
  my $first_address = $addresses-&gt;[0];
  # get the value
  print $first_address-&gt;street();
  # set the value
  $first_address-&gt;street('Barney Rubble');
  # See if it is part of a group
  if ( $first_address-&gt;group() ) {
      print 'Group: ' . $first_address-&gt;group();
  }
</pre>
<p>According to the RFC the following 'simple' nodes should only have one element, this is not enforced by this module, so for example you can have multiple URL's if you wish.</p> <h3>simple nodes</h3>
<p>For simple nodes, you can also access the first node in the following way:</p>

<pre>  my $fn = $vcard-&gt;fullname();
  # or setting
  $vcard-&gt;fullname('new name');
</pre>
<p>The node will be automatically created if it does not exist and you supplied a value. undef is returned if the node does not exist. Simple nodes can be called as all upper or all lowercase method names.</p>

<pre>  vCard Spec: 'simple'    Alias
  --------------------    --------
  FN                      fullname
  BDAY                    birthday
  MAILER
  TZ                      timezone
  TITLE 
  ROLE 
  NOTE 
  PRODID 
  REV 
  SORT-STRING 
  UID
  URL 
  CLASS
  EMAIL
  NICKNAME
  PHOTO
  version (lowercase only)
</pre> <h3>more complex vCard nodes</h3>
<pre>  vCard Spec    Alias           Methods on object
  ----------    ----------      -----------------
  N             name (depreciated as conflicts with rfc, use moniker)
  N             moniker            'family','given','middle','prefixes','suffixes'
  ADR           addresses       'po_box','extended','street','city','region','post_code','country'
  GEO                           'lat','long'
  TEL           phones
  LABELS
  ORG                           'name','unit' (unit is a special case and will return an array reference)
  my $addresses = $vcard-&gt;get( { 'node_type' =&gt; 'addresses' } );
  foreach my $address ( @{$addresses} ) {
      print $address-&gt;street();
  }
  # Setting values on an address element
  $addresses-&gt;[0]-&gt;street('The burrows');
  $addresses-&gt;[0]-&gt;region('Wimbeldon common');
  # Checking an address is a specific type
  $addresses-&gt;[0]-&gt;is_type('fax');
  $addresses-&gt;[0]-&gt;add_types('home');
  $addresses-&gt;[0]-&gt;remove_types('work');
</pre> <h3><b>get_group()</b></h3>
<pre>  my $group_name = 'item1';
  my $node_type  = 'X-ABLABEL';
  my $of_group   = $vcard-&gt;get_group( $group_name, $node_type );
  foreach my $label ( @{$of_group} ) {
      print $label-&gt;value();
  }
</pre>
<p>This method takes one or two arguments. The group name (accessible on any node object by using $node-&gt;<b>group()</b> - not all nodes will have a group, indeed most vcards do not seem to use it) and optionally the types of node you with to have returned.</p>
<p>Either an array or array reference is returned depending on the calling context, if there are no matches it will be empty.</p> <h2>BINARY METHODS</h2>
<p>These methods allow access to what are potentially binary values such as a photo or sound file. Binary values will be correctly encoded and decoded to/from base 64.</p>
<p>API still to be finalised.</p> <h3><b>photo()</b></h3> <h3><b>sound()</b></h3> <h3><b>key()</b></h3> <h3><b>logo()</b></h3> <h3>get_lookup</h3>
<p>This method is used internally to lookup those nodes which have multiple elements, e.g. GEO has lat and long, N (name) has family, given, middle etc.</p>
<p>If you wish to extend this package (for custom attributes), overload this method in your code:</p>

<pre>  sub my_lookup {
      return \%my_lookup;
  }
  *Text::vCard::get_lookup = \&amp;my_lookup;
</pre>
<p>This has not been tested yet.</p> <h3><b>get_of_type()</b></h3>
<pre>  my $list = $vcard-&gt;get_of_type( $node_type, \@types );
</pre>
<p>It is probably easier just to use the <b>get()</b> method, which inturn calls this method.</p> <h3>as_string</h3>
<p>Returns the vCard as a string.</p> <h2>AUTHOR</h2>
<p>Leo Lapworth, LLAP@cuckoo.org Eric Johnson (kablamo), github ~!at!~ iijo dot org</p> <h2>Repository (git)</h2>
<p>http://github.com/ranguard/text-vcard, git://github.com/ranguard/text-vcard.git</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2010 Leo Lapworth. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Text::vCard::Addressbook, Text::vCard::Node, vCard vCard, vCard::AddressBook vCard::AddressBook,</p>
