---
title: "Module::Build::Pluggable::GithubMeta(3)"
name: "module-build-pluggable-githubmeta"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-build-pluggable-githubmeta/"
description: "Module::Build::Pluggable::GithubMeta – A Module::Build extension to include GitHub meta information in META.yml"
---

<p>Module::Build::Pluggable::GithubMeta – A Module::Build extension to include GitHub meta information in META.yml</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Build::Pluggable qw(
        GithubMeta
    );
    my $builder = Module::Build::Pluggable-&gt;new(
        ...
    );
    $builder-&gt;crate_build_script();</code></pre><h2>DESCRIPTION</h2>
<p>Module::Build::GithubMeta is a Module::Build extension to include GitHub http://github.com meta information in META.yml.</p>
<p>It automatically detects if the distribution directory is under git version control and whether the origin is a GitHub repository and will set the repository and homepage meta in META.yml to the appropriate URLs for GitHub.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Based on code from Module::Install::GithubMeta by Chris &quot;BinGOs&quot; Williams, Based on code from Module::Install::Repository by Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>Copyright © Tokuhiro Matsuno, Chris Williams and Tatsuhiko Miyagawa</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>Module::Build::Pluggable</p>
