---
title: "App::ClusterSSH::L10N::en(3)"
name: "app-clusterssh-l10n-en"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-clusterssh-l10n-en/"
description: "App::ClusterSSH::L10N::en – Locale::Maketext based translation module for ClusterSSH."
---

<pre><code>    use App::ClusterSSH::L10N;
    my $lang = ClusterSSH::L10N-&gt;get_handle('en');
    $lang-&gt;maketext('text to localise with args [_1]', $arg1);</code></pre><h2>DESCRIPTION</h2>
<p>Locale::Maketext based translation module for ClusterSSH. See Locale::Maketext for more information and usage.</p> <h2>METHODS</h2>
<p>No method are exported. See Locale::Maketext.</p>
