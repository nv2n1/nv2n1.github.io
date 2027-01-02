---
title: "Code::TidyAll::Plugin::GenericTransformer(3)"
name: "code-tidyall-plugin-generictransformer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-generictransformer/"
description: "Code::TidyAll::Plugin::GenericTransformer – A plugin to run any executable as a transformer"
---

<p>Code::TidyAll::Plugin::GenericTransformer – A plugin to run any executable as a transformer</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    # In your tidyall config
    [GenericTransformer / JSONOrderedTidy]
    cmd = json-ordered-tidy
    argv = -stdout
    ok_exit_codes = 0 1</code></pre><h2>DESCRIPTION</h2>
<p>This plugin allows you to define any executable as a transformer.</p> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>cmd</h3>
<p>This is the command to be run. This is required.</p> <h3>argv</h3>
<p>This is a string containing additional arguments to be passed to the command. These arguments will always be passed.</p> <h3>file_flag</h3>
<p>This is the flag used to tell the command what file to operate on, if it has one.</p>
<p>By default, the file is simply passed as the last argument. However, many commands will want this passed with a flag like &quot;-f&quot;, &quot;--file&quot;, or &quot;--input&quot;.</p> <h3>ok_exit_codes</h3>
<p>By default, any exit code other than 0 is considered an exception. However, many commands use their exit code to indicate that there was a validation issue as opposed to an exception.</p>
<p>You can specify multiple exit codes either by listing &quot;ok_exit_codes&quot; multiple times or as a space-separate list.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
