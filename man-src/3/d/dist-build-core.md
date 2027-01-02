---
title: "Dist::Build::Core(3)"
name: "dist-build-core"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-build-core/"
description: "Dist::Build::Core – core functions for Dist::Build"
---

<p>Dist::Build::Core – core functions for Dist::Build</p> <h2>VERSION</h2>
<p>version 0.028</p> <h2>DESCRIPTION</h2>
<p>This plugin contains many of the core actions of &quot;Dist::Build&quot;.</p> <h3>Delegates</h3>
<ul> <li>copy_file($source, $destination) <p>Copy the file $source to $destination.</p> </li> <li>copy_executable($source, $destination) <p>Copy the executable $source to $destination.</p> </li> <li>manify($source, $destination, $section) <p>Manify $source to $destination, as section $section.</p> </li> <li>mkdir($target, $dir, %options) <p>This ensures the given directory exist.</p> </li> <li>tap_harness(%options) <p>This runs tests for the dist.</p> </li>
</ul> <ul> <li>test_files <p>The list of files to run.</p> </li> <li>jobs <p>The number of concurrent test files to run.</p> </li> <li>color <p>This enables color in the harness.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>install(%options) <p>This installs the distribution</p> </dd>
</dl> <ul> <li>install_map <p>The map of intermediate paths to install locations, as produced by ExtUtils::InstallPaths.</p> </li> <li>verbose <p>This enables verbose mode.</p> </li> <li>uninst <p>This uninstalls files before installing the new ones.</p> </li>
</ul> 
<ul> <li>auto_PL($dir) <p>This will find any &quot;foo.PL&quot; file and run them to generate the matching &quot;foo&quot; file. It takes one optional argument: $dir, the directory that will be searched. It defaults to 'lib'.</p> </li> <li>dump_binary($filename, $content, %named_arguments) <p>Write $content to $filename as binary data.</p> </li> <li>dump_text($filename, $content, %named_arguments) <p>Write $content to $filename as text of the given encoding.</p> </li> <li>dump_json($filename, $content, %named_arguments) <p>Write $content to $filename as JSON.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
