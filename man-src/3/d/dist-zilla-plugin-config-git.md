---
title: "Dist::Zilla::Plugin::Config::Git(3)"
name: "dist-zilla-plugin-config-git"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-config-git/"
description: "Dist::Zilla::Plugin::Config::Git – Plugin configuration containing settings for a Git repo"
---

<p>Dist::Zilla::Plugin::Config::Git – Plugin configuration containing settings for a Git repo</p> <h2>SYNOPSIS</h2>
<pre><code>    [Config::Git / Git::main]
    remote        = origin
    local_branch  = master
    remote_branch = master
    allow_dirty   = dist.ini
    allow_dirty   = README
    allow_dirty   = qr{\w+\.ini}
    changelog     = Changes
 
    [Git::CheckFor::CorrectBranch]
    git_config = Git::main
 
    [@Git]
    git_config = Git::main
 
    ; etc.</code></pre><h2>DESCRIPTION</h2>
<p>This is a configuration plugin for Git repo/branch information. A configuration plugin is sort of like a Stash, but is better suited for intra-plugin data sharing, using distro (not user) data.</p>
<p>Why use this? To provide a standard set of information to other Git plugins easily, especially if the repo data is non-standard, or if you need more than one set of data.</p> <h2>OPTIONS</h2> <h3>remote</h3>
<p>Name of the remote repo, in standard Git repo format (refspec or git URL).</p>
<p>Default is &quot;origin&quot;.</p> <h3>local_branch</h3>
<p>Name of the local branch name.</p>
<p>Default is &quot;master&quot;.</p> <h3>remote_branch</h3>
<p>Name of the remote branch name.</p>
<p>Default is &quot;master&quot;.</p> <h3>allow_dirty</h3>
<p>Filenames of files in the local repo that are allowed to have modifications prior to a write action, such as a commit. Multiple lines are allowed. Any strings in standard &quot;qr&quot; notation are interpreted as regular expressions.</p>
<p>Default is &quot;dist.ini&quot; and whatever changelog is set to.</p> <h3>changelog</h3>
<p>Name of your change log.</p>
<p>Default is &quot;Changes&quot;.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Kent Fredric and Karen Etheridge for implementation discussion. Graham Knop for continuous code reviews.</p> <h2>AVAILABILITY</h2>
<p>The project homepage is &lt;https://github.com/SineSwiper/Dist-Zilla-Plugin-Config-Git&gt;.</p>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you, or see &lt;https://metacpan.org/module/Dist::Zilla::Plugin::Config::Git/&gt;.</p> <h2>SUPPORT</h2> <h3>Internet Relay Chat</h3>
<p>You can get live help by using IRC ( Internet Relay Chat ). If you don't know what IRC is, please read this excellent guide: &lt;http://en.wikipedia.org/wiki/Internet_Relay_Chat&gt;. Please be courteous and patient when talking to us, as we might be busy or sleeping! You can join those networks/channels and get help:</p>
<dl> 
<dt>•</dt> 
<dd>irc.perl.org <p>You can connect to the server at 'irc.perl.org' and talk to this person for help: SineSwiper.</p> </dd>
</dl> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests via &lt;https://github.com/SineSwiper/Dist-Zilla-Plugin-Config-Git/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Brendan Byrd &lt;BBYRD@CPAN.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Graham Knop &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2013 by Brendan Byrd.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
