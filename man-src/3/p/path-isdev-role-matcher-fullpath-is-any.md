---
title: "Path::IsDev::Role::Matcher::FullPath::Is::Any(3)"
name: "path-isdev-role-matcher-fullpath-is-any"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-matcher-fullpath-is-any/"
description: "Path::IsDev::Role::Matcher::FullPath::Is::Any – Match if the current directory is the same directory from a list of absolute paths."
---

<p>Path::IsDev::Role::Matcher::FullPath::Is::Any – Match if the current directory is the same directory from a list of absolute paths.</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;fullpath_is_any&quot;</h3>
<p>Note, this is usually invoked on directories anyway.</p>

<pre>    if ( $self-&gt;fullpath_is_any( $result_object, '/usr/', '/usr/bin/foo' )) {
    }
</pre>
<p>Matches if any of the provided paths &quot;realpath&quot;'s correspond to &quot;$result_object-&gt;path-&gt;realpath&quot;</p> <h2>PRIVATE METHODS</h2> <h3>&quot;_fullpath_is&quot;</h3>
<pre>    $class-&gt;_fullpath_is( $result_object, $source_path, $comparison_path );
</pre>
<p>Does not match if $comparison_path does not exist.</p>
<p>Otherwise, compare $source_path vs &quot;$comparison_path-&gt;realpath&quot;, and return if they match.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
