---
title: "Path::IsDev::Role::Matcher::Child::BaseName::MatchRegexp::File(3)"
name: "path-isdev-role-matcher-child-basename-matchregexp-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-isdev-role-matcher-child-basename-matchregexp-file/"
description: "Path::IsDev::Role::Matcher::Child::BaseName::MatchRegexp::File – Match if any children have basename's that match a regexp and are files"
---

<p>Path::IsDev::Role::Matcher::Child::BaseName::MatchRegexp::File – Match if any children have basename's that match a regexp and are files</p> <h2>VERSION</h2>
<p>version 1.001003</p> <h2>METHODS</h2> <h3>&quot;child_basename_matchregexp_file&quot;</h3>
<pre>    $class-&gt;child_basename_matchregexp_file( $result_object, $regexp );
</pre>
<p>Given a regexp $regexp, match if any of &quot;$result_object-&gt;path-&gt;children&quot; match the given regexp, on the condition that those that match are also files.</p>

<pre>    if ( $self-&gt;child_basename_matchregexp_file( $result_object, qr/^Change(.*)$/i ) ) {
        # result_object-&gt;path() contains at least one child that is a file and matches the regexp
    }
</pre> <h2>PRIVATE METHODS</h2> <h3>&quot;_this_child_isfile&quot;</h3>
<pre>    if ( $class-&gt;_this_child_isfile( $result_object, $child_path ) ) {
        ...
    }
</pre> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
