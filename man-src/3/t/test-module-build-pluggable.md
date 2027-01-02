---
title: "Test::Module::Build::Pluggable(3)"
name: "test-module-build-pluggable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-module-build-pluggable/"
description: "Test::Module::Build::Pluggable – Test your plugin"
---

<p>Test::Module::Build::Pluggable – Test your plugin</p> <h2>SYNOPSIS</h2>
<pre><code>    my $test = Test::Module::Build::Pluggable-&gt;new();
    $test-&gt;write_file('Build.PL', &lt;&lt;'...');
    ...
    $test-&gt;run_build_pl();
    $test-&gt;run_build_script();
    # test...</code></pre><h2>METHODS</h2>
<dl> 
<dt>&quot;my $test = Test::Module::Build::Pluggable-&gt;new()&quot;</dt> 
 
<dt>&quot;$test-&gt;write_file($filename, $src);&quot;</dt> 
 
<dt>&quot;$test-&gt;write_plugin($package, $src);&quot;</dt> 
 
<dt>&quot;$test-&gt;write_manifest();&quot;</dt> 
<dd>Write manifest from file list. The file list means list of file name added by &quot;$test-&gt;write_file&quot; and &quot;$test-&gt;write_plugin&quot;</dd> 
<dt>&quot;$test-&gt;run_build_pl();&quot;</dt> 
 
<dt>&quot;$test-&gt;run_build_script();&quot;</dt> 

</dl>
