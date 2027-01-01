---
title: "Type::Params::Alternatives(3)"
name: "type-params-alternatives"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-params-alternatives/"
description: "Type::Params::Alternatives – subclass of Type::Params::Signature for \"multi\" signatures"
---

<p>Type::Params::Alternatives – subclass of Type::Params::Signature for &quot;multi&quot; signatures</p> <h2>STATUS</h2>
<p>This module is not covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This is mostly internal code, but can be used to provide basic introspection for signatures.</p>
<p>This module is a subclass of Type::Parameters::Signature, so inherits attributes and methods from that.</p> <h3>Constructor</h3>
<dl> 
<dt>new(%attributes)</dt> 

</dl> <h3>Attributes</h3>
<p>All attributes are read-only.</p>
<dl> 
<dt>&quot;base_options&quot; <b>HashRef</b></dt> 
 
<dt>&quot;alternatives&quot; <b>ArrayRef[HashRef|ArrayRef|CodeRef]</b></dt> 
 
<dt>&quot;sig_class&quot; <b>ClassName</b></dt> 
 
<dt>&quot;meta_alternatives&quot; <b>ArrayRef[HashRef]</b></dt> 
<dd>Automatically built from &quot;alternatives&quot;; do not set this yourself.</dd> 
<dt>&quot;parameters&quot; <b>ArrayRef</b></dt> 
<dd>Overridden from parent class to always return the empty arrayref.</dd> 
<dt>&quot;message&quot; <b>Str</b></dt> 
<dd>Error message to be thrown when none of the alternatives match. This is a bare attribute with no accessor method.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Type::Params, Type::Params::Signature.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
