---
title: "CPAN::Changes::Group(3)"
name: "cpan-changes-group"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-changes-group/"
description: "CPAN::Changes::Group – An entry group in a CPAN Changes file"
---

<p>CPAN::Changes::Group – An entry group in a CPAN Changes file</p> <h2>SYNOPSIS</h2>
<pre><code>  my $group = CPAN::Changes::Group-&gt;new(
    name    =&gt; 'A change group',
    changes =&gt; [
      'A change entry',
      'Another change entry',
    ],
  );</code></pre><h2>DESCRIPTION</h2>
<p>Represents a group of change entries on a changelog release. This is a legacy interface for the and its use is discouraged.</p>
<p>Behind the scenes, this works as a proxy for the real CPAN::Changes::Entry objects.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name of the change group.</p> <h2>METHODS</h2> <h3>is_empty</h3> <h3>add_changes</h3> <h3>changes</h3> <h3>set_changes</h3> <h3>clear_changes</h3> <h3>serialize</h3> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>CPAN::Changes</dd>
</dl> <h2>AUTHORS</h2>
<p>See CPAN::Changes for authors.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See CPAN::Changes for the copyright and license.</p>
