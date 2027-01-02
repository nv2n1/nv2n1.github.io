---
title: "Business::ISBN(3)"
name: "business-isbn"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-isbn/"
description: "Business::ISBN – work with International Standard Book Numbers"
---

<p>Business::ISBN – work with International Standard Book Numbers</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::ISBN;
        # 10 digit ISBNs
        $isbn10 = Business::ISBN-&gt;new('1565922573');
        $isbn10 = Business::ISBN-&gt;new('1-56592-257-3');
        # 13 digit ISBNs
        $isbn13 = Business::ISBN-&gt;new('978-0-596-52724-2');
        # convert
        $isbn10 = $isbn13-&gt;as_isbn10;    # for the 978 prefixes
        $isbn13 = $isbn10-&gt;as_isbn13;
        # maybe you don't care what it is as long as everything works
        $isbn = Business::ISBN-&gt;new( $ARGV[0] );
        #print the ISBN with hyphens at usual positions
        print $isbn-&gt;as_string;
        #print the ISBN with hyphens at specified positions.
        #this not does affect the default positions
        print $isbn-&gt;as_string([]);
        #print the group code or publisher code
        print $isbn-&gt;group_code;
        print $isbn-&gt;publisher_code;
        #check to see if the ISBN is valid
        $isbn-&gt;is_valid;
        #fix the ISBN checksum.  BEWARE:  the error might not be
        #in the checksum!
        $isbn-&gt;fix_checksum;
        # create an EAN13 barcode in PNG format
        $isbn-&gt;png_barcode;</code></pre><h2>DESCRIPTION</h2>
<p>This modules handles International Standard Book Numbers, including ISBN-10 and ISBN-13.</p>
<p>The data come from Business::ISBN::Data, which means you can update the data separately from the code. Also, you can use Business::ISBN::Data with whatever <i>RangeMessage.xml</i> you like if you have updated data. See that module for details.</p> <h3>Function interface</h3>
<dl> 
<dt>valid_isbn_checksum( ISBN10 | ISBN13 )</dt> 
<dd>This function is exportable on demand, and works for either 10 or 13 character ISBNs).  <pre>        use Business::ISBN qw( valid_isbn_checksum );
    </pre> <p>Returns 1 if the ISBN is a valid ISBN with the right checksum.</p> <p>Returns 0 if the ISBN has valid prefix and publisher codes, but an invalid checksum.</p> <p>Returns undef if the ISBN does not validate for any other reason.</p> </dd>
</dl> <h3>Object interface</h3>
<dl> 
<dt>new($isbn)</dt> 
<dd>The constructor accepts a scalar representing the ISBN. <p>The string representing the ISBN may contain characters other than &quot;[0-9xX]&quot;, although these will be removed in the internal representation. The resulting string must look like an ISBN - the first nine characters must be digits and the tenth character must be a digit, 'x', or 'X'.</p> <p>The constructor attempts to determine the group code and the publisher code. If these data cannot be determined, the constructor sets &quot;$obj-&gt;error&quot; to something other than &quot;GOOD_ISBN&quot;. An object is still returned and it is up to the program to check the &quot;error&quot; method for one of five values or one of the &quot;error_*&quot; methods to check for a particular error. The actual values of these symbolic versions are the same as those from previous versions of this module which used literal values:</p>  <pre>        Business::ISBN::INVALID_PUBLISHER_CODE
        Business::ISBN::INVALID_GROUP_CODE
        Business::ISBN::BAD_CHECKSUM
        Business::ISBN::GOOD_ISBN
        Business::ISBN::BAD_ISBN
    </pre> <p>If you have one of these values and want to turn it into a string, you can use the %Business::ISBN::ERROR_TEXT hash, which is exportable by asking for it explicitly in the import list:</p>  <pre>        use Business::ISBN qw(%ERROR_TEXT);
    </pre> <p>As of version 2.010_01, you can get this text from &quot;error_text&quot; so you don't have to import anything.</p> <p>The string passed as the ISBN need not be a valid ISBN as long as it superficially looks like one. This allows one to use the fix_checksum() method. Despite the disclaimer in the discussion of that method, the author has found it extremely useful. One should check the validity of the ISBN with is_valid() rather than relying on the return value of the constructor. If all one wants to do is check the validity of an ISBN, one can skip the object-oriented interface and use the valid_isbn_checksum() function which is exportable on demand.</p> <p>If the constructor decides it cannot create an object, it returns &quot;undef&quot;. It may do this if the string passed as the ISBN cannot be munged to the internal format meaning that it does not even come close to looking like an ISBN.</p> </dd>
</dl> <h3>Instance methods</h3>
<dl> 
<dt>input_isbn</dt> 
<dd>Returns the starting ISBN. Since you may insert hyphens or fix checksums, you might want to see the original data.</dd> 
<dt>common_data</dt> 
<dd>Returns the starting ISBN after normalization, which removes anything that isn't a digit or a valid checksum character.</dd> 
<dt>isbn</dt> 
<dd>Returns the current value of ISBN, even if it has an invalid checksum. This is the raw data so it doesn't have the hyphens. If you want hyphenation, try &quot;as_string&quot;. <p>The &quot;isbn&quot; method should be the same as as_string( [] ).</p> </dd> 
<dt>error</dt> 
<dd>Return the error code for the reason the ISBN isn't valid. The return value is a key in %ERROR_TEXT.</dd> 
<dt>error_is_bad_group</dt> 
 
<dt>error_is_bad_publisher</dt> 
 
<dt>error_is_article_out_of_range</dt> 
 
<dt>error_is_bad_checksum</dt> 
<dd>Returns true if the ISBN error is that type.</dd> 
<dt>error_text</dt> 
<dd>Returns a text version of the error text</dd> 
<dt>is_valid</dt> 
<dd>Return true if the ISBN is valid, meaning that it has a valid prefix (for ISBN-13), group code, and publisher code; and its checksum validates.</dd> 
<dt>type</dt> 
<dd>Returns either &quot;ISBN10&quot; or &quot;ISBN13&quot;.</dd> 
<dt>prefix</dt> 
<dd>Returns the prefix for the ISBN. This is currently either 978 or 979 for ISBN-13. It returns the empty string (so, a defined value) for ISBN-10.</dd> 
<dt>group_code</dt> 
<dd>Returns the group code for the ISBN. This is the numerical version, for example, '0' for the English group. The valid group codes come from &quot;Business::ISBN::Data&quot;.</dd> 
<dt>group</dt> 
<dd>Returns the group name for the ISBN. This is the string version. For instance, 'English' for the '0' group. The names come from &quot;Business::ISBN::Data&quot;.</dd> 
<dt>publisher_code</dt> 
<dd>Returns the publisher code for the ISBN. This is the numeric version, for instance '596' for O'Reilly Media.</dd> 
<dt>article_code</dt> 
<dd>Returns the article code for the ISBN. This is the numeric version that uniquely identifies the item.</dd> 
<dt>article_code_length</dt> 
<dd>Returns the article code length for the ISBN.</dd> 
<dt>article_code_min</dt> 
<dd>Returns the minimum article code length for the publisher code.</dd> 
<dt>article_code_max</dt> 
<dd>Returns the max article code length for the publisher code.</dd> 
<dt>checksum</dt> 
<dd>Returns the checksum code for the ISBN. This checksum may not be valid since you can create an object an fix the checksum later with &quot;fix_checksum&quot;.</dd> 
<dt>is_valid_checksum</dt> 
<dd>Returns &quot;Business::ISBN::GOOD_ISBN&quot; for valid checksums and &quot;Business::ISBN::BAD_CHECKSUM&quot; otherwise. This does not guarantee that the rest of the ISBN is actually assigned to a book.</dd> 
<dt>fix_checksum</dt> 
<dd>Checks the checksum and modifies the ISBN to set it correctly if needed.</dd> 
<dt><b>as_string()</b>, as_string([])</dt> 
<dd>Return the ISBN as a string. This function takes an optional anonymous array (or array reference) that specifies the placement of hyphens in the string. An empty anonymous array produces a string with no hyphens. An empty argument list automatically hyphenates the ISBN based on the discovered group and publisher codes. An ISBN that is not valid may produce strange results. <p>The positions specified in the passed anonymous array are only used for one method use and do not replace the values specified by the constructor. The method assumes that you know what you are doing and will attempt to use the least three positions specified. If you pass an anonymous array of several positions, the list will be sorted and the lowest three positions will be used. Positions less than 1 and greater than 12 are silently ignored.</p> <p>A terminating 'x' is changed to 'X'.</p> </dd> 
<dt>as_isbn10</dt> 
<dd>Returns a new ISBN object. If the object is already ISBN-10, this method clones it. If it is an ISBN-13 with the prefix 978, it returns the ISBN-10 equivalent. For all other cases it returns undef.</dd> 
<dt>as_isbn13</dt> 
<dd>Returns a new ISBN object. If the object is already ISBN-13, this method clones it. If it is an ISBN-10, it returns the ISBN-13 equivalent with the 978 prefix.</dd> 
<dt>increment</dt> 
<dd>Returns the next &quot;Business::ISBN&quot; by incrementing the article code of the specified ISBN (object or scalar). <p>Returns undef, if the parameter is invalid or equals the maximum possible ISBN for the publisher.</p>  <pre>        $isbn = Business::ISBN-&gt;new('1565922573');  # 1-56592-257-3
        $next_isbn = $isbn-&gt;increment;              # 1-56592-258-1
    </pre> <p>If the next article code would exceed the maximum possible article code (such as incrementing 999 to 1000), this returns ARTICLE_CODE_OUT_OF_RANGE as the error.</p> </dd> 
<dt>decrement</dt> 
<dd>Returns the previous &quot;Business::ISBN&quot; by decrementing the article code of the specified ISBN (object or scalar). <p>Returns undef, if the parameter is invalid or equals the minimum possible ISBN for the publisher.</p>  <pre>        $isbn = Business::ISBN-&gt;new('1565922573');  # 1-56592-257-3
        $prev_isbn = $isbn-&gt;decrement;              # 1-56592-256-5
    </pre> <p>If the next article code would exceed the maximum possible article code (such as incrementing 000 to -1), this returns ARTICLE_CODE_OUT_OF_RANGE as the error.</p> </dd> 
<dt>png_barcode</dt> 
<dd>Returns image data in PNG format for the barcode for the ISBN. This works with ISBN-10 and ISBN-13. The ISBN-10s are automaically converted to ISBN-13. <p>This requires &quot;GD::Barcode::EAN13&quot;.</p> </dd>
</dl>  <h2>TO DO</h2>
<p>* i would like to create the bar codes with the price extension</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>    https://github.com/briandfoy/business-isbn
</pre> <h2>AUTHOR</h2>
<p>brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2001-2026, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This module is licensed under the Artistic License 2.0. See the LICENSE file in the distribution, or https://opensource.org/licenses/Artistic-2.0</p> <h2>CREDITS</h2>
<p>Thanks to Mark W. Eichin &quot;&lt;eichin@thok.org&gt;&quot; for suggestions and discussions on EAN support.</p>
<p>Thanks to Andy Lester &quot;&lt;andy@petdance.com&gt;&quot; for lots of bug fixes and testing.</p>
<p>Ed Summers &quot;&lt;esummers@cpan.org&gt;&quot; has volunteered to help with this module.</p>
<p>Markus Spann &quot;&lt;markus_spann@gmx.de&gt;&quot; added &quot;increment&quot; and &quot;decrement&quot;.</p>
