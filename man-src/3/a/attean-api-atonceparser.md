---
title: "Attean::API::AtOnceParser(3)"
name: "attean-api-atonceparser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attean-api-atonceparser/"
description: "Attean::API::AtOnceParser – Role for parsers that natively parse all input before returning any data"
---

<p>Attean::API::AtOnceParser – Role for parsers that natively parse all input before returning any data</p> <h2>VERSION</h2>
<p>This document describes Attean::API::AtOnceParser version 0.035</p> <h2>DESCRIPTION</h2>
<p>The Attean::API::AtOnceParser role defines parsers that must parse all input data before any objects are constructed and returned or passed to callback functions. This role adds methods that builds on this functionality to allow parsing data using different approaches.</p> <h2>ROLES</h2>
<p>This role consumes the Attean::API::Parser role.</p> <h2>REQUIRED METHODS</h2>
<p>Classes consuming this role must provide the following methods:</p>
<dl> 
<dt>parse_list_from_io( $fh )</dt> 
<dd>Returns a list of all objects that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_list_from_bytes( $data )</dt> 
<dd>Returns a list of all objects that result from parsing the data read from the UTF-8 encoded byte string $data.</dd>
</dl> <h2>METHODS</h2>
<p>This role provides default implementations of the following methods:</p>
<dl> 
<dt>parse_iter_from_io( $fh )</dt> 
<dd>Returns an Attean::API::Iterator that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_iter_from_bytes( $data )</dt> 
<dd>Returns an Attean::API::Iterator that result from parsing the data read from the UTF-8 encoded byte string $data.</dd> 
<dt>parse_cb_from_io( $fh )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each object that result from parsing the data read from the IO::Handle object $fh.</dd> 
<dt>parse_cb_from_bytes( $data )</dt> 
<dd>Calls the &quot;$parser-&gt;handler&quot; function once for each object that result from parsing the data read from the UTF-8 encoded byte string $data.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
