---
title: "App::PRT(3)"
name: "app-prt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prt/"
description: "App::PRT – Command line Perl Refactoring Tool"
---

<p>App::PRT – Command line Perl Refactoring Tool</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::PRT::CLI;
    my $cli = App::PRT::CLI-&gt;new;
    $cli-&gt;parse(@ARGV);
    $cli-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>App::PRT is command line tools for Refactoring Perl.</p> <h2>CONTRIBUTING</h2>
<p>App::PRT uses Minilla for development. The tests assume &quot;.&quot; is in the Perl library path. On Perl 5.26+, before running &quot;minil test&quot;, add &quot;.&quot; to the path. For example, in &quot;bash&quot;:</p>

<pre>    export PERL5LIB=&quot;$PERL5LIB&quot;:.
</pre>
<p>Each command in the prt tool is implemented by a corresponding class under &quot;App::PRT::Command&quot;. For example, &quot;rename_class&quot; is implemented by App::PRT::Command::RenameClass.</p> <h2>SEE ALSO</h2>
<p>prt for command-line usage.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2014-2019 hitode909 and contributors.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>hitode909 &lt;hitode909@gmail.com&gt;</p>
