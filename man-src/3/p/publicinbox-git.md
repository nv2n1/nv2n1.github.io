---
title: "PublicInbox::Git(3)"
name: "publicinbox-git"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publicinbox-git/"
description: "PublicInbox::Git – git wrapper"
---

<p>PublicInbox::Git – git wrapper</p> <h2>VERSION</h2>
<p>version 1.0</p> <h2>SYNOPSIS</h2>
<pre><code>        use PublicInbox::Git;
        chomp(my $git_dir = `git rev-parse --git-dir`);
        $git_dir or die "GIT_DIR= must be specified\n";
        my $git = PublicInbox::Git-&gt;new($git_dir);</code></pre><h2>DESCRIPTION</h2>
<p>Unstable API outside of the &quot;new&quot; method. It requires <b><a href="/docs/linux/man/1-git/">git</a></b>(1) to be installed.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $git = PublicInbox::Git-&gt;new($git_dir);
</pre>
<p>Initialize a new PublicInbox::Git object for use with PublicInbox::Import This is the only public API method we support. Everything else in this module is subject to change.</p> <h2>SEE ALSO</h2>
<p>Git, PublicInbox::Import</p> <h2>CONTACT</h2>
<p>All feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p>
