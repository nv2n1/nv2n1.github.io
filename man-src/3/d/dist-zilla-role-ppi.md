---
title: "Dist::Zilla::Role::PPI(3)"
name: "dist-zilla-role-ppi"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-ppi/"
description: "Dist::Zilla::Role::PPI – a role for plugins which use PPI"
---

<p>Dist::Zilla::Role::PPI – a role for plugins which use PPI</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This role provides some common utilities for plugins which use PPI.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>ppi_document_for_file</h3>
<pre>  my $document = $self-&gt;ppi_document_for_file($file);
</pre>
<p>Given a dzil file object (anything that does Dist::Zilla::Role::File), this method returns a new PPI::Document for that file's content.</p>
<p>Internally, this method caches these documents. If multiple plugins want a document for the same file, this avoids reparsing it.</p> <h3>save_ppi_document_to_file</h3>
<pre>  my $document = $self-&gt;save_ppi_document_to_file($document,$file);
</pre>
<p>Given a PPI::Document and a dzil file object (anything that does Dist::Zilla::Role::File), this method saves the serialized document in the file.</p>
<p>It also updates the internal PPI document cache with the new document.</p> <h3>document_assigns_to_variable</h3>
<pre>  if( $self-&gt;document_assigns_to_variable($document, '$FOO')) { ... }
</pre>
<p>This method returns true if the document assigns to the given variable (the sigil must be included).</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
