---
title: "JSON::Pointer::Syntax(3)"
name: "json-pointer-syntax"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-pointer-syntax/"
description: "JSON::Pointer::Syntax – JSON Pointer syntax functions"
---

<p>JSON::Pointer::Syntax – JSON Pointer syntax functions</p> <h2>VERSION</h2>
<p>This document describes JSON::Pointer::Syntax version 0.07.</p>  <h2>DESCRIPTION</h2>
<p>This module is internal only.</p> <h2>FUNCTIONS</h2> <h3>escape_reference_token($unescaped_reference_token :Str) :Str</h3> <h3>unescape_reference_token($escaped_reference_token :Str) :Str</h3> <h3>tokenize($pointer :Str) : Array/ArrayRef</h3> <h3>as_pointer(\@tokens) :Str</h3> <h3>is_array_numeric_index($token) :Int</h3> <h2>DEPENDENCIES</h2>
<p>Perl 5.8.1 or later.</p> <h2>BUGS</h2>
<p>All complex software has bugs lurking in it, and this module is no exception. If you find a bug please either email me, or add the bug to cpan-RT.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>perl</dt> 
 
<dt>Class::Accessor::Lite</dt> 

</dl> <h2>AUTHOR</h2>
<p>Toru Yamaguchi &lt;zigorou at cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2013, Toru Yamaguchi. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
