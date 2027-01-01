---
title: "Config::Grammar::Dynamic(3)"
name: "config-grammar-dynamic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-grammar-dynamic/"
description: "Config::Grammar::Dynamic – A grammar-based, user-friendly config parser"
---

<p>Config::Grammar::Dynamic – A grammar-based, user-friendly config parser</p> <h2>DESCRIPTION</h2>
<p>Config::Grammar::Dynamic is like Config::Grammar but with some additional features useful for building configuration grammars that are dynamic, i.e. where the syntax changes according to configuration entries in the same file.</p>
<p>The following keys can be additionally specified in the grammar when using this module:</p> <h3>Special Section Keys</h3>
<dl> 
<dt>_dyn</dt> 
<dd>A subroutine reference (function pointer) that will be called when a new section of this syntax is encountered. The subroutine will get three arguments: the syntax of the section name (string or regexp), the actual name encountered (this will be the same as the first argument for non-regexp sections) and a reference to the grammar tree of the section. This subroutine can then modify the grammar tree dynamically.</dd> 
<dt>_dyndoc</dt> 
<dd>A hash reference that lists interesting names for the section that should be documented. The keys of the hash are the names and the values in the hash are strings that can contain an explanation for the name. The <b>_dyn()</b> subroutine is then called for each of these names and the differences of the resulting grammar and the original one are documented. This module can currently document differences in the _vars list, listing new variables and removed ones, and differences in the _sections list, listing the new and removed sections.</dd> 
<dt>_recursive</dt> 
<dd>Array containing the list of those sub-sections that are <i>recursive</i>, ie. that can contain a new sub-section with the same syntax as themselves. <p>The same effect can be accomplished with circular references in the grammar tree or a suitable <b>_dyn</b> section subroutine (see below}, so this facility is included just for convenience.</p> </dd>
</dl> <h3>Special Variable Keys</h3>
<dl> 
<dt>_dyn</dt> 
<dd>A subroutine reference (function pointer) that will be called when the variable is assigned some value in the config file. The subroutine will get three arguments: the name of the variable, the value assigned and a reference to the grammar tree of this section. This subroutine can then modify the grammar tree dynamically. <p>Note that no <b>_dyn()</b> call is made for default and inherited values of the variable.</p> </dd> 
<dt>_dyndoc</dt> 
<dd>A hash reference that lists interesting values for the variable that should be documented. The keys of the hash are the values and the values in the hash are strings that can contain an explanation for the value. The <b>_dyn()</b> subroutine is then called for each of these values and the differences of the resulting grammar and the original one are documented. This module can currently document differences in the _vars list, listing new variables and removed ones, and differences in the _sections list, listing the new and removed sections.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2005 by ETH Zurich. All rights reserved. Copyright (c) 2007 by David Schweikert. All rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHORS</h2>
<p>David Schweikert, Tobias Oetiker, Niko Tyni</p>
