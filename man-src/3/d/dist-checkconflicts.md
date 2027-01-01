---
title: "Dist::CheckConflicts(3)"
name: "dist-checkconflicts"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-checkconflicts/"
description: "Dist::CheckConflicts – declare version conflicts for your dist"
---

<p>Dist::CheckConflicts – declare version conflicts for your dist</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dist::CheckConflicts
        -dist =&gt; 'Class-MOP',
        -conflicts =&gt; {
            'Moose'                =&gt; '1.14',
            'namespace::autoclean' =&gt; '0.08',
        },
        -also =&gt; [
            'Package::Stash::Conflicts',
        ];
    __PACKAGE__-&gt;check_conflicts;</code></pre><h2>DESCRIPTION</h2>
<p>One shortcoming of the CPAN clients that currently exist is that they have no way of specifying conflicting downstream dependencies of modules. This module attempts to work around this issue by allowing you to specify conflicting versions of modules separately, and deal with them after the module is done installing.</p>
<p>For instance, say you have a module &quot;Foo&quot;, and some other module &quot;Bar&quot; uses &quot;Foo&quot;. If &quot;Foo&quot; were to change its API in a non-backwards-compatible way, this would cause &quot;Bar&quot; to break until it is updated to use the new API. &quot;Foo&quot; can't just depend on the fixed version of &quot;Bar&quot;, because this will cause a circular dependency (because &quot;Bar&quot; is already depending on &quot;Foo&quot;), and this doesn't express intent properly anyway - &quot;Foo&quot; doesn't use &quot;Bar&quot; at all. The ideal solution would be for there to be a way to specify conflicting versions of modules in a way that would let CPAN clients update conflicting modules automatically after an existing module is upgraded, but until that happens, this module will allow users to do this manually.</p>
<p>This module accepts a hash of options passed to its &quot;use&quot; statement, with these keys being valid:</p>
<dl> 
<dt>-conflicts</dt> 
<dd>A hashref of conflict specifications, where keys are module names, and values are the last broken version - any version greater than the specified version should work.</dd> 
<dt>-also</dt> 
<dd>Additional modules to get conflicts from (potentially recursively). This should generally be a list of modules which use Dist::CheckConflicts, which correspond to the dists that your dist depends on. (In an ideal world, this would be intuited directly from your dependency list, but the dependency list isn't available outside of build time).</dd> 
<dt>-dist</dt> 
<dd>The name of the distribution, to make the error message from check_conflicts more user-friendly.</dd>
</dl>
<p>The methods listed below are exported by this module into the module that uses it, so you should call these methods on your module, not Dist::CheckConflicts.</p>
<p>As an example, this command line can be used to update your modules, after installing the &quot;Foo&quot; dist (assuming that &quot;Foo::Conflicts&quot; is the module in the &quot;Foo&quot; dist which uses Dist::CheckConflicts):</p>

<pre>    perl -MFoo::Conflicts -e'print &quot;$_\n&quot;
        for map { $_-&gt;{package} } Foo::Conflicts-&gt;calculate_conflicts' | cpanm
</pre>
<p>As an added bonus, loading your conflicts module will provide warnings at runtime if conflicting modules are detected (regardless of whether they are loaded before or afterwards).</p> <h2>METHODS</h2> <h3>conflicts</h3>
<p>Returns the conflict specification (the &quot;-conflicts&quot; parameter to &quot;import()&quot;), as a hash.</p> <h3>dist</h3>
<p>Returns the dist name (either as specified by the &quot;-dist&quot; parameter to &quot;import()&quot;, or the package name which &quot;use&quot;d this module).</p> <h3>check_conflicts</h3>
<p>Examine the modules that are currently installed, and throw an exception with useful information if any modules are at versions which conflict with the dist.</p> <h3>calculate_conflicts</h3>
<p>Examine the modules that are currently installed, and return a list of modules which conflict with the dist. The modules will be returned as a list of hashrefs, each containing &quot;package&quot;, &quot;installed&quot;, and &quot;required&quot; keys.</p> <h2>BUGS</h2>
<p>No known bugs.</p>
<p>Please report any bugs to GitHub Issues at &lt;https://github.com/doy/dist-checkconflicts/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Module::Install::CheckConflicts</p>
<p>Dist::Zilla::Plugin::Conflicts</p> <h2>SUPPORT</h2>
<p>You can find this documentation for this module with the perldoc command.</p>

<pre>    perldoc Dist::CheckConflicts
</pre>
<p>You can also look for information at:</p>
<ul> <li>MetaCPAN <p>&lt;https://metacpan.org/release/Dist-CheckConflicts&gt;</p> </li> <li>Github <p>&lt;https://github.com/doy/dist-checkconflicts&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Dist-CheckConflicts&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Dist-CheckConflicts&gt;</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
