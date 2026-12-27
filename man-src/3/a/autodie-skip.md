---
title: "autodie::skip(3)"
name: "autodie-skip"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autodie-skip/"
description: "autodie::skip – Skip a package when throwing autodie exceptions"
---

<p>autodie::skip – Skip a package when throwing autodie exceptions</p> <h2>SYNPOSIS</h2>
<pre>    use parent qw(autodie::skip);
</pre> <h2>DESCRIPTION</h2>
<p>This dummy class exists to signal that the class inheriting it should be skipped when reporting exceptions from autodie. This is useful for utility classes like Path::Tiny that wish to report the location of where they were called on failure.</p>
<p>If your class has a better way of doing roles, then you should not load this class and instead simply say that your class <i>DOES</i> &quot;autodie::skip&quot; instead.</p> <h2>AUTHOR</h2>
<p>Copyright 2013, Paul Fenwick &lt;pjf@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software. You may distribute it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>autodie, autodie::exception</p>
