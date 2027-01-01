---
title: "Perl::Critic::Policy::Modules::ProhibitEvilModules(3)"
name: "perl-critic-policy-modules-prohibitevilmodules"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-prohibitevilmodules/"
description: "Perl::Critic::Policy::Modules::ProhibitEvilModules – Ban modules that aren't blessed by your shop."
---

<p>Perl::Critic::Policy::Modules::ProhibitEvilModules – Ban modules that aren't blessed by your shop.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Use this policy if you wish to prohibit the use of specific modules. These may be modules that you feel are deprecated, buggy, unsupported, insecure, or just don't like.</p> <h2>CONFIGURATION</h2>
<p>The set of prohibited modules is configurable via the &quot;modules&quot; and &quot;modules_file&quot; options.</p>
<p>The value of &quot;modules&quot; should be a string of space-delimited, fully qualified module names and/or regular expressions. An example of prohibiting two specific modules in a <i>.perlcriticrc</i> file:</p>

<pre>    [Modules::ProhibitEvilModules]
    modules = Getopt::Std Autoload
</pre>
<p>Regular expressions are identified by values beginning and ending with slashes. Any module with a name that matches &quot;m/pattern/&quot; will be forbidden. For example:</p>

<pre>    [Modules::ProhibitEvilModules]
    modules = /Acme::/
</pre>
<p>would cause all modules that match &quot;m/Acme::/&quot; to be forbidden.</p>
<p>In addition, you can override the default message (&quot;Prohibited module &quot;<i>module</i>&quot; used&quot;) with your own, in order to give suggestions for alternative action. To do so, put your message in curly braces after the module name or regular expression. Like this:</p>

<pre>    [Modules::ProhibitEvilModules]
    modules = Fatal {Found use of Fatal. Use autodie instead} /Acme::/ {We don't use joke modules}
</pre>
<p>Similarly, the &quot;modules_file&quot; option gives the name of a file containing specifications for prohibited modules. Only one module specification is allowed per line and comments start with an octothorp and run to end of line; no curly braces are necessary for delimiting messages:</p>

<pre>    Evil     # Prohibit the &quot;Evil&quot; module and use the default message.
    # Prohibit the &quot;Fatal&quot; module and give a replacement message.
    Fatal Found use of Fatal. Use autodie instead.
    # Use a regular expression.
    /Acme::/     We don't use joke modules.
</pre>
<p>By default, the modules that have been deprecated by the Perl 5 Porters are reported; at the time of writing these are Class::ISA, Pod::Plainer, Shell, and Switch. Specifying a value for the &quot;modules&quot; option will override this.</p> <h2>NOTES</h2>
<p>Note that this policy doesn't apply to pragmas.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
