---
title: "Module::Faker::Dist(3)"
name: "module-faker-dist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-faker-dist/"
description: "Module::Faker::Dist – a fake CPAN distribution"
---

<p>Module::Faker::Dist – a fake CPAN distribution</p> <h2>VERSION</h2>
<p>version 0.027</p> <h2>SYNOPSIS</h2>
<p>Building one dist at a time makes plenty of sense, so Module::Faker::Dist makes it easy. Building dists from definitions in files is also useful for doing things in bulk (see CPAN::Faker), so there are a bunch of ways to build dists from a definition in a file.</p><pre><code>    # Build from a META.yml or META.json file, or the delightful
    # AUTHOR_Foo-Bar-1.234.tar.gz.dist file, which can be zero bytes and gets
    # all the relevant data from the filename.
    my $dist = Module::Faker::Dist-&gt;from_file($filename);</code></pre><p>META files can contain a key called X_Module_Faker that contains attributes to use in constructing the dist. "dist" files can contain anything you want, but the contents won't do a thing.</p><p>You can use the "new" method on Module::Faker::Dist, of course, but it's a bit of a pain. You might, instead, want to use "from_struct", which is very close to "new", but with more sugar.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>This is the name of the dist. It will usually look like &quot;Foo-Bar&quot;.</p> <h3>version</h3>
<p>This is the version of the dist, usually some kind of versiony string like 1.234 or maybe 1.2.3.</p> <h3>abstract</h3>
<p>The abstract! This is a short, pithy description of the distribution, usually less than a sentence.</p> <h3>release_status</h3>
<p>This is the dist's release status. (See CPAN::Meta::Spec.) It defaults to &quot;stable&quot; but &quot;unstable&quot; and &quot;testing&quot; are valid values.</p> <h3>cpan_author</h3>
<p>This is the PAUSE id of the author, like &quot;RJBS&quot;.</p> <h3>archive_ext</h3>
<p>This is the extension of the archive to build, when you build an archive. This defaults to &quot;tar.gz&quot;. &quot;zip&quot; works. Other things might. Try it and find out.</p> <h3>append</h3>
<p>This is an arrayref of hashrefs, each of which looks like:</p>

<pre>  { file =&gt; $filename, content =&gt; $character_string }
</pre>
<p>The content will be UTF-8 encoded and put into a file with the given name.</p>
<p>This feature is a bit weird. Maybe it will go away eventually.</p> <h3>mtime</h3>
<p>If given, this is the epoch seconds to which to set the mtime of the generated file. This is useful in rare occasions.</p> <h3>x_authority</h3>
<p>This is the &quot;X_Authority&quot; header that gets put into the META files.</p> <h3>license</h3>
<p>This is the meta spec license string for the distribution. It defaults to &quot;perl_5&quot;.</p> <h3>authors</h3>
<p>This is an array of strings who are used as the authors in the dist metadata. The default is:</p>

<pre>  [ &quot;AUTHOR &lt;AUTHOR@cpan.local&gt;&quot; ]
</pre>
<p>...where &quot;AUTHOR&quot; is the &quot;cpan_author&quot; of the dist.</p> <h3>include_provides_in_meta</h3>
<p>This is a bool. If true, the produced META files will include a &quot;provides&quot; key based on the packages in the dist. It defaults to false, to match the most common behavior of dists in the wild.</p> <h3>provides</h3>
<p>This is a hashref that gets used as the &quot;provides&quot; in the metadata.</p>
<p>If not provided, it is built from the &quot;packages&quot; provided in construction.</p>
<p>If no packages were provided, for a dist named Foo-Bar, it defaults to:</p>

<pre>  { 'Foo::Bar' =&gt; { version =&gt; $DIST_VERSION, file =&gt; &quot;lib/Foo/Bar.pm&quot; } }
</pre> <h3>archive_basename</h3>
<p>If written to disk, the archive will be written to...</p>

<pre>  $dist-&gt;archive_basename . '.' . $dist-&gt;archive_ext
</pre>
<p>The default is:</p>

<pre>  $dist-&gt;name . '.' . ($dist-&gt;version // 'undef')
</pre> <h3>omitted_files</h3>
<p>If given, this is an arrayref of filenames that shouldn't be automatically generated and included.</p> <h3>packages</h3>
<p>This is an array of Module::Faker::Package objects. It's built by &quot;provides&quot; if needed, but you might want to look at using the &quot;from_struct&quot; method to set it up.</p> <h3>more_metadata</h3>
<p>This can be given as a hashref of data to merge into the CPAN::Meta files.</p> <h3>meta_munger</h3>
<p>If given, this is a coderef that's called just before the CPAN::Meta data for the dist is written to disk, an can be used to change things, especially into invalid data. It is expected to return the new content to serialize.</p>
<p>It's called like this:</p>

<pre>  $coderef-&gt;($struct, { format =&gt; $format, version =&gt; $version });
</pre>
<p>...where $struct is the result of &quot;$cpan_meta-&gt;as_struct&quot;. $version is the version number of the target metafile. Normally, both version 1.4 and 2 are requested. $format is either &quot;yaml&quot; or &quot;json&quot;.</p>
<p>If the munger returns a string instead of a structure, it will be used as the content of the file being written. This lets you put all kinds of nonsense in those meta files. Have fun, go nuts!</p> <h2>METHODS</h2> <h3>modules</h3>
<p>This produces and returns a list of Module::Faker::Module objects, representing modules. Modules, if you're not as steeped in CPAN toolchain nonsense, are the &quot;.pm&quot; files in which packages are defined.</p>
<p>These are produced by combining the packages from &quot;packages&quot; into files based on their &quot;in_file&quot; attributes.</p> <h3>&quot;make_dist_dir&quot;</h3>
<pre>  my $directory_name = $dist-&gt;make_dist_dir(\%arg);
</pre>
<p>This returns the name of a directory into which the dist's contents have been written. If a &quot;dir&quot; argument is provided, the dist will be written to a directory beneath that dir. Otherwise, it will be written below a temporary directory.</p> <h3>make_archive</h3>
<pre>  my $archive_filename = $dist-&gt;make_archive(\%arg);
</pre>
<p>This writes the dist archive file, like a tarball or zip file. If a &quot;dir&quot; argument is given, it will be written in that directory. Otherwise, it will be written to a temporary directory. If the &quot;author_prefix&quot; argument is given and true, it will be written under a hashed author dir, like:</p>

<pre>  U/US/USERID/Foo-Bar-1.23.tar.gz
</pre> <h3>from_file</h3>
<pre>  my $dist = Module::Faker::Dist-&gt;from_file($filename);
</pre>
<p>Given a filename with dist configuration, this builds the dist described by the file.</p>
<p>Given a file ending in &quot;yaml&quot; or &quot;yml&quot; or &quot;json&quot;, it's treated as a CPAN::Meta file and interpreted as such. The key &quot;X_Module_Faker&quot; can be present to provide attributes that don't match data found in a meta file.</p>
<p>Given a file ending in &quot;dist&quot;, all the configuration comes from the filename, which should look like this:</p>

<pre>  AUTHOR_Dist-Name-1.234.tar.gz.dist
</pre> <h3>from_struct</h3>
<pre>  my $dist = Module::Faker::Dist-&gt;from_struct(\%arg);
</pre>
<p>This is sugar over &quot;new&quot;, working like this:</p>
<ul> <li>packages version defaults to the dist version unless specified</li> <li>packages for dist Foo-Bar defaults to Foo::Bar unless specified</li> <li>if specified, packages is an optlist</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
