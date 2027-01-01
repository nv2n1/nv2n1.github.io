---
title: "App::ClusterSSH::L10N(3)"
name: "app-clusterssh-l10n"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-l10n/"
description: "App::ClusterSSH::L10N – Locale::Maketext based translation module for ClusterSSH."
---

<pre><code>    use ClusterSSH::L10N;
    my $lang = ClusterSSH::L10N-&gt;get_handle('en');
    $lang-&gt;maketext('text to localise with args [_1]', $arg1);</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Maketext based translation module for ClusterSSH. See Locale::Maketext for more information and usage.</p>
<p>NOTE: the default language of this module is English.</p> <h2>METHODS</h2>
<p>See Locale::Maketext - there are currently no extra methods in this module.</p>
