---
title: "Class::MethodMaker::OptExt(3)"
name: "class-methodmaker-optext"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-methodmaker-optext/"
description: "Class::MethodMaker::OptExt – Constants for C::MM's option extension mechanism"
---

<p>Class::MethodMaker::OptExt – Constants for C::MM's option extension mechanism</p> <h2>SYNOPSIS</h2>
<p>This class is internal to Class::MethodMaker and should not be used by any clients. It is not part of the public API.</p><h2>DESCRIPTION</h2>
<p>This class contains the constants used by Class::MethodMaker to determine the names of its methods dependent upon options invoked.</p> <h2>CLASS CONSTANTS</h2> <h3>OPTEXT</h3>
<p>OPTEXT is a map from options that are implemented as method extensions to the option parameters.</p>
<p>Parameter keys are:</p>
<dl> 
<dt>encode</dt> 
<dd>code number (to allow the option combination to be encoded whilst keeping the length of the subr name no more than 8 chars). encode is required for all opts (for determining method extension), and must be a power of two.</dd> 
<dt>refer</dt> 
<dd>Code for referring to storage (default: '$_[0]-&gt;{$name}').</dd> 
<dt>decl</dt> 
<dd>Code for declaring storage.</dd> 
<dt>postac</dt> 
<dd>Code to execute immediately after any assignment check --- for example, to initialize storage if necessary</dd> 
<dt>asgnchk</dt> 
<dd>Code for checking assignments.</dd> 
<dt>defchk</dt> 
<dd>Code for default checking.</dd> 
<dt>reset</dt> 
<dd>Code to execute when resetting an element</dd> 
<dt>read</dt> 
<dd>Code to execute each time an value is read</dd> 
<dt>store</dt> 
<dd>Code to execute each time a value is stored</dd>
</dl>  <h2>CLASS HIGHER-LEVEL FUNCTIONS</h2> <h3>encode</h3>
<p>Take a set of options, return a two-letter code being the extension to add to the method to incorporate the extensions, and a list (arrayref) of the extensions represented.</p>
<dl> 
<dt>SYNOPSIS</dt> 
<dd> <pre>  my ($ext, $opt) =
    Class::MethodMaker::OptExt-&gt;encode([qw( static type foobar )]);
    </pre> </dd> 
<dt>ARGUMENTS</dt> 

</dl> <dl> 
<dt>options</dt> 
<dd>The options to encode, as an arrayref of option names</dd>
</dl> 
<dl> 
<dt>RETURNS</dt> 

</dl> <dl> 
<dt>ext</dt> 
<dd>A code (string) to append to a methodname to represent the options used.</dd> 
<dt>opts</dt> 
<dd>The options represented by the ext . This is generally a subset of the of those provided in options, for not all general options are handled by an encoded methodname.</dd>
</dl>         <h2>REPORTING BUGS</h2>
<p>Email the development mailing list &quot;class-mmaker-devel@lists.sourceforge.net&quot;.</p> <h2>AUTHOR</h2>
<p>Martyn J. Pearce</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Martyn J. Pearce. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
