---
title: "Test::YAML::Valid(3)"
name: "test-yaml-valid"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-yaml-valid/"
description: "Test::YAML::Valid – Test for valid YAML"
---

<p>Test::YAML::Valid – Test for valid YAML</p> <h2>VERSION</h2>
<p>Version 0.04</p> <h2>SYNOPSIS</h2>
<p>This module lets you easily test the validity of YAML:</p><pre><code>    use Test::More tests =&gt; 3;
    use Test::YAML::Valid;
    yaml_string_ok(YAML::Dump({foo =&gt; 'bar'}), 'YAML generates good YAML?');
    yaml_string_ok('this is not YAML, is it?', 'This one will fail');
    yaml_file_ok('/path/to/some/YAML', '/path/to/some/YAML is YAML');
    yaml_files_ok('/path/to/YAML/files/*', 'all YAML files are valid');</code></pre><p>You can also test with YAML::Syck instead of YAML by passing "-Syck" in the import list:</p><pre><code>    use Test::YAML::Valid qw(-Syck);
    yaml_string_ok(...); # uses YAML::Syck::Load instead of YAML::Load</code></pre><p>It's up to you to make sure you have YAML::Syck if you specify the "-Syck" option, since it's an optional prerequisite to this module. If it's requested but not found, a warning will be issued and YAML will be used instead.</p><p>As of version 0.04, you can use any module you want in the same way; "-Tiny" for YAML::Tiny and "-XS" for YAML::XS.</p><h2>EXPORT</h2>
<ul> <li>yaml_string_ok</li> <li>yaml_file_ok</li> <li>yaml_files_ok</li>
</ul> <h2>FUNCTIONS</h2> <h3>yaml_string_ok($yaml, [$message])</h3>
<p>Test will pass if $yaml contains valid YAML (according to YAML.pm) and fail otherwise. Returns the result of loading the YAML.</p> <h3>yaml_file_ok($filename, [$message])</h3>
<p>Test will pass if $filename is a valid YAML file (according to YAML.pm) and fail otherwise. Returns the result of loading the YAML.</p> <h3>yaml_files_ok($file_glob_string, [$message])</h3>
<p>Test will pass if all files matching the glob $file_glob_string contain valid YAML. If a file is not valid, the test will fail and no further files will be examined.</p>
<p>Returns a list of all loaded YAML;</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway, &quot;&lt;jrockway at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-yaml-valid at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Test-YAML-Valid&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::YAML::Valid
</pre>
<p>You can also look for information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Test-YAML-Valid&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Test-YAML-Valid&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Test-YAML-Valid&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Test-YAML-Valid&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Stevan Little &quot;&lt;stevan.little@iinteractive.com&gt;&quot; contributed &quot;yaml_files_ok&quot; and some more tests.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007 Jonathan Rockway, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
