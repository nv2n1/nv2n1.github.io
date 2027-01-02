---
title: "Test::Valgrind::Util(3)"
name: "test-valgrind-util"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-util/"
description: "Test::Valgrind::Util – Utility routines for Test::Valgrind."
---

<p>Test::Valgrind::Util – Utility routines for Test::Valgrind.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This module contains some helpers used by Test::Valgrind. It is not really designed to be used anywhere else.</p> <h2>FUNCTIONS</h2> <h3>&quot;validate_subclass&quot;</h3>
<pre>    my ($validated_type, $error_msg) = validate_subclass($type);
</pre>
<p>Try to interpret $type as a subclass of the caller package, and load it if its @ISA is empty. Returns the validated type, or &quot;undef&quot; and the relevant error message.</p> <h2>EXPORT</h2>
<p>This module does not export anything.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Component
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
