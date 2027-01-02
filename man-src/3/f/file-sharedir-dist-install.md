---
title: "File::ShareDir::Dist::Install(3)"
name: "file-sharedir-dist-install"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-sharedir-dist-install/"
description: "File::ShareDir::Dist::Install – Install per-dist shared files"
---

<p>File::ShareDir::Dist::Install – Install per-dist shared files</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code> use File::ShareDir::Dist;
 install_config_set 'Foo-Bar-Baz' =&gt; {
   key1 =&gt; 'value1';
   key2 =&gt; 'value2';
 };</code></pre><h2>DESCRIPTION</h2>
<p>This is File::ShareDir::Dist's install-time companion. Unlike File::ShareDir::Install it does not integrate with EUMM out of the box, possibly a feature or a bug depending on your point of view. Provides a simple interface for getting and setting the dist configuration at install time. The dist config is just a &quot;config.pl&quot; in the share directory that contains a hash that can be read at runtime.</p> <h2>FUNCTIONS</h2> <h3>install_dir</h3>
<pre> my $dir = install_dir $dist_name;
</pre>
<p>Returns the directory for the share dir at install time. This will be of the form &quot;blib/lib/auto/share/dist/...&quot;.</p> <h3>install</h3>
<pre> install $source_dir, $dist_name;
 % perl -MFile::ShareDir::Dist= -e install $source_dir $dist_name
</pre>
<p>Install the given source directory to the dist share dir $dist_name. Can be called from Perl, or at the command-line as shown.</p> <h3>install_config_get</h3>
<pre> my $config = install_config_get $dist_name;
</pre>
<p>Get the config for the dist.</p> <h3>install_config_set</h3>
<pre> install_config_set $dist_name, $config;
 install_config_set $dist_name, $key =&gt; $value;
 % perl -MFile::ShareDir::Dist= -e install_config_set $dist_name $key $value
</pre>
<p>Set the config for the dist. Can be a hash, which REPLACES the existing config, a key/value pair which adds to the config. Can also be run at the command-line as shown.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Yanick Champoux (yanick)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017,2018 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
