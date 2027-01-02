---
title: "Software::Release::Change(3)"
name: "software-release-change"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-release-change/"
description: "Software::Release::Change – A change made in a software release."
---

<p>Software::Release::Change – A change made in a software release.</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;
    use Software::Release::Change;
    my $change = Software::Release::Change-&gt;new(
        author_name =&gt; 'gphat',
        author_email =&gt; 'gphat@cpan.org',
        change_id =&gt; 'abc1234',
        date =&gt; DateTime-&gt;now,
        description =&gt; 'Frozzled the wozjob'
    );</code></pre><h2>DESCRIPTION</h2>
<p>Software::Release::Change represents a single change made in a software release.</p> <h2>ATTRIBUTES</h2> <h3>author_email</h3>
<p>The author's email address</p> <h3>author_name</h3>
<p>The author's name</p> <h3>change_id</h3>
<p>The id of the change.</p> <h3>committer_email</h3>
<p>The committer's email address</p> <h3>committer_name</h3>
<p>The committer's name</p> <h3>date</h3>
<p>The date</p> <h3>description</h3>
<p>The description of the change.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
