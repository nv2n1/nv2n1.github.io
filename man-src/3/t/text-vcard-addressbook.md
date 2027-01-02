---
title: "Text::vCard::Addressbook(3)"
name: "text-vcard-addressbook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-vcard-addressbook/"
description: "Text::vCard::Addressbook – Parse, edit, and create vCard address books (RFC 2426)"
---

<p>Text::vCard::Addressbook – Parse, edit, and create vCard address books (RFC 2426)</p> <h2>WARNING</h2>
<p>vCard::AddressBook is built on top of this module and provides a more intuitive user interface. Please try that module first.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::vCard::Addressbook;
  # To read an existing address book file:
  my $address_book = Text::vCard::Addressbook-&gt;new({ 
    'source_file'  =&gt; '/path/to/address_book.vcf', 
  });
  foreach my $vcard ( $address_book-&gt;vcards() ) {
      print "Got card for " . $vcard-&gt;fullname() . "\n";
  }
  # To create a new address book file:
  my $address_book = Text::vCard::Addressbook-&gt;new();
  my $vcard        = $address_book-&gt;add_vcard;
  $vcard-&gt;fullname('Foo Bar');
  $vcard-&gt;EMAIL('foo@bar.com');
  open my $out, '&gt;:encoding(UTF-8)', 'new_address_book.vcf' or die;
  print $out $address_book-&gt;export;</code></pre><h2>DESCRIPTION</h2>
<p>This package provides an API to reading / editing and creating multiple vCards. A vCard is an electronic business card. This package has been developed based on rfc2426.</p>
<p>You will find that many applications (Apple Address book, MS Outlook, Evolution etc) can export and import vCards.</p> <h2>ENCODING AND UTF-8</h2> <h3>Constructor Arguments</h3>
<p>The 'encoding_in' and 'encoding_out' constructor arguments allow you to read and write vCard files with any encoding. Examples of valid values are 'UTF-8', 'Latin1', and 'none'.</p>
<p>Both values default to 'UTF-8' and this should just work for the vast majority of people. The latest vCard RFC 6350 only allows UTF-8 as an encoding so most people should not need to use either of these constructor arguments.</p> <h3>MIME encodings</h3>
<p>vCard RFC 6350 only allows UTF-8 but it still permits 8bit MIME encoding schemes such as Quoted-Printable and Base64 which are supported by this module.</p> <h3>Manually setting values on a Text::vCard or Text::vCard::Node object</h3>
<p>If you manually set values on a Text::vCard or Text::vCard::Node object they must be decoded values. The only exception to this rule is if you are messing around with the 'encoding_out' constructor arg.</p> <h2>METHODS FOR LOADING VCARDS</h2> <h3><b>load()</b></h3>
<pre>  my $address_book = Text::vCard::Addressbook-&gt;load( 
    [ 'foo.vCard', 'Addresses.vcf' ],  # list of files to load
  );
</pre>
<p>This method will croak if it is unable to read in any of the files.</p> <h3><b>import_data()</b></h3>
<pre>  $address_book-&gt;import_data($string);
</pre>
<p>This method imports data directly from a string. $string is assumed to be decoded (but not MIME decoded).</p> <h3><b>new()</b></h3>
<pre>  # Create a new (empty) address book
  my $address_book = Text::vCard::Addressbook-&gt;new();
  
  # Load vcards from a single file
  my $address_book = Text::vCard::Addressbook-&gt;new({ 
    source_file =&gt; '/path/to/address_book.vcf'
  });
  # Load vcards from a a string
  my $address_book = Text::vCard::Addressbook-&gt;new({ 
    source_text =&gt; $source_text
  });
</pre>
<p>This method will croak if it is unable to read the source_file.</p>
<p>The constructor accepts 'encoding_in' and 'encoding_out' attributes. The default values for both are 'UTF-8'. You can set them to 'none' if you don't want your output encoded with <b>Encode::encode()</b>. But be aware the latest vCard RFC 6350 mandates UTF-8.</p> <h2>OTHER METHODS</h2> <h3><b>add_vcard()</b></h3>
<pre>  my $vcard = $address_book-&gt;add_vcard();
</pre>
<p>This method creates a new empty Text::vCard object, stores it in the address book and return it so you can add data to it.</p> <h3><b>vcards()</b></h3>
<pre>  my $vcards = $address_book-&gt;vcards();
  my @vcards = $address_book-&gt;vcards();
</pre>
<p>This method returns a reference to an array or an array of vcards in this address book. This could be an empty list if there are no entries in the address book.</p> <h3><b>set_encoding()</b></h3>
<p>DEPRECATED. Use the 'encoding_in' and 'encoding_out' constructor arguments.</p> <h3><b>export()</b></h3>
<pre>  my $string = $address_book-&gt;export()
</pre>
<p>This method returns the vcard data as a string in the vcf file format.</p>
<p>Please note there is no validation, you must ensure that the correct nodes (FN,N,VERSION) are already added to each vcard if you want to comply with RFC 2426.</p> <h2>AUTHOR</h2>
<p>Leo Lapworth, LLAP@cuckoo.org Eric Johnson (kablamo), github ~!at!~ iijo dot org</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Leo Lapworth. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>The authors of Text::vFile::asData for making my life so much easier.</p> <h2>SEE ALSO</h2>
<p>Text::vCard, Text::vCard::Node</p>
