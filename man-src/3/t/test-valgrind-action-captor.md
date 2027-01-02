---
title: "Test::Valgrind::Action::Captor(3)"
name: "test-valgrind-action-captor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-valgrind-action-captor/"
description: "Test::Valgrind::Action::Captor – Mock Test::Valgrind::Action for capturing output."
---

<p>Test::Valgrind::Action::Captor – Mock Test::Valgrind::Action for capturing output.</p> <h2>VERSION</h2>
<p>Version 1.19</p> <h2>DESCRIPTION</h2>
<p>This class provides helpers for saving, redirecting and restoring filehandles.</p>
<p>It's not meant to be used directly as an action.</p> <h2>METHODS</h2> <h3>&quot;new&quot;</h3>
<p>Just a croaking stub to remind you not to use this class as a real action.</p> <h3>&quot;save_fh&quot;</h3>
<pre>    $tva-&gt;save_fh($from, $mode);
    $tva-&gt;save_fh($from, $mode, $to);
</pre>
<p>Save the original filehandle $from opened with mode $mode, and redirect it to $to if it's defined or to <i>/dev/null</i> otherwise.</p> <h3>&quot;restore_all_fh&quot;</h3>
<pre>    $tva-&gt;restore_all_fh;
</pre>
<p>Restore all the filehandles that were saved with &quot;save_fh&quot; to their original state.</p>
<p>The redirections aren't closed.</p> <h2>SEE ALSO</h2>
<p>Test::Valgrind, Test::Valgrind::Action.</p>
<p>Capture::Tiny.</p> <h2>AUTHOR</h2>
<p>Vincent Pit, &quot;&lt;perl at profvince.com&gt;&quot;, &lt;http://www.profvince.com&gt;.</p>
<p>You can contact me by mail or on &quot;irc.perl.org&quot; (vincent).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-valgrind at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Valgrind&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::Valgrind::Action::Captor
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009,2010,2011,2013,2015,2016 Vincent Pit, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
