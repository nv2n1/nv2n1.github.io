---
title: "Code::TidyAll::Role::RunsCommand(3)"
name: "code-tidyall-role-runscommand"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-role-runscommand/"
description: "Code::TidyAll::Role::RunsCommand – A role for plugins which run external commands"
---

<p>Code::TidyAll::Role::RunsCommand – A role for plugins which run external commands</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    package Whatever;
    use Moo;
    with 'Code::TidyAll::Role::RunsCommand';</code></pre><h2>DESCRIPTION</h2>
<p>This is a a role for plugins which run external commands</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>cmd</dt> 
<dd>The command to run. This is just the executable and should not include additional arguments.</dd>
</dl> <h2>METHODS</h2> <h3>_run_or_die(@argv)</h3>
<p>This method run the plugin's command, combining any values provided to the plugin's &quot;argv&quot; attribute with those passed to the method.</p>
<p>The plugin's &quot;argv&quot; attribute is parsed with the &quot;shellwords&quot; subroutine from Text::ParseWords in order to turn the &quot;argv&quot; string into a list. This ensures that running the command does not spawn an external shell.</p>
<p>The @argv passed to the command comes after the values from &quot;argv&quot; attribute. The assumption is that this will be what passes a file or source string to the external command.</p>
<p>If the command exits with a non-zero status, then this method throws an exception. The error message it throws include the command that was run (with arguments), the exit status, any signal received by the command, and the command's output.</p>
<p>Both &quot;stdout&quot; and &quot;stderr&quot; from the command are combined into a single string returned by the method.</p> <h3>_is_bad_exit_code($code)</h3>
<p>This method returns true if the exit code is bad and false otherwise. By default all non-zero codes are bad, but some programs may be expected to exit non-0 when they encounter validation/tidying issues.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
