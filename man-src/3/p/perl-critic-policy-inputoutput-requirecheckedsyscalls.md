---
title: "Perl::Critic::Policy::InputOutput::RequireCheckedSyscalls(3)"
name: "perl-critic-policy-inputoutput-requirecheckedsyscalls"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-requirecheckedsyscalls/"
description: "Perl::Critic::Policy::InputOutput::RequireCheckedSyscalls – Return value of flagged function ignored."
---

<p>Perl::Critic::Policy::InputOutput::RequireCheckedSyscalls – Return value of flagged function ignored.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>This performs identically to InputOutput::RequireCheckedOpen/Close except that this is configurable to apply to any function, whether core or user-defined.</p>
<p>If your module uses Fatal, Fatal::Exception, or autodie then any functions wrapped by those modules will not trigger this policy. For example:</p>

<pre>    use Fatal qw(open);
    open my $fh, $filename;  # no violation
    close $fh;               # yes violation
    use autodie;
    open $filehandle, $mode, $filename;   # no violation
</pre>
<p>Currently, autodie is not properly treated as a pragma; its lexical effects aren't taken into account.</p> <h2>CONFIGURATION</h2>
<p>This policy watches for a configurable list of function names. By default, it applies to &quot;open&quot;, &quot;print&quot;, &quot;say&quot; and &quot;close&quot;. You can override this to set it to a different list of functions with the &quot;functions&quot; and &quot;exclude_functions&quot; settings. To do this, put entries in a <i>.perlcriticrc</i> file like this:</p>

<pre>    [InputOutput::RequireCheckedSyscalls]
    functions = open opendir read readline readdir close closedir
</pre>
<p>We have defined a few shortcuts for creating this list</p>

<pre>    [InputOutput::RequireCheckedSyscalls]
    functions = :defaults opendir readdir closedir
    [InputOutput::RequireCheckedSyscalls]
    functions = :builtins
    [InputOutput::RequireCheckedSyscalls]
    functions = :all
</pre>
<p>The &quot;:builtins&quot; shortcut above represents all of the builtin functions that have error conditions (about 65 of them, many of them rather obscure).</p>
<p>You can require checking all builtins except &quot;print&quot; by combining the &quot;functions&quot; and &quot;exclude_functions&quot;:</p>

<pre>    [InputOutput::RequireCheckedSyscalls]
    functions = :builtins
    exclude_functions = print
</pre>
<p>This is a lot easier to read than the alternative.</p>
<p>The &quot;:all&quot; is the insane case: you must check the return value of EVERY function call, even &quot;return&quot; and &quot;exit&quot;. Yes, this &quot;feature&quot; is overkill and is wasting CPU cycles on your computer by just existing. Nyah nyah. I shouldn't code after midnight.</p>
<p>If you create a module that exports &quot;autodie&quot; you can tell this policy about it with the &quot;autodie_modules&quot; setting:</p>

<pre>    [InputOutput::RequireCheckedSyscalls]
    autodie_modules = My::Thing
</pre> <h2>CREDITS</h2>
<p>Initial development of this policy was supported by a grant from the Perl Foundation.</p>
<p>This policy module is based heavily on policies written by Andrew Moore &lt;amoore@mooresystems.com&gt;.</p> <h2>AUTHOR</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007-2011 Chris Dolan. Many rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
