---
title: "Path::FindDev(3)"
name: "path-finddev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-finddev/"
description: "Path::FindDev – Find a development path somewhere in an upper hierarchy."
---

<p>Path::FindDev – Find a development path somewhere in an upper hierarchy.</p> <h2>VERSION</h2>
<p>version v0.5.3</p> <h2>DESCRIPTION</h2>
<p>This package is mostly a glue layer around &quot;Path::IsDev&quot; with a few directory walking tricks.</p>

<pre>    use Path::FindDev qw( find_dev );
    if ( my $root = find_dev('/some/path/to/something/somewhere')) {
        print &quot;development root = $root&quot;;
    } else {
        print &quot;No development root :(&quot;;
    }
</pre> <h2>FUNCTIONS</h2> <h3>find_dev</h3>
<pre>    my $result = find_dev('/some/path');
</pre>
<p>If a &quot;dev&quot; directory is found at, or above, &quot;/some/path&quot;, it will be returned as a &quot;Path::Tiny&quot;</p>
<p>If you pass configurations to import:</p>

<pre>    use Path::FindDev find_dev =&gt; { set =&gt; $someset };
</pre>
<p>Then the exported &quot;find_dev&quot; will pass that set name to &quot;Path::IsDev&quot;.</p>
<p>Though you should only do this if</p>
<ul> <li>the default set is inadequate for your usage</li> <li>you don't want the set to be overridden by %ENV</li>
</ul>
<p>Additionally, you can call find_dev directly:</p>

<pre>    require Path::FindDev;
    my $result = Path::FindDev::find_dev('/some/path');
</pre>
<p>Which by design inhibits your capacity to specify an alternative set in code.</p> <h2>EXAMPLE USE-CASES</h2>
<p>Have you ever found yourself doing</p>

<pre>    use FindBin;
    use lib &quot;$FindBin::Bin/../../../tlib&quot;
</pre>
<p>In a test?</p>
<p>Have you found yourself paranoid of file-system semantics and tried</p>

<pre>    use FindBin;
    use Path::Tiny qw(path)
    use lib path($FindBin::Bin)-&gt;parent-&gt;parent-&gt;parent-&gt;child('tlib')-&gt;stringify;
</pre>
<p>Have you ever done either of the above in a test, only to find you've needed to move the test to a deeper hierarchy, and thus, need to re-write all your path resolution?</p>
<p>Have you ever had this problem for multiple files?</p>
<p>No more!</p>

<pre>    use FindBin;
    use Path::FindDev qw(find_dev);
    use lib find_dev($FindBin::Bin)-&gt;child('t','tlib')-&gt;stringify;
</pre>
<p>^ Should work, regardless of which test you put it in, and regardless of what $CWD happens to be when you call it.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
