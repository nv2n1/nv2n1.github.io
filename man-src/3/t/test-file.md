---
title: "Test::File(3)"
name: "test-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file/"
description: "Test::File – test file attributes"
---

<p>Test::File -- test file attributes</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::File;</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a collection of test utilities for file attributes.</p>
<p>Some file attributes depend on the owner of the process testing the file in the same way the file test operators do. For instance, root (or super-user or Administrator) may always be able to read files no matter the permissions.</p>
<p>Some attributes don't make sense outside of Unix, either, so some tests automatically skip if they think they won't work on the platform. If you have a way to make these functions work on Windows, for instance, please send me a patch. :) If you want to pretend to be Windows on a non-Windows machine (for instance, to test skip()), you can set the &quot;PRETEND_TO_BE_WINDOWS&quot; environment variable.</p>
<p>The optional NAME parameter for every function allows you to specify a name for the test. If not supplied, a reasonable default will be generated.</p> <h3>Functions</h3>
<dl> 
<dt>has_symlinks</dt> 
<dd>Returns true is this module thinks that the current system supports symlinks. <p>This is not a test function. It's something that tests can use to determine what it should expect or skip.</p> </dd> 
<dt>file_exists_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists, and not ok otherwise.</dd> 
<dt>file_not_exists_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file does not exist, and not okay if it does exist.</dd> 
<dt>file_empty_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and has empty size, not ok if the file does not exist or exists with non-zero size. <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_not_empty_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and has non-zero size, not ok if the file does not exist or exists with zero size. <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_size_ok( FILENAME, SIZE [, NAME ] )</dt> 
<dd>Ok if the file exists and has SIZE size in bytes (exactly), not ok if the file does not exist or exists with size other than SIZE. <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_max_size_ok( FILENAME, MAX [, NAME ] )</dt> 
<dd>Ok if the file exists and has size less than or equal to MAX bytes, not ok if the file does not exist or exists with size greater than MAX bytes. <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_min_size_ok( FILENAME, MIN [, NAME ] )</dt> 
<dd>Ok if the file exists and has size greater than or equal to MIN bytes, not ok if the file does not exist or exists with size less than MIN bytes. <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_line_count_is( FILENAME, COUNT [, NAME ] )</dt> 
<dd>Ok if the file exists and has COUNT lines (exactly), not ok if the file does not exist or exists with a line count other than COUNT. <p>This function uses the current value of $/ as the line ending and counts the lines by reading them and counting how many it read.</p> <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_line_count_isnt( FILENAME, COUNT [, NAME ] )</dt> 
<dd>Ok if the file exists and doesn't have exactly COUNT lines, not ok if the file does not exist or exists with a line count of COUNT. Read that carefully: the file must exist for this test to pass! <p>This function uses the current value of $/ as the line ending and counts the lines by reading them and counting how many it read.</p> <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_line_count_between( FILENAME, MIN, MAX, [, NAME ] )</dt> 
<dd>Ok if the file exists and has a line count between MIN and MAX, inclusively. <p>This function uses the current value of $/ as the line ending and counts the lines by reading them and counting how many it read.</p> <p>Previously this tried to test any sort of file. Sometime in the future this will fail if the argument is not a plain file or is a directory.</p> </dd> 
<dt>file_contains_like ( FILENAME, PATTERN [, NAME ] )</dt> 
<dd>Ok if the file exists and its contents (as one big string) match PATTERN, not ok if the file does not exist, is not readable, or exists but doesn't match PATTERN. <p>Since the file contents are read into memory, you should not use this for large files. Besides memory consumption, test diagnostics for failing tests might be difficult to decipher. However, for short files this works very well.</p> <p>Because the entire contents are treated as one large string, you can make a pattern that tests multiple lines. Don't forget that you may need to use the /s modifier for such patterns:</p>  <pre>        # make sure file has one or more paragraphs with CSS class X
        file_contains_like($html_file, qr{&lt;p class=&quot;X&quot;&gt;.*?&lt;/p&gt;}s);
    </pre> <p>Contrariwise, if you need to match at the beginning or end of a line inside the file, use the /m modifier:</p>  <pre>        # make sure file has a setting for foo
        file_contains_like($config_file, qr/^ foo \s* = \s* \w+ $/mx);
    </pre> <p>If you want to test your file contents against multiple patterns, but don't want to have the file read in repeatedly, you can pass an arrayref of patterns instead of a single pattern, like so:</p>  <pre>        # make sure our template has rendered correctly
        file_contains_like($template_out,
                [
                qr/^ $title_line $/mx,
                map { qr/^ $_ $/mx } @chapter_headings,
                qr/^ $footer_line $/mx,
                ]);
    </pre> <p>Please note that if you do this, and your file does not exist or is not readable, you'll only get one test failure instead of a failure for each pattern. This could cause your test plan to be off, although you may not care at that point because your test failed anyway. If you do care, either skip the test plan altogether by employing Test::More's done_testing() function, or use &quot;file_readable_ok&quot; in conjunction with a &quot;SKIP&quot; block.</p> <p>Contributed by Buddy Burden &quot;&lt;barefoot@cpan.org&gt;&quot;.</p> </dd> 
<dt>file_contains_unlike ( FILENAME, PATTERN [, NAME ] )</dt> 
<dd>Ok if the file exists and its contents (as one big string) do <b>not</b> match PATTERN, not ok if the file does not exist, is not readable, or exists but matches PATTERN. <p>All notes and caveats for &quot;file_contains_like&quot; apply to this function as well.</p> <p>Contributed by Buddy Burden &quot;&lt;barefoot@cpan.org&gt;&quot;.</p> </dd> 
<dt>file_contains_utf8_like ( FILENAME, PATTERN [, NAME ] )</dt> 
<dd>The same as &quot;file_contains_like&quot;, except the file is opened as UTF-8.</dd> 
<dt>file_contains_utf8_unlike ( FILENAME, PATTERN [, NAME ] )</dt> 
<dd>The same as &quot;file_contains_unlike&quot;, except the file is opened as UTF-8.</dd> 
<dt>file_contains_encoded_like ( FILENAME, ENCODING, PATTERN [, NAME ] )</dt> 
<dd>The same as &quot;file_contains_like&quot;, except the file is opened with ENCODING</dd> 
<dt>file_contains_encoded_unlike ( FILENAME, ENCODING, PATTERN [, NAME ] )</dt> 
<dd>The same as &quot;file_contains_unlike&quot;, except the file is opened with ENCODING.</dd> 
<dt>file_readable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is readable, not ok if the file does not exist or is not readable.</dd> 
<dt>file_not_readable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is not readable, not ok if the file does not exist or is readable.</dd> 
<dt>file_writable_ok( FILENAME [, NAME ] )</dt> 
 
<dt>file_writeable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is writable, not ok if the file does not exist or is not writable. <p>The original name is &quot;file_writeable_ok&quot; with that extra <i>e</i>. That still works but there's a function with the correct spelling too.</p> </dd> 
<dt>file_not_writeable_ok( FILENAME [, NAME ] )</dt> 
 
<dt>file_not_writable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is not writable, not ok if the file does not exist or is writable. <p>The original name is &quot;file_not_writeable_ok&quot; with that extra <i>e</i>. That still works but there's a function with the correct spelling too.</p> </dd> 
<dt>file_executable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is executable, not ok if the file does not exist or is not executable. <p>This test automatically skips if it thinks it is on a Windows platform.</p> </dd> 
<dt>file_not_executable_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is not executable, not ok if the file does not exist or is executable. <p>This test automatically skips if it thinks it is on a Windows platform.</p> </dd> 
<dt>file_mode_is( FILENAME, MODE [, NAME ] )</dt> 
<dd>Ok if the file exists and the mode matches, not ok if the file does not exist or the mode does not match. <p>This test automatically skips if it thinks it is on a Windows platform.</p> <p>Contributed by Shawn Sorichetti &quot;&lt;ssoriche@coloredblocks.net&gt;&quot;</p> </dd> 
<dt>file_mode_isnt( FILENAME, MODE [, NAME ] )</dt> 
<dd>Ok if the file exists and mode does not match, not ok if the file does not exist or mode does match. <p>This test automatically skips if it thinks it is on a Windows platform.</p> <p>Contributed by Shawn Sorichetti &quot;&lt;ssoriche@coloredblocks.net&gt;&quot;</p> </dd> 
<dt>file_mode_has( FILENAME, MODE [, NAME ] )</dt> 
<dd>Ok if the file exists and has all the bits in mode turned on, not ok if the file does not exist or the mode does not match. That is, &quot;FILEMODE &amp; MODE == MODE&quot; must be true. <p>This test automatically skips if it thinks it is on a Windows platform.</p> <p>Contributed by Ricardo Signes &quot;&lt;rjbs@cpan.org&gt;&quot;</p> </dd> 
<dt>file_mode_hasnt( FILENAME, MODE [, NAME ] )</dt> 
<dd>Ok if the file exists and has all the bits in mode turned off, not ok if the file does not exist or the mode does not match. That is, &quot;FILEMODE &amp; MODE == 0&quot; must be true. <p>This test automatically skips if it thinks it is on a Windows platform.</p> <p>Contributed by Ricardo Signes &quot;&lt;rjbs@cpan.org&gt;&quot;</p> </dd> 
<dt>file_is_symlink_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if FILENAME is a symlink, even if it points to a non-existent file. This test automatically skips if the operating system does not support symlinks.</dd> 
<dt>file_is_not_symlink_ok( FILENAME [, NAME ] )</dt> 
<dd>Ok if FILENAME is a not symlink. This test automatically skips if the operating system does not support symlinks. If the file does not exist, the test fails.</dd> 
<dt>symlink_target_exists_ok( SYMLINK [, TARGET] [, NAME ] )</dt> 
<dd>Ok if FILENAME is a symlink and it points to a existing file. With the optional TARGET argument, the test fails if SYMLINK's target is not TARGET. This test automatically skips if the operating system does not support symlinks. If the file does not exist, the test fails.</dd> 
<dt>symlink_target_dangles_ok( SYMLINK [, NAME ] )</dt> 
<dd>Ok if FILENAME is a symlink and if it doesn't point to a existing file. This test automatically skips if the operating system does not support symlinks. If the file does not exist, the test fails.</dd> 
<dt>symlink_target_is( SYMLINK, TARGET [, NAME ] )</dt> 
<dd>Ok if FILENAME is a symlink and if points to TARGET. This test automatically skips if the operating system does not support symlinks. If the file does not exist, the test fails.</dd> 
<dt>symlink_target_is_absolute_ok( SYMLINK [, NAME ] )</dt> 
<dd>Ok if FILENAME is a symlink and if its target is an absolute path. This test automatically skips if the operating system does not support symlinks. If the file does not exist, the test fails.</dd> 
<dt>dir_exists_ok( DIRECTORYNAME [, NAME ] )</dt> 
<dd>Ok if the file exists and is a directory, not ok if the file doesn't exist, or exists but isn't a directory. <p>Contributed by Buddy Burden &quot;&lt;barefoot@cpan.org&gt;&quot;.</p> </dd> 
<dt>dir_contains_ok( DIRECTORYNAME, FILENAME [, NAME ] )</dt> 
<dd>Ok if the directory exists and contains the file, not ok if the directory doesn't exist, or exists but doesn't contain the file. <p>Contributed by Buddy Burden &quot;&lt;barefoot@cpan.org&gt;&quot;.</p> </dd> 
<dt>link_count_is_ok( FILE, LINK_COUNT [, NAME ] )</dt> 
<dd>Ok if the link count to FILE is LINK_COUNT. LINK_COUNT is interpreted as an integer. A LINK_COUNT that evaluates to 0 returns Ok if the file does not exist.</dd> 
<dt>link_count_gt_ok( FILE, LINK_COUNT [, NAME ] )</dt> 
<dd>Ok if the link count to FILE is greater than LINK_COUNT. LINK_COUNT is interpreted as an integer. A LINK_COUNT that evaluates to 0 returns Ok if the file has at least one link.</dd> 
<dt>link_count_lt_ok( FILE, LINK_COUNT [, NAME ] )</dt> 
<dd>Ok if the link count to FILE is less than LINK_COUNT. LINK_COUNT is interpreted as an integer. A LINK_COUNT that evaluates to 0 returns Ok if the file has at least one link.</dd> 
<dt>owner_is( FILE , OWNER [, NAME ] )</dt> 
<dd>Ok if FILE's owner is the same as OWNER. OWNER may be a text user name or a numeric userid. Test skips on Dos, and Mac OS &lt;= 9. If the file does not exist, the test fails. <p>Contributed by Dylan Martin</p> </dd> 
<dt>owner_isnt( FILE, OWNER [, NAME ] )</dt> 
<dd>Ok if FILE's owner is not the same as OWNER. OWNER may be a text user name or a numeric userid. Test skips on Dos and Mac OS &lt;= 9. If the file does not exist, the test fails. <p>Contributed by Dylan Martin</p> </dd> 
<dt>group_is( FILE , GROUP [, NAME ] )</dt> 
<dd>Ok if FILE's group is the same as GROUP. GROUP may be a text group name or a numeric group id. Test skips on Dos, Mac OS &lt;= 9 and any other operating systems that do not support <b>getpwuid()</b> and friends. If the file does not exist, the test fails. <p>Contributed by Dylan Martin</p> </dd> 
<dt>group_isnt( FILE , GROUP [, NAME ] )</dt> 
<dd>Ok if FILE's group is not the same as GROUP. GROUP may be a text group name or a numeric group id. Test skips on Dos, Mac OS &lt;= 9 and any other operating systems that do not support <b>getpwuid()</b> and friends. If the file does not exist, the test fails. <p>Contributed by Dylan Martin</p> </dd> 
<dt>file_mtime_age_ok( FILE [, WITHIN_SECONDS ] [, NAME ] )</dt> 
<dd>Ok if FILE's modified time is WITHIN_SECONDS inclusive of the system's current time. This test uses <b>stat()</b> to obtain the mtime. If the file does not exist the test returns failure. If <b>stat()</b> fails, the test is skipped.</dd> 
<dt>file_mtime_gt_ok( FILE, UNIXTIME [, NAME ] )</dt> 
<dd>Ok if FILE's mtime is &gt; UNIXTIME. This test uses <b>stat()</b> to get the mtime. If <b>stat()</b> fails this test is skipped. If FILE does not exist, this test fails.</dd> 
<dt>file_mtime_lt_ok( FILE, UNIXTIME, [, NAME ] )</dt> 
<dd>Ok if FILE's modified time is &lt; UNIXTIME. This test uses <b>stat()</b> to get the mtime. If <b>stat()</b> fails this test is skipped. If FILE does not exist, this test fails.</dd>
</dl> <h2>TO DO</h2>
<p>* check properties for other users (readable_by_root, for instance)</p>
<p>* check times</p>
<p>* check number of links to file</p>
<p>* check path parts (directory, filename, extension)</p> <h2>SEE ALSO</h2>
<p>Test::Builder, Test::More</p>
<p>If you are using the new &quot;Test2&quot; stuff, see Test2::Tools::File (https://github.com/torbjorn/Test2-Tools-File).</p> <h2>SOURCE AVAILABILITY</h2>
<p>This module is in Github:</p>

<pre>        https://github.com/briandfoy/test-file
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>CREDITS</h2>
<p>Shawn Sorichetti &quot;&lt;ssoriche@coloredblocks.net&gt;&quot; provided some functions.</p>
<p>Tom Metro helped me figure out some Windows capabilities.</p>
<p>Dylan Martin added &quot;owner_is&quot; and &quot;owner_isnt&quot;.</p>
<p>David Wheeler added &quot;file_line_count_is&quot;.</p>
<p>Buddy Burden &quot;&lt;barefoot@cpan.org&gt;&quot; provided &quot;dir_exists_ok&quot;, &quot;dir_contains_ok&quot;, &quot;file_contains_like&quot;, and &quot;file_contains_unlike&quot;.</p>
<p>xmikew &quot;&lt;https://github.com/xmikew&gt;&quot; provided the &quot;mtime_age&quot; stuff.</p>
<p>Torbjørn Lindahl is working on Test2::Tools::File and we're working together to align our interfaces.</p>
<p>Jean-Damien Durand added bits to use Win32::IsSymlinkCreationAllowed, new since Win32 0.55.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0</p>
