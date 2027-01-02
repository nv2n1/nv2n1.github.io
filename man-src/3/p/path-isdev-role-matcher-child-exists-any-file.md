---
title: "Path::IsDev::Role::Matcher::Child::Exists::Any::File(3)"
name: "path-isdev-role-matcher-child-exists-any-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-matcher-child-exists-any-file/"
description: "Path::IsDev::Role::Matcher::Child::Exists::Any::File – Match if a path contains one of any of a list of files"
---

<p>Path::IsDev::Role::Matcher::Child::Exists::Any::File – Match if a path contains one of any of a list of files</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;child_exists_file&quot;</h3>
<pre>    $class-&gt;child_exists_file( $result_object, $childname );
</pre>
<p>Return match if $childname exists as a file child of &quot;$result_object-&gt;path&quot;</p> <h3>&quot;child_exists_any_file&quot;</h3>
<pre>    $class-&gt;child_exists_any_file( $result_object, @childnames );
</pre>
<p>Return match if any of @childnames exist under &quot;$result_object-&gt;path&quot; and are files.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
