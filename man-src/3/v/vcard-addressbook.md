---
title: "vCard::AddressBook(3)"
name: "vcard-addressbook"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vcard-addressbook/"
description: "vCard::AddressBook – Read, write, and edit vCard address books"
---

<p>vCard::AddressBook – Read, write, and edit vCard address books</p> <h2>SYNOPSIS</h2>
<pre><code>    use vCard::AddressBook;
    # create the object
    my $address_book = vCard::AddressBook-&gt;new();
    # these methods load vCard formatted data
    $address_book-&gt;load_file('/path/file.vcf');
    $address_book-&gt;load_string($string);
    my $vcard = $address_book-&gt;add_vcard; # returns a vCard object
    $vcard-&gt;full_name('Bruce Banner, PhD');
    $vcard-&gt;family_names(['Banner']);
    $vcard-&gt;given_names(['Bruce']);
    $vcard-&gt;email_addresses([
        { type =&gt; ['work'], address =&gt; 'bbanner@ssh.secret.army.mil' },
        { type =&gt; ['home'], address =&gt; 'bbanner@timewarner.com'      },
    ]);
    # $address_book-&gt;vcards() returns an arrayref of vCard objects
    foreach my $vcard (@{ $address_book-&gt;vcards() }) {
        print $vcard-&gt;full_name() . "\n";
        print $vcard-&gt;email_addresses-&gt;[0]-&gt;{address} . "\n";
    }
    # these methods output data in vCard format
    my $file   = $address_book-&gt;as_file('/path/file.vcf'); # write to a file
    my $string = $address_book-&gt;as_string();</code></pre><h2>DESCRIPTION</h2>
<p>A vCard is a digital business card. vCard and vCard::AddressBook provide an API for parsing, editing, and creating vCards.</p>
<p>This module is built on top of Text::vCard and Text::vCard::AddressBook and provides a more intuitive user interface.</p> <h2>ENCODING AND UTF-8</h2> <h3>Constructor Arguments</h3>
<p>The 'encoding_in' and 'encoding_out' constructor parameters allow you to read and write vCard files with any encoding. Examples of valid values are 'UTF-8', 'Latin1', and 'none'.</p>
<p>Both parameters default to 'UTF-8' and this should just work for the vast majority of people. The latest vCard RFC 6350 only allows UTF-8 as an encoding so most people should not need to use either parameter.</p> <h3>MIME encodings</h3>
<p>vCard RFC 6350 only allows UTF-8 but it still permits 8bit MIME encoding schemes such as Quoted-Printable and Base64 which are supported by this module.</p> <h3>Getting and setting values on a vCard object</h3>
<p>If you set values on a vCard object they must be decoded values. The only exception to this rule is if you are messing around with the 'encoding_out' constructor arg.</p>
<p>When you get values from a vCard object they will be decoded values.</p> <h2>METHODS</h2> <h3><b>add_vcard()</b></h3>
<p>Creates a new vCard object and adds it to the address book. Returns a vCard object.</p> <h3>load_file($filename)</h3>
<p>Load and parse the contents of $filename. Returns $self so the method can be chained.</p> <h3>load_string($string)</h3>
<p>Load and parse the contents of $string. This method assumes that $string is decoded (but not MIME decoded). Returns $self so the method can be chained.</p> <h3>as_file($filename)</h3>
<p>Write all the vCards to $filename. Files are written as UTF-8 by default. Dies if not successful.</p> <h3><b>as_string()</b></h3>
<p>Returns all the vCards as a single string.</p> <h2>AUTHOR</h2>
<p>Eric Johnson (kablamo), github ~!at!~ iijo dot org</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Foxtons &lt;http://foxtons.co.uk&gt; for making this module possible by donating a significant amount of developer time.</p>
