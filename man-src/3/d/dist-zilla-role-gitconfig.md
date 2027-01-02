---
title: "Dist::Zilla::Role::GitConfig(3)"
name: "dist-zilla-role-gitconfig"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-gitconfig/"
description: "Dist::Zilla::Role::GitConfig – Easy role to add git_config option to most plugins"
---

<p>Dist::Zilla::Role::GitConfig – Easy role to add git_config option to most plugins</p> <h2>SYNOPSIS</h2>
<pre><code>    package Dist::Zilla::Plugin::GitReleasePlugin;
 
    use Moose;
 
    with 'Dist::Zilla::Role::BeforeRelease';
    with 'Dist::Zilla::Role::GitConfig';
 
    sub _git_config_mapping { +{
       push_to   =&gt; '%{remote}s %{local_branch}s:%{remote_branch}s',
       changelog =&gt; '%{changelog}s',
    } }</code></pre><h2>DESCRIPTION</h2>
<p>This is an easy-to-use role for plugins to enable usage of Config::Git configurations.</p> <h2>REQUIREMENTS</h2> <h3>_git_config_mapping</h3>
<p>Hashref of option to errf string mappings.</p>
<p>The mappings don't work for &quot;allow_dirty&quot;. These are (currently) hardcoded to map to &quot;allow_dirty&quot; and &quot;allow_dirty_match&quot; options directly.</p> <h2>AVAILABILITY</h2>
<p>The project homepage is &lt;https://github.com/SineSwiper/Dist-Zilla-Plugin-Config-Git&gt;.</p>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you, or see &lt;https://metacpan.org/module/Dist::Zilla::Plugin::Config::Git/&gt;.</p> <h2>AUTHOR</h2>
<p>Brendan Byrd &lt;BBYRD@CPAN.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Brendan Byrd.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
