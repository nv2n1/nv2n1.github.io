---
title: "Perl::Critic::Utils::McCabe(3)"
name: "perl-critic-utils-mccabe"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-utils-mccabe/"
description: "Perl::Critic::Utils::McCabe – Functions that calculate the McCabe score of source code."
---

<p>Perl::Critic::Utils::McCabe – Functions that calculate the McCabe score of source code.</p> <h2>DESCRIPTION</h2>
<p>Provides approximations of McCabe scores. The McCabe score of a set of code describes the number of possible paths through it. The functions here approximate the McCabe score by summing the number of conditional statements and operators within a set of code. See &lt;http://en.wikipedia.org/wiki/Cyclomatic_complexity&gt; for some discussion about the McCabe number and other complexity metrics.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a public module. Any changes to its interface will go through a deprecation cycle.</p> <h2>IMPORTABLE SUBS</h2>
<dl> 
<dt>calculate_mccabe_of_sub( $sub )</dt> 
<dd>Calculates an approximation of the McCabe number of the code in a PPI::Statement::Sub.</dd> 
<dt>calculate_mccabe_of_main( $doc )</dt> 
<dd>Calculates an approximation of the McCabe number of all the code in a PPI::Statement::Document that is <b>not</b> contained in a subroutine.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
