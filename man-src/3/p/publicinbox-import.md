---
title: "PublicInbox::Import(3)"
name: "publicinbox-import"
section: "3"
letter: "p"
url: "/docs/linux/man/3-publicinbox-import/"
description: "PublicInbox::Import – message importer for public-inbox v1 inboxes"
---

<p>PublicInbox::Import – message importer for public-inbox v1 inboxes</p> <h2>VERSION</h2>
<p>version 1.0</p> <h2>SYNOPSIS</h2>
<pre><code>        use PublicInbox::Eml;
        # PublicInbox::Eml exists as of public-inbox 1.5.0,
        # Email::MIME was used in older versions
        use PublicInbox::Git;
        use PublicInbox::Import;
        chomp(my $git_dir = `git rev-parse --git-dir`);
        $git_dir or die "GIT_DIR= must be specified\n";
        my $git = PublicInbox::Git-&gt;new($git_dir);
        my @committer = ('inbox', 'inbox@example.org');
        my $im = PublicInbox::Import-&gt;new($git, @committer);
        # to add a message:
        my $message = "From: &lt;u\@example.org&gt;\n".
                "Subject: test message \n" .
                "Date: Thu, 01 Jan 1970 00:00:00 +0000\n" .
                "Message-ID: &lt;m\@example.org&gt;\n".
                "\ntest message";
        my $parsed = PublicInbox::Eml-&gt;new($message);
        my $ret = $im-&gt;add($parsed);
        if (!defined $ret) {
                warn "duplicate: ", $parsed-&gt;header_raw('Message-ID'), "\n";
        } else {
                print "imported at mark $ret\n";
        }
        $im-&gt;done;
        # to remove a message
        my $junk = PublicInbox::Eml-&gt;new($message);
        my ($mark, $orig) = $im-&gt;remove($junk);
        if ($mark eq 'MISSING') {
                print "not found\n";
        } elsif ($mark eq 'MISMATCH') {
                print "Message exists but does not match\n\n",
                        $orig-&gt;as_string, "\n",;
        } else {
                print "removed at mark $mark\n\n",
                        $orig-&gt;as_string, "\n";
        }
        $im-&gt;done;</code></pre><h2>DESCRIPTION</h2>
<p>An importer and remover for public-inboxes which takes &quot;PublicInbox::Eml&quot; or Email::MIME messages as input and stores them in a git repository as documented in &lt;https://public-inbox.org/public-inbox-v1-format.txt&gt;, except it does not allow duplicate Message-IDs.</p>
<p>It requires <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-git-fast-import/">git-fast-import</a></b>(1) to be installed.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $im = PublicInbox::Import-&gt;new($git, @committer);
</pre>
<p>Initialize a new PublicInbox::Import object.</p> <h3>add</h3>
<pre>        my $parsed = PublicInbox::Eml-&gt;new($message);
        $im-&gt;add($parsed);
</pre>
<p>Adds a message to to the git repository. This will acquire &quot;$GIT_DIR/ssoma.lock&quot; and start <b><a href="/docs/linux/man/1-git-fast-import/">git-fast-import</a></b>(1) if necessary.</p>
<p>Messages added will not be visible to other processes until &quot;done&quot; is called, but &quot;remove&quot; may be called on them.</p> <h3>remove</h3>
<pre>        my $junk = PublicInbox::Eml-&gt;new($message);
        my ($code, $orig) = $im-&gt;remove($junk);
</pre>
<p>Removes a message from the repository. On success, it returns a ':'-prefixed numeric code representing the git-fast-import mark and the original messages as a PublicInbox::Eml (or Email::MIME) object. If the message could not be found, the code is &quot;MISSING&quot; and the original message is undef. If there is a mismatch where the &quot;Message-ID&quot; is matched but the subject and body do not match, the returned code is &quot;MISMATCH&quot; and the conflicting message is returned as orig.</p> <h3>done</h3>
<p>Finalizes the <b><a href="/docs/linux/man/1-git-fast-import/">git-fast-import</a></b>(1) and unlocks the repository. Calling this is required to finalize changes to a repository.</p> <h2>SEE ALSO</h2>
<p>Email::MIME</p> <h2>CONTACT</h2>
<p>All feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2020 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p>
