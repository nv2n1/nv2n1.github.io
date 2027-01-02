---
title: "Test::DZil(3)"
name: "test-dzil"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-dzil/"
description: "Test::DZil – tools for testing Dist::Zilla plugins"
---

<p>Test::DZil – tools for testing Dist::Zilla plugins</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Test::DZil provides routines for writing tests for Dist::Zilla plugins.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>Builder</h3> <h3>Minter</h3>
<pre>  my $tzil = Builder-&gt;from_config(...);
</pre>
<p>These return class names that subclass Dist::Zilla::Dist::Builder or Dist::Zilla::Dist::Minter, respectively, with the Dist::Zilla::Tester behavior added.</p> <h3>is_filelist</h3>
<pre>  is_filelist( \@files_we_have, \@files_we_want, $desc );
</pre>
<p>This test assertion compares two arrayrefs of filenames, taking care of slash normalization and sorting. @files_we_have may also contain objects that do Dist::Zilla::Role::File.</p> <h3>is_yaml</h3>
<pre>  is_yaml( $yaml_string, $want_struct, $comment );
</pre>
<p>This test assertion deserializes the given YAML string and does a &quot;cmp_deeply&quot;.</p> <h3>is_json</h3>
<pre>  is_json( $json_string, $want_struct, $comment );
</pre>
<p>This test assertion deserializes the given JSON string and does a &quot;cmp_deeply&quot;.</p> <h3>dist_ini</h3>
<pre>  my $ini_text = dist_ini(\%root_config, @plugins);
</pre>
<p>This routine returns a string that could be used to populate a simple <i>dist.ini</i> file. The %root_config gives data for the &quot;root&quot; section of the configuration. To provide a line multiple times, provide an arrayref. For example, the root section could read:</p>

<pre>  {
    name   =&gt; 'Dist-Sample',
    author =&gt; [
      'J. Smith &lt;jsmith@example.com&gt;',
      'Q. Smith &lt;qsmith@example.com&gt;',
    ],
  }
</pre>
<p>The root section is optional.</p>
<p>Plugins can be given in a few ways:</p>
<dl> 
<dt>&quot;PluginMoniker&quot;</dt> 
 
<dt>&quot;[ &quot;PluginMoniker&quot; ]&quot;</dt> 
<dd>These become &quot;[PluginMoniker]&quot;</dd> 
<dt>&quot;[ &quot;PluginMoniker&quot;, &quot;PluginName&quot; ]&quot;</dt> 
<dd>This becomes &quot;[PluginMoniker / PluginName]&quot;</dd> 
<dt>&quot;[ &quot;PluginMoniker&quot;, { ... } ]&quot;</dt> 
 
<dt>&quot;[ &quot;PluginMoniker&quot;, &quot;PluginName&quot;, { ... } ]&quot;</dt> 
<dd>These use the given hashref as the parameters inside the section, with the same semantics as the root section.</dd>
</dl> <h3>simple_ini</h3>
<p>This behaves exactly like &quot;dist_ini&quot;, but it merges any given root config into a starter config, which means that you can often skip any explicit root config. The starter config may change slightly over time, but is something like this:</p>

<pre>  {
    name     =&gt; 'DZT-Sample',
    abstract =&gt; 'Sample DZ Dist',
    version  =&gt; '0.001',
    author   =&gt; 'E. Xavier Ample &lt;example@example.org&gt;',
    license  =&gt; 'Perl_5',
    copyright_holder =&gt; 'E. Xavier Ample',
  }
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
