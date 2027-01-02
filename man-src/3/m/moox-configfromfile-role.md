---
title: "MooX::ConfigFromFile::Role(3)"
name: "moox-configfromfile-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moox-configfromfile-role/"
description: "MooX::ConfigFromFile::Role – Moo eXtension for initializing objects from config file"
---

<p>MooX::ConfigFromFile::Role – Moo eXtension for initializing objects from config file</p> <h2>DESCRIPTION</h2>
<p>This role adds a initializing sub around BUILDARGS and puts all what could read from config files into the hash which will be used to construct the final object.</p>
<p>While it does that, it internally calls it's own _build_* methods (<i>_build_config_prefix</i>, <i>_build_config_files</i> and <i>_build_loaded_config</i>) unless the appropriate attributes are already in $params.</p> <h2>ATTRIBUTES</h2>
<p>This role uses following attributes which might be suitable customized by overloading the appropriate builder or pass defaults in construction arguments.</p>
<p>Be sure to read &quot;ATTRIBUTES&quot; in MooX::File::ConfigDir, especially &quot;config_identifier&quot; in MooX::File::ConfigDir to understand how the &quot;config_dirs&quot; are build.</p>
<p>When you miss a directory - see &quot;plug_dir_source&quot; in File::ConfigDir and File::ConfigDir::Plack.</p> <h3>config_prefix</h3>
<p>This attribute is a string and defaults to FindBin's $Script. It's interpreted as the basename of the config file name to use.</p> <h3>config_prefixes</h3>
<p>This attribute is an array of strings and defaults to &quot;&lt;[ config_prefix ]&quot;&gt;.</p> <h3>config_prefix_map_separator</h3>
<p>This attribute is a string and contains the character which is used building <i>config_prefix_map</i> from <i>config_prefixes</i>.</p> <h3>config_prefix_map</h3>
<p>This attribute is an array of strings containing all config-prefixes joint together &quot;($0, $0.$1, $0.$1.$2, ...)&quot; using <i>config_prefix_map_separator</i>.</p> <h3>config_files_pattern</h3>
<p>This attribute contains a cross-product of <i>config_prefix_map</i> and <i>config_extensions</i>. Both are concatenated using the shell wildcard '*'.</p> <h3>config_dirs</h3>
<p>This attribute is consumed from MooX::File::ConfigDir. It might not be smart to override - but possible. Use with caution.</p> <h3>config_extensions</h3>
<p>This attribute defaults to list of extensions from Config::Any.</p> <h3>config_files</h3>
<p>This attribute contains the list of existing files in <i>config_dirs</i> matching <i>config_prefix</i> . <i>config_extensions</i>. Search is operated by File::Find::Rule.</p> <h3>raw_loaded_config</h3>
<p>This attribute contains the config as loaded from file system in an array of &quot;filename =&gt; \%content&quot;.</p> <h3>sorted_loaded_config</h3>
<p>This attribute contains the loaded files from filesystem sorted by string in the same format as raw_loaded_config (array of &quot;filename =&gt; \%content&quot;).</p>
<p>The default algorithm is sorted by filename (<b>mind</b>: '-' &lt; '.').</p> <h3>loaded_config</h3>
<p>This attribute contains the config loaded and transformed while constructing the instance. Construction is done from <i>sorted_loaded_config</i>, ignoring the filename part.</p>
<p>For classes set up using</p>

<pre>  use MooX::ConfigFromFile config_singleton = 1;
</pre>
<p>this attribute is cached from the very first construction and fed by overwritten <i>builder</i>. The content of this attribute is passed to lower <i>BUILDARGS</i>.</p> <h2>AUTHOR</h2>
<p>Jens Rehsack, &quot;&lt;rehsack at cpan.org&gt;&quot;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Toby Inkster suggested to rely on BUILDARGS instead of intercepting object creation with nasty hacks. He also taught me a bit more how Moo(se) works.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2013-2018 Jens Rehsack.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
