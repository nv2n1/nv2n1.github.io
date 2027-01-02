---
title: "Software::Release(3)"
name: "software-release"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-release/"
description: "Software::Release – Object representing a release of software."
---

<p>Software::Release – Object representing a release of software.</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime;
    use Software::Release;
    use Software::Release::Change;
    my $change = Software::Release::Change-&gt;new(
        author =&gt; 'gphat',
        change_id =&gt; 'abc1234',
        date =&gt; DateTime-&gt;now,
        description =&gt; 'Frozzled the wozjob'
    );
    my $rel = Software::Release-&gt;new(
        version =&gt; '0.1',
        name =&gt; 'Angry Anteater',
        date =&gt; DateTime-&gt;now,
    );
    $rel-&gt;add_to_changes($change);</code></pre><h2>DESCRIPTION</h2>
<p>Software::Release is a purely informational collection of objects that you can use to represent a release of software. Its original use-case was to provide a contract between a git log parser and a formatter class that outputs a changelog, but it may be useful to others to create bug trackers, dashboards or whathaveyou.</p> <h2>ATTRIBUTES</h2> <h3>changes</h3>
<p>A list of Software::Release::Change objects for this release.</p> <h3>date</h3>
<p>The date this software was released.</p> <h3>name</h3>
<p>The name of this release.</p> <h3>version</h3>
<p>The version of the release, as a string.</p> <h2>METHODS</h2> <h3>add_to_changes ($change)</h3>
<p>Add a change to this release's list of changes.</p> <h3>has_no_changes</h3>
<p>Returns true if this release's list of changes is empty.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
