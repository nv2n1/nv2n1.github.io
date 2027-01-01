---
title: "Mail::AuthenticationResults::Header(3)"
name: "mail-authenticationresults-header"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-header/"
description: "Mail::AuthenticationResults::Header – Class modelling the Entire Authentication Results Header set"
---

<p>Mail::AuthenticationResults::Header – Class modelling the Entire Authentication Results Header set</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>This class represents the main Authentication Results set</p>
<p>Please see Mail::AuthenticationResults::Header::Base</p> <h2>METHODS</h2> <h3>set_indent_by( $value )</h3>
<p>Number of spaces to indent by for <b>as_string()</b></p> <h3><b>indent_by()</b></h3>
<p>Return the number of spaces for <b>as_string()</b> to indent by</p> <h3>set_indent_on( $class )</h3>
<p>The given class will be indented</p> <h3>clear_indent_on( $class )</h3>
<p>The given class will not be indented</p> <h3>indent_on( $class )</h3>
<p>Should the given class be indented</p> <h3>set_eol( $eol )</h3>
<p>Set the eol style for as_string</p> <h3><b>eol()</b></h3>
<p>Return the current eol style</p> <h3><b>fold_at()</b></h3>
<p>Return the current fold at value if set</p>
<p>Strings will be folded if longer than this value where possible.</p> <h3>set_fold_at( $fold_at )</h3>
<p>set the current fold_at value for as_string</p>
<p>Strings will be folded if longer than this value where possible.</p> <h3><b>force_fold_at()</b></h3>
<p>Return the current force fold at value if set</p>
<p>Strings WILL be folded if longer than this value.</p> <h3>set_force_fold_at( $fold_at )</h3>
<p>set the current force_fold_at value for as_string</p>
<p>Strings WILL be folded if longer than this value.</p> <h3>set_indent_style( $style )</h3>
<p>Set the as_string indenting style</p>
<p>Options are none, entry, subentry, full</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
