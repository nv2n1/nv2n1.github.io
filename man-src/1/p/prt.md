---
title: "prt(1)"
name: "prt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prt/"
description: "prt – Command line frontend of App::PRT"
---

<p>prt – Command line frontend of App::PRT</p> <h2>SYNOPSIS</h2>
<pre><code>    $ prt &lt;command&gt; &lt;args&gt;
    $ prt &lt;command&gt; &lt;args&gt; &lt;files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>prt is the command line frontend of App::PRT.</p> <h2>SUBCOMMANDS</h2>
<ul> <li>replace_token <p>Replace &quot;foo&quot; token with &quot;bar&quot;.</p>  <pre>    prt replace_token foo bar
    </pre> <p>Replace &quot;foo&quot; token with &quot;bar&quot; but target statements must have &quot;bazz&quot; token.</p>  <pre>    prt replace_token foo bar --in-statement bazz
    </pre> </li> <li>rename_class <p>Rename &quot;Foo&quot; class to &quot;Bar&quot; class.</p>  <pre>    prt rename_class Foo Bar
    </pre> </li> <li>rename_namespace <p>Rename &quot;Foo&quot; and &quot;Foo::*&quot; classes to &quot;Bar&quot; and &quot;Bar::*&quot; classes.</p>  <pre>    prt rename_namespace Foo Bar
    </pre> </li> <li>delete_method <p>Delete &quot;eat&quot; method from &quot;Food&quot; class.</p>  <pre>    prt delete_method Food eat
    </pre> </li> <li>move_class_method <p>Move &quot;method&quot; method in &quot;Class&quot; class to &quot;another_method&quot; method in &quot;AnotherClass&quot;. &quot;Class&quot;'s including packages are copied to &quot;AnotherClass&quot;.</p>  <pre>    prt move_class_method 'Class#method' 'AnotherClass#another_method'
    </pre> </li> <li>introduce_variables <p>Print the variables in the source code. This command accepts input from &quot;STDIN&quot;.</p>  <pre>    prt introduce_variables a.pl
    cat a.pl | prt introduce_variables
    pbpaste | prt introduce_variables
    </pre> </li> <li>list_files <p>List the files that &quot;App::PRT&quot; would process. This can be used, for example, to search the contents of the Perl sources in a project:</p>  <pre>    grep &quot;some_regex&quot; `prt list_files`
    </pre> <p>The -0 argument causes outputs to be separated by &quot;\0&quot; instead of the default &quot;\n&quot;. For example:</p>  <pre>    prt list_files -0 | xargs -0 grep &quot;some_regex&quot;
    </pre> </li>
</ul> <h2>TARGET FILES</h2>
<p>You can specify the target files to refactor. For example:</p>

<pre>    prt replace_token foo bar lib/**/*.pm t/*.t # Refactor Perl modules in lib/ and test files in t/
</pre>
<p>NOTE: &quot;App::PRT&quot; does not glob (expand wildcards). In the above command, the shell must expand the &quot;**/*.pm&quot; and &quot;*.t&quot;.</p>
<p>Without target files, &quot;App::PRT&quot; detects source files in your project automatically. &quot;App::PRT&quot; looks for a &quot;cpanfile&quot; to detect the project's root directory. When executed in a git repository, all files in the repository are used.</p>

<pre>    prt replace_token foo bar   # Refactor the project in current working directory
</pre> <h2>LICENSE</h2>
<p>Copyright (C) 2014-2019 hitode909 and contributors.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>hitode909 &lt;hitode909@gmail.com&gt;</p>
