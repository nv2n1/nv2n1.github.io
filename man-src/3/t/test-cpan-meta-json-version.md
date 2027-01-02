---
title: "Test::CPAN::Meta::JSON::Version(3)"
name: "test-cpan-meta-json-version"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-cpan-meta-json-version/"
description: "Test::CPAN::Meta::JSON::Version – Validate CPAN META data against the specification"
---

<p>Test::CPAN::Meta::JSON::Version – Validate CPAN META data against the specification</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::CPAN::Meta::JSON::Version;</code></pre><h2>DESCRIPTION</h2>
<p>This module was written to ensure that a META.json file, provided with a standard distribution uploaded to CPAN, meets the specifications that are slowly being introduced to module uploads, via the use of ExtUtils::MakeMaker, Module::Build and Module::Install.</p>
<p>This module is meant to be used together with Test::CPAN::Meta::JSON, however the code is self contained enough that you can access it directly.</p>
<p>See CPAN::Meta for further details of the CPAN Meta Specification.</p> <h2>ABSTRACT</h2>
<p>Validation of META.json data against the CPAN Meta Specification.</p> <h2>CLASS CONSTRUCTOR</h2>
<dl> 
<dt>•</dt> 
<dd>new( data =&gt; $data [, spec =&gt; $version] ) <p>The constructor must be passed a valid data structure.</p> <p>Optionally you may also provide a specification version. This version is then use to ensure that the given data structure meets the respective specification definition. If no version is provided the module will attempt to deduce the appropriate specification version from the data structure itself.</p> </dd>
</dl> <h2>METHODS</h2> <h3>Main Methods</h3>
<ul> <li><b>parse()</b> <p>Using the given data structure provided with the constructor, attempts to parse and validate according to the appropriate specification definition.</p> <p>Returns 1 if any errors found, otherwise returns 0.</p> </li> <li><b>errors()</b> <p>Returns a list of the errors found during parsing.</p> </li>
</ul> <h3>Check Methods</h3>
<ul> <li>check_map($spec,$data) <p>Checks whether a map (or hash) part of the data structure conforms to the appropriate specification definition.</p> </li> <li>check_lazylist($spec,$data) <p>If it's a string, make it into a list and check the list</p> </li> <li>check_list($spec,$data) <p>Checks whether a list (or array) part of the data structure conforms to the appropriate specification definition.</p> </li>
</ul> <h3>Validator Methods</h3>
<ul> <li>url($self,$key,$value) <p>Validates that a given value is in an acceptable URL format</p> </li> <li>urlspec($self,$key,$value) <p>Validates that the URL to a META.yml specification is a known one.</p> </li> <li>string_or_undef($self,$key,$value) <p>Validates that the value is either a string or an undef value. Bit of a catchall function for parts of the data structure that are completely user defined.</p> </li> <li>string($self,$key,$value) <p>Validates that a string exists for the given key.</p> </li> <li>file($self,$key,$value) <p>Validate that a file is passed for the given key. This may be made more thorough in the future. For now it acts like \&amp;string.</p> </li> <li>exversion($self,$key,$value) <p>Validates a list of versions, e.g. '&lt;= 5, &gt;=2, ==3, !=4, &gt;1, &lt;6, 0'.</p> </li> <li>version($self,$key,$value) <p>Validates a single version string. Versions of the type '5.8.8' and '0.00_00' are both valid. A leading 'v' like 'v1.2.3' is also valid.</p> </li> <li>boolean($self,$key,$value) <p>Validates for a boolean value. Currently these values are '1', '0', 'true', 'false', however the latter 2 may be removed.</p> </li> <li>license($self,$key,$value) <p>Validates that a value is given for the license. Returns 1 if an known license type, or 2 if a value is given but the license type is not a recommended one.</p> </li> <li>resource($self,$key,$value) <p>Validates that the given key is in CamelCase, to indicate a user defined keyword.</p> </li> <li>keyword($self,$key,$value) <p>Validates that key is in an acceptable format for the META.yml specification, i.e. any in the character class [-_a-z].</p> <p>For user defined keys, although not explicitly stated in the specifications (v1.0 - v1.4), the convention is to precede the key with a pattern matching qr{\Ax_}i. Following this any character from the character class [-_a-zA-Z] can be used. This clarification has been added to v2.0 of the specification.</p> </li> <li>identifier($self,$key,$value) <p>Validates that key is in an acceptable format for the META.yml specification, for an identifier, i.e. any that matches the regular expression qr/[a-z][a-z_]/i.</p> </li> <li>module($self,$key,$value) <p>Validates that a given key is in an acceptable module name format, e.g. 'Test::CPAN::Meta::JSON::Version'.</p> </li> <li>release_status($self,$key,$value) <p>Validates that the value for 'release_status' is set appropriately for one of 'stable', 'testing' or 'unstable'.</p> </li> <li>custom_1($self,$key,$value) <p>Validates custom keys based on camelcase only.</p> </li> <li>custom_2($self,$key,$value) <p>Validates custom keys based on user defined (i.e. /^[xX]_/) only.</p> </li> <li>phase($self,$key,$value) <p>Validates for a legal phase of a pre-requisite map.</p> </li> <li>relation($self,$key,$value) <p>Validates for a legal relation, within a phase, of a pre-requisite map.</p> </li> <li>anything($self,$key,$value) <p>Usually reserved for user defined structures, allowing them to be considered valid without a need for a specification definition for the structure.</p> </li>
</ul> <h2>BUGS, PATCHES &amp; FIXES</h2>
<p>There are no known bugs at the time of this release. However, if you spot a bug or are experiencing difficulties that are not explained within the POD documentation, please send an email to barbie@cpan.org or submit a bug to the RT system (http://rt.cpan.org/Public/Dist/Display.html?Name=Test-CPAN-Meta-JSON). However, it would help greatly if you are able to pinpoint problems or even supply a patch.</p>
<p>Fixes are dependent upon their severity and my availability. Should a fix not be forthcoming, please feel free to (politely) remind me.</p> <h2>AUTHOR</h2>
<p>Barbie, &lt;barbie@cpan.org&gt; for Miss Barbell Productions, &lt;http://www.missbarbell.co.uk&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 2009-2015 Barbie for Miss Barbell Productions
  This distribution is free software; you can redistribute it and/or
  modify it under the Artistic Licence v2.
</pre>
