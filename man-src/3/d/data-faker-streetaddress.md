---
title: "Data::Faker::StreetAddress(3)"
name: "data-faker-streetaddress"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-faker-streetaddress/"
description: "Data::Faker::StreetAddress – Data::Faker plugin"
---

<p>Data::Faker::StreetAddress – Data::Faker plugin</p> <h2>SYNOPSIS AND USAGE</h2>
<p>See Data::Faker</p> <h2>DATA PROVIDERS</h2>
<dl> 
<dt>us_zip_code</dt> 
<dd>Return a random zip or zip+4 zip code in the US zip code format. Note that this is not necessarily a valid zip code, just a 5 or 9 digit number in the correct format.</dd> 
<dt>us_state</dt> 
<dd>Return a random US state name.</dd> 
<dt>us_state_abbr</dt> 
<dd>Return a random US state abbreviation. (Includes US Territories and AE, AA, AP military designations.) <p>From the USPS list at http://www.usps.com/ncsc/lookups/usps_abbreviations.html</p> </dd> 
<dt>street_suffix</dt> 
<dd>Return a random street suffix (Drive, Street, Road, etc.) <p>From the USPS list at http://www.usps.com/ncsc/lookups/usps_abbreviations.html</p> </dd> 
<dt>street_name</dt> 
<dd>Return a fake street name.</dd> 
<dt>street_address</dt> 
<dd>Return a fake street address.</dd> 
<dt>secondary_unit_designator</dt> 
<dd>Return a random secondary unit designator, with a range if needed (secondary unit designators are things like apartment number, building number, suite, penthouse, etc that differentiate different units with a common address.)</dd> 
<dt>secondary_unit_number</dt> 
<dd>Return a random secondary unit number, for the secondary unit designators that take ranges.</dd> 
<dt>city</dt> 
<dd>Return a random city, taken from a list of larger cities in several U.S. states.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Data::Faker</p> <h2>AUTHOR</h2>
<p>Jason Kohles, &lt;email@jasonkohles.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004-2005 by Jason Kohles</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
