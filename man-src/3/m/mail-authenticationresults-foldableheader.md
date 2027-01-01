---
title: "Mail::AuthenticationResults::FoldableHeader(3)"
name: "mail-authenticationresults-foldableheader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-foldableheader/"
description: "Mail::AuthenticationResults::FoldableHeader – Class for modelling a foldable header string"
---

<p>Mail::AuthenticationResults::FoldableHeader – Class for modelling a foldable header string</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Class representing a foldable Authentication Results header string</p> <h2>METHODS</h2> <h3>new( $args )</h3>
<p>Return a new instance of this class</p> <h3><b>eol()</b></h3>
<p>Return the current eol marker.</p> <h3>set_eol( $eol )</h3>
<p>Set the current eol marker.</p> <h3><b>indent()</b></h3>
<p>Return the current base indent string.</p>
<p>Defaults to 4 spaces.</p> <h3>set_indent( $indent )</h3>
<p>Set the current base indent string.</p> <h3><b>sub_indent()</b></h3>
<p>Return the current fold indent string. This is added to the current indent for folded headers.</p>
<p>Defaults to 2 spaces.</p> <h3>set_sub_indent( $indent )</h3>
<p>Set the current fold indent string.</p> <h3><b>try_fold_at()</b></h3>
<p>Return the length of header line for triggering a fold attempt</p> <h3>set_try_fold_at( $length )</h3>
<p>Set the length of header line for triggering a fold attempt.</p>
<p>Defaults to 800.</p> <h3><b>force_fold_at()</b></h3>
<p>Return the length of header line for forcing a fold.</p> <h3>set_force_fold_at( $length )</h3>
<p>Set the length of header line for forcing a fold.</p>
<p>Defaults to 900.</p> <h3>string( $string )</h3>
<p>Add $string to this header string</p>
<p>In this context, string can include a quoted string, or a string with assignment operators embedded within it. A string is a unit of data which we do not want to break with a fold.</p> <h3>space( $string )</h3>
<p>Add a space $string to this header string</p>
<p>In this context, a space can be a single space, multiple spaces, or a folding space. A space is a unit of data which would be an ideal spot to insert a fold.</p> <h3>separator( $string )</h3>
<p>Add a separator $string to this header string</p>
<p>In this context, a separator is the ; string or the / string.</p> <h3>comment( $string )</h3>
<p>Add a comment $string to this header string</p>
<p>In this context, a comment is a comment string. A comment is a unit of data which we do not want to break with a fold.</p> <h3>assignment( $string )</h3>
<p>Add an assignment $string to this header string</p>
<p>In this context, as assignment is the = string.</p> <h3><b>as_string()</b></h3>
<p>Return the current header string</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
