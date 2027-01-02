---
title: "Git::Version::Compare(3)"
name: "git-version-compare"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-version-compare/"
description: "Git::Version::Compare – Functions to compare Git versions"
---

<p>Git::Version::Compare – Functions to compare Git versions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Version::Compare qw( cmp_git );
    # result: 1.2.3 1.7.0.rc0 1.7.4.rc1 1.8.3.4 1.9.3 2.0.0.rc2 2.0.3 2.3.0.rc1
    my @versions = sort cmp_git qw(
      1.7.4.rc1 1.9.3 1.7.0.rc0 2.0.0.rc2 1.2.3 1.8.3.4 2.3.0.rc1 2.0.3
    );</code></pre><h2>DESCRIPTION</h2>
<p>Git::Version::Compare contains a selection of subroutines that make dealing with Git-related things (like versions) a little bit easier.</p>
<p>The strings to compare can be version numbers, tags from &quot;git.git&quot; or the output of &quot;git version&quot; or &quot;git describe&quot;.</p>
<p>These routines collect the knowledge about Git versions that was accumulated while developing Git::Repository.</p> <h2>AVAILABLE FUNCTIONS</h2>
<p>By default Git::Version::Compare does not export any subroutines.</p>
<p>All the comparison version functions die when given strings that do not look like Git version numbers (the check is done with &quot;looks_like_git&quot;).</p> <h3>lt_git</h3>
<pre>    if ( lt_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;lt&quot; operator.</p> <h3>gt_git</h3>
<pre>    if ( gt_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;gt&quot; operator.</p> <h3>le_git</h3>
<pre>    if ( le_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;le&quot; operator.</p> <h3>ge_git</h3>
<pre>    if ( ge_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;ge&quot; operator.</p> <h3>eq_git</h3>
<pre>    if ( eq_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;eq&quot; operator.</p> <h3>ne_git</h3>
<pre>    if ( ne_git( $v1, $v2 ) ) { ... }
</pre>
<p>A Git-aware version of the &quot;ne&quot; operator.</p> <h3>cmp_git</h3>
<pre>    @versions = sort cmp_git @versions;
</pre>
<p>A Git-aware version of the &quot;cmp&quot; operator.</p> <h3>looks_like_git</h3>
<pre>    # true
    looks_like_git(`git version`);    # duh
    # false
    looks_like_git('v1.7.3_02');      # no _ in git versions
</pre>
<p>Given a string, returns true if it looks like a Git version number (and can therefore be parsed by &quot;Git::Version::Number&quot;) and false otherwise.</p>
<p>It accepts the version strings from all standard Git versions and from some non-standard Gits as well, such as GitLab's embedded Git which uses a special suffix like &quot;.gl1&quot;.</p> <h2>EXPORT TAGS</h2> <h3>:ops</h3>
<p>Exports &quot;lt_git&quot;, &quot;gt_git&quot;, &quot;le_git&quot;, &quot;ge_git&quot;, &quot;eq_git&quot;, and &quot;ne_git&quot;.</p> <h3>:all</h3>
<p>Exports &quot;lt_git&quot;, &quot;gt_git&quot;, &quot;le_git&quot;, &quot;ge_git&quot;, &quot;eq_git&quot;, &quot;ne_git&quot;, &quot;cmp_git&quot;, and &quot;looks_like_git&quot;.</p>  <h2>Version numbers</h2>
<p>Version numbers as returned by &quot;git version&quot; are in the following formats (since the 1.4 series, in 2006):</p>

<pre>    # stable version
    1.6.0
    2.7.1
    # maintenance release
    1.8.5.6
    # release candidate
    1.6.0.rc2
    # development version
    # (the last two elements come from `git describe`)
    1.7.1.209.gd60ad
    1.8.5.1.21.gb2a0afd
    2.3.0.rc0.36.g63a0e83
</pre>
<p>In the &quot;git.git&quot; repository, several commits have multiple tags (e.g. &quot;v1.0.1&quot; and &quot;v1.0.2&quot; point respectively to &quot;v1.0.0a&quot; and &quot;v1.0.0b&quot;). Pre-1.0.0 versions also have non-standard formats like &quot;0.99.9j&quot; or &quot;1.0rc2&quot;.</p>
<p>This explains why:</p>

<pre>    # this is true
    eq_git( '0.99.9l', '1.0rc4' );
    eq_git( '1.0.0a',  '1.0.1' );
    # this is false
    ge_git( '1.0rc3', '0.99.9m' );
</pre>
<p>&quot;git version&quot; appeared in version 1.3.0. &quot;git --version&quot; appeared in version 0.99.7. Before that, there is no way to know which version of Git one is dealing with.</p>
<p>&quot;Git::Version::Compare&quot; converts all version numbers to an internal format before performing a simple string comparison.</p> <h3>Development versions</h3>
<p>Prior to &quot;1.4.0-rc1&quot; (June 2006), compiling a development version of Git would lead &quot;git --version&quot; to output &quot;1.x-GIT&quot; (with &quot;x&quot; in &quot;0 .. 3&quot;), which would make comparing versions that are very close a futile exercise.</p>
<p>Other issues exist when comparing development version numbers with one another. For example, 1.7.1.1 is greater than both &quot;1.7.1.1.gc8c07&quot; and &quot;1.7.1.1.g5f35a&quot;, and 1.7.1 is less than both. Obviously, &quot;1.7.1.1.gc8c07&quot; will compare as greater than &quot;1.7.1.1.g5f35a&quot; (asciibetically), but in fact these two version numbers cannot be compared, as they are two siblings children of the commit tagged &quot;v1.7.1&quot;). For practical purposes, the version-comparison methods declares them equal.</p>
<p>Therefore:</p>

<pre>    # this is true
    lt_git( '1.8.5.4.8.g7c9b668', '1.8.5.4.19.g5032098' );
    gt_git( '1.3.GIT', '1.3.0' );
    # this is false
    ne_git( '1.7.1.1.gc8c07', '1.7.1.1.g5f35a' );
    gt_git( '1.3.GIT', '1.3.1' );
</pre>
<p>If one were to compute the set of all possible version numbers (as returned by &quot;git --version&quot;) for all git versions that can be compiled from each commit in the <i>git.git</i> repository, the result would not be a totally ordered set. Big deal.</p>
<p>Also, don't be too precise when requiring the minimum version of Git that supported a given feature. The precise commit in git.git at which a given feature was added doesn't mean as much as the release branch in which that commit was merged.</p> <h2>SEE ALSO</h2>
<p>Test::Requires::Git, for defining Git version requirements in test scripts that need <b>git</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2023 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
