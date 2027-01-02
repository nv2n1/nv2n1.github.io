---
title: "Test::Folder(3)"
name: "test-folder"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-folder/"
description: "Test::Folder – test folder attributes"
---

<p>Test::Folder – test folder attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More ...;
  use Test::Folder;</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a collection of test utilities for folder attributes. Use it in combination with Test::More in your test programs.</p> <h2>FUNCTIONS</h2> <h3>folder_exists_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder exists, and not ok otherwise.</p> <h3>folder_not_exists_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder does not exist, and not ok otherwise.</p> <h3>folder_empty_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is empty (contains no files or subfolders), and not ok otherwise.</p> <h3>folder_not_empty_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is not empty (contains any files or subfolders), and not ok otherwise.</p> <h3>folder_readable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is readable, and not ok otherwise.</p> <h3>folder_not_readable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is not readable, and not ok otherwise.</p> <h3>folder_writable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is writable, and not ok otherwise.</p> <h3>folder_not_writable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is not writable, and not ok otherwise.</p> <h3>folder_executable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is executable, and not ok otherwise.</p> <h3>folder_not_executable_ok(FOLDERNAME [, TESTNAME] )</h3>
<p>Ok if the folder is not executable, and not ok otherwise.</p> <h2>TO DO</h2>
<p>There are probably some more folder attributes that can be tested. If you need them, please ask (or better yet, contribute code!).</p> <h2>AUTHOR</h2>
<p>Martin 'Kingpin' Thurn, &quot;mthurn at cpan.org&quot;, &lt;http://tinyurl.com/nn67z&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-dir at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-Dir&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Test::Folder
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-Dir&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-Dir&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-Dir&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-Dir&gt;</p> </li>
</ul>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2007-2008 Martin 'Kingpin' Thurn</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
