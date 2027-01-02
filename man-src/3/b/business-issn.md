---
title: "Business::ISSN(3)"
name: "business-issn"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-issn/"
description: "Business::ISSN – Perl extension for International Standard Serial Numbers"
---

<p>Business::ISSN – Perl extension for International Standard Serial Numbers</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::ISSN;
        $issn_object = Business::ISSN-&gt;new('1456-5935');
        $issn_object = Business::ISSN-&gt;new('14565935');
        # print the ISSN (with hyphen)
        print $issn_object-&gt;as_string;
        # check to see if the ISSN is valid
        $issn_object-&gt;is_valid;
        #fix the ISSN checksum.  BEWARE:  the error might not be
        #in the checksum!
        $issn_object-&gt;fix_checksum;
        #EXPORTABLE FUNCTIONS
        use Business::ISSN qw( is_valid_checksum );
        #verify the checksum
        if( is_valid_checksum('01234567') ) { ... }</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>new($issn)</dt> 
<dd>The constructor accepts a scalar representing the ISSN. <p>The string representing the ISSN may contain characters other than [0-9xX], although these will be removed in the internal representation. The resulting string must look like an ISSN - the first seven characters must be digits and the eighth character must be a digit, 'x', or 'X'.</p> <p>The string passed as the ISSN need not be a valid ISSN as long as it superficially looks like one. This allows one to use the &quot;fix_checksum&quot; method.</p> <p>One should check the validity of the ISSN with is_valid() rather than relying on the return value of the constructor.</p> <p>If all one wants to do is check the validity of an ISSN, one can skip the object-oriented interface and use the c&lt;<b>is_valid_checksum()</b>&gt; function which is exportable on demand.</p> <p>If the constructor decides it can't create an object, it returns undef. It may do this if the string passed as the ISSN can't be munged to the internal format.</p> </dd> 
<dt>$obj-&gt;checksum</dt> 
<dd>Return the ISSN checksum.</dd> 
<dt>$obj-&gt;as_string</dt> 
<dd>Return the ISSN as a string. <p>A terminating 'x' is changed to 'X'.</p> </dd> 
<dt>$obj-&gt;is_valid</dt> 
<dd>Returns 1 if the checksum is valid. <p>Returns 0 if the ISSN does not pass the checksum test. The constructor accepts invalid ISSN's so that they might be fixed with &quot;fix_checksum&quot;.</p> </dd> 
<dt>$obj-&gt;fix_checksum</dt> 
<dd>Replace the eighth character with the checksum the corresponds to the previous seven digits. This does not guarantee that the ISSN corresponds to the product one thinks it does, or that the ISSN corresponds to any product at all. It only produces a string that passes the checksum routine. If the ISSN passed to the constructor was invalid, the error might have been in any of the other nine positions.</dd>
</dl> <h3>EXPORTABLE FUNCTIONS</h3>
<p>Some functions can be used without the object interface. These do not use object technology behind the scenes.</p>
<dl> 
<dt>is_valid_checksum('01234567')</dt> 
<dd>Takes the ISSN string and runs it through the checksum comparison routine. Returns 1 if the ISSN is valid, 0 otherwise.</dd>
</dl> <h2>AUTHOR</h2>
<p>Currently maintained by brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;.</p>
<p>Original module by Sami Poikonen, based on Business::ISBN by brian d foy.</p>
<p>This module is released under the terms of the Perl Artistic License.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 1999-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>You may redistribute this under the terms of the Artistic License 2.0.</p>
