---
title: "Code::TidyAll::Role::GenericExecutable(3)"
name: "code-tidyall-role-genericexecutable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-role-genericexecutable/"
description: "Code::TidyAll::Role::GenericExecutable – A role for plugins which allow you to use any executable as a transformer or validator"
---

<p>Code::TidyAll::Role::GenericExecutable – A role for plugins which allow you to use any executable as a transformer or validator</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    package Whatever;
    use Moo;
    with 'Code::TidyAll::Role::GenericExecutable';</code></pre><h2>DESCRIPTION</h2>
<p>This role exists for the benefit of the Code::TidyAll::Plugin::GenericTransformer and Code::TidyAll::Plugin::GenericValidator plugin classes.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>cmd</dt> 
<dd>This attribute is require for any class which consumes this role.</dd> 
<dt>file_flag</dt> 
<dd>If this is set then this flag is used to indicate the file passed to the command, for example something like &quot;-f&quot;, &quot;--file&quot;, or &quot;--input&quot;. By default, the file is simply passed as the last argument to the command.</dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
