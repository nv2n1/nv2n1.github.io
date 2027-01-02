---
title: "Business::ISMN(3)"
name: "business-ismn"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-ismn/"
description: "Business::ISMN – work with International Standard Music Numbers"
---

<p>Business::ISMN – work with International Standard Music Numbers</p> <h2>SYNOPSIS</h2>
<pre><code>        use Business::ISMN;
        $ismn_object = Business::ISMN-&gt;new('M021765430');
        $ismn_object = Business::ISMN-&gt;new('M-021-76543-0');
        #print the ISMN with hyphens at positions specified
        #by constructor
        print $ismn_object-&gt;as_string;
        #print the ISMN with hyphens at specified positions.
        #this not does affect the default positions
        print $ismn_object-&gt;as_string([]);
        #print the publication country or publisher code
        print $ismn-&gt;country;         # two letter country string
        print $ismn-&gt;publisher_code;  # digits
        #check to see if the ISMN is valid
        $ismn_object-&gt;is_valid;
        #fix the ISMN checksum.  BEWARE:  the error might not be
        #in the checksum!
        $ismn_object-&gt;fix_checksum;
        # create an EAN13 barcode in PNG format
        $ismn_object-&gt;png_barcode;
        #EXPORTABLE FUNCTIONS
        use Business::ISMN qw( is_valid_checksum
                ismn_to_ean ean_to_ismn );
        #verify the checksum
        if( is_valid_checksum('0123456789')
                eq Business::ISMN::GOOD_ISMN )
                { ... }
        #convert to EAN (European Article Number)
        $ean = ismn_to_ean('1565921496');
        #convert from EAN (European Article Number)
        $ismn = ean_to_ismn('9781565921498');</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<dl> 
<dt>new($ismn)</dt> 
<dd>The constructor accepts a scalar representing the ISMN. <p>The string representing the ISMN may contain characters other than &quot;[0-9mM]&quot;, although these will be removed in the internal representation. The resulting string must look like an ISMN - the first character is an 'M' and the following nine characters must be digits.</p> <p>The constructor attempts to determine the country code and the publisher code. If these data cannot be determined, the constructor sets &quot;$obj-&gt;is_valid&quot; to something other than &quot;GOOD_ISMN&quot;. An object is still returned and it is up to the program to check &quot;$obj-&gt;is_valid&quot; for one of five values (which may be exported on demand). The actual values of these symbolic versions are the same as those from previous versions of this module which used literal values.</p>  <pre>        Business::ISMN::INVALID_PUBLISHER_CODE
        Business::ISMN::BAD_CHECKSUM
        Business::ISMN::GOOD_ISMN
        Business::ISMN::BAD_ISMN
    </pre> <p>The string passed as the ISMN need not be a valid ISMN as long as it superficially looks like one. This allows one to use the fix_checksum() method. Despite the disclaimer in the discussion of that method, the author has found it extremely useful. One should check the validity of the ISMN with is_valid() rather than relying on the return value of the constructor. If all one wants to do is check the validity of an ISMN, one can skip the object-oriented interface and use the is_valid_checksum() function which is exportable on demand.</p> <p>If the constructor decides it cannot create an object, it returns &quot;undef&quot;. It may do this if the string passed as the ISMN cannot be munged to the internal format meaning that it does not even come close to looking like an ISMN.</p> </dd> 
<dt>ismn</dt> 
<dd>Returns the ISMN as a string</dd> 
<dt>country</dt> 
 
<dt>publisher</dt> 
<dd>Returns the country associated with the publisher code. This method was formerly called &quot;publisher&quot; (and that still works), but it's really returns a two letter country code.</dd> 
<dt>publisher_code</dt> 
<dd>Returns the publisher code or &quot;undef&quot; if no publisher code was found.</dd> 
<dt>article_code</dt> 
<dd>Returns the article code or &quot;undef&quot; if no article code was found.</dd> 
<dt>checksum</dt> 
<dd>Returns the checksum or &quot;undef&quot; if no publisher code was found.</dd> 
<dt>hyphen_positions</dt> 
<dd>Returns the list of hyphen positions as determined from the country and publisher codes. the &quot;as_string&quot; method provides a way to temporarily override these positions and to even forego them altogether.</dd> 
<dt><b>as_string()</b>, as_string([])</dt> 
<dd>Return the ISMN as a string. This function takes an optional anonymous array (or array reference) that specifies the placement of hyphens in the string. An empty anonymous array produces a string with no hyphens. An empty argument list automatically hyphenates the ISMN based on the discovered publisher code. An ISMN that is not valid may produce strange results. <p>The positions specified in the passed anonymous array are only used for one method use and do not replace the values specified by the constructor. The method assumes that you know what you are doing and will attempt to use the least three positions specified. If you pass an anonymous array of several positions, the list will be sorted and the lowest three positions will be used. Positions less than 1 and greater than 9 are silently ignored.</p> </dd> 
<dt>is_valid</dt> 
<dd>Returns &quot;Business::ISMN::GOOD_ISMN&quot; if the checksum is valid and the country and publisher codes are defined. <p>Returns &quot;Business::ISMN::BAD_CHECKSUM&quot; if the ISMN does not pass the checksum test. The constructor accepts invalid ISMN's so that they might be fixed with &quot;fix_checksum&quot;.</p> <p>Returns &quot;Business::ISMN::INVALID_PUBLISHER_CODE&quot; if a publisher code could not be determined.</p> <p>Returns &quot;Business::ISMN::BAD_ISMN&quot; if the string has no hope of ever looking like a valid ISMN. This might include strings such as &quot;abc&quot;, &quot;123456&quot;, and so on.</p> </dd> 
<dt>is_valid_country_code</dt> 
 
<dt>is_valid_publisher_code</dt> 
<dd>Returns true if the country code is valid, and false otherwise. <p>This method was formerly called &quot;is_valid_publisher_code&quot;. That's deprecated but still there.</p> </dd> 
<dt><b>fix_checksum()</b></dt> 
<dd>Replace the tenth character with the checksum the corresponds to the previous nine digits. This does not guarantee that the ISMN corresponds to the product one thinks it does, or that the ISMN corresponds to any product at all. It only produces a string that passes the checksum routine. If the ISMN passed to the constructor was invalid, the error might have been in any of the other nine positions.</dd> 
<dt>$obj-&gt;<b>as_ean()</b></dt> 
<dd>Converts the ISMN to the equivalent EAN (European Article Number). No pricing extension is added. Returns the EAN as a string. This method can also be used as an exportable function since it checks its argument list to determine what to do.</dd> 
<dt><b>png_barcode()</b></dt> 
<dd>Creates a PNG image of the EAN13 barcode which corresponds to the ISMN. Returns the image as a string.</dd>
</dl> <h3>EXPORTABLE FUNCTIONS</h3>
<p>Some functions can be used without the object interface. These do not use object technology behind the scenes.</p>
<dl> 
<dt>is_valid_checksum('M021765430')</dt> 
<dd>Takes the ISMN string and runs it through the checksum comparison routine. Returns &quot;Business::ISMN::GOOD_ISMN&quot; if the ISMN is valid, &quot;Business::ISMN::BAD_CHECKSUM&quot; if the string looks like an ISMN but has an invalid checksum, and &quot;Business::ISMN::BAD_ISMN&quot; if the string does not look like an ISMN.</dd> 
<dt>ismn_to_ean('M021765430')</dt> 
<dd>Takes the ISMN string and converts it to the equivalent EAN string. This function checks for a valid ISMN and will return undef for invalid ISMNs, otherwise it returns the EAN as a string. Uses as_ean internally, which checks its arguments to determine what to do.</dd> 
<dt>ean_to_ismn('9790021765439')</dt> 
<dd>Takes the EAN string and converts it to the equivalent ISMN string. This function checks for a valid ISMN and will return undef for invalid ISMNs, otherwise it returns the EAN as a string. Uses as_ean internally, which checks its arguments to determine what to do.</dd>
</dl> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>I need more ISMN numbers for tests</dd>
</dl> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>    https://github.com/briandfoy/business-ismn/
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2001-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>You may redistribute this under the terms of the Artistic License 2.0.</p>
