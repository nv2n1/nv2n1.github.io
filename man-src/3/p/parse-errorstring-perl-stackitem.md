---
title: "Parse::ErrorString::Perl::StackItem(3)"
name: "parse-errorstring-perl-stackitem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-errorstring-perl-stackitem/"
description: "Parse::ErrorString::Perl::StackItem – a Perl stack item object"
---

<p>Parse::ErrorString::Perl::StackItem – a Perl stack item object</p> <h2>DESCRIPTION</h2>
<dl> 
<dt>sub</dt> 
<dd>The subroutine that was called, qualified with a package name (as printed by &quot;use diagnostics&quot;).</dd> 
<dt>file</dt> 
<dd>File where subroutine was called. See &quot;file&quot; in &quot;Parse::ErrorString::Perl::ErrorItem&quot;.</dd> 
<dt>file_abspath</dt> 
<dd>See &quot;file_abspath&quot; in &quot;Parse::ErrorString::Perl::ErrorItem&quot;.</dd> 
<dt>file_msgpath</dt> 
<dd>See &quot;file_msgpath&quot; in &quot;Parse::ErrorString::Perl::ErrorItem&quot;.</dd> 
<dt>line</dt> 
<dd>The line where the subroutine was called.</dd>
</dl>
<p># Copyright 2008-2013 The Padre development team as listed in Padre.pm. # LICENSE # This program is free software; you can redistribute it and/or # modify it under the same terms as Perl 5 itself.</p>
