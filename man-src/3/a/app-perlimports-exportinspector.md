---
title: "App::perlimports::ExportInspector(3)"
name: "app-perlimports-exportinspector"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-perlimports-exportinspector/"
description: "App::perlimports::ExportInspector – Inspect code for exportable symbols"
---

<p>App::perlimports::ExportInspector – Inspect code for exportable symbols</p> <h2>VERSION</h2>
<p>version 0.000060</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use App::perlimport::ExportInspector ();
    my $ei = App::perlimport::ExportInspector-&gt;new(
        module_name =&gt; 'Carp',
    );
    my $exports = $ei-&gt;explicit_exports;</code></pre><h2>DESCRIPTION</h2>
<p>Inspect modules to see what they might export.</p> <h2>MOTIVATION</h2>
<p>Since we're (maybe) importing symbols as part of this process, we've sandboxed it a little bit by not doing it in App::perlimports directly.</p> <h2>METHODS</h2>
<p>The following methods are available.</p> <h3>implicit_exports</h3>
<p>A HashRef with keys representing symbols which a module implicitly exports (i.e. via &quot;use Module::Name;&quot;. The values represent the import value which you would need in order to explicitly import the symbol. Often these will be the same, but there are exceptions. For example, a type library may export &quot;is_ArrayRef&quot;, but you import it via &quot;use My::Type::Library qw( ArrayRef );&quot;.</p> <h3>explicit_exports</h3>
<p>A HashRef with keys representing symbols which a module explicitly exports (i.e. via &quot;use Module::Name qw( foo bar );&quot;. The values represent the import value which you would need in order to explicitly import the symbol. Often these will be the same, but there are exceptions. For example, a type library may export &quot;is_ArrayRef&quot;, but you import it via &quot;use My::Type::Library qw( ArrayRef );&quot;.</p>
<p>In cases where we cannot be certain about the explicit exports, you can try to fall back to the implicit exports to get an idea of what this module can export.</p> <h3>evals_ok</h3>
<p>Returns true if either implicit or explicit exports can be built without setting $@.</p> <h3>implicit_export_names_match_values</h3>
<p>Returns true if the keys and values in &quot;implicit_exports&quot; match.</p> <h3>explicit_export_names_match_values</h3>
<p>Returns true if the keys and values in &quot;explicit_exports&quot; match.</p> <h3>success_counter</h3>
<p>Returns an integer representing the number of times we were able to execute eval statements for this package which did not pollute $@.</p> <h2>CAVEATS</h2>
<p>This may not work with modules using some creative way of managing symbol exports.</p> <h2>AUTHOR</h2>
<p>Olaf Alders &lt;olaf@wundercounter.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Olaf Alders.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
