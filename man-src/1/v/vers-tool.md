---
title: "vers-tool(1)"
name: "vers-tool"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vers-tool/"
description: "vers-tool – Version Range tool"
---

<p>vers-tool – Version Range tool</p> <h2>SYNOPSIS</h2>
<pre><code>    vers-tool [OPTIONS]...STRING
    vers-tool STRING --contains STRING
    vers-tool [--help|--man|-v]
    Options:
          --help                    Brief help message
          --man                     Full documentation
          -v                        Print version
          --contains=VERSION        Check if a version is contained within a range
          --format=FORMAT           Output format
          --json                    JSON output format (--format=json)
      -h, --human-readable          Human-readable format (--format=human-readable)
    Examples:
    Decode a "vers" string:
        vers-tool "vers:cpan/1.00|&gt;=2.00|&lt;5.00" | jq
    Check if a version is contained within a range:
        vers-tool "vers:cpan/1.00|&gt;=2.00|&lt;5.00" --contains "2.20"
    Humanize "vers":
        vers-tool "vers:cpan/1.00|&gt;=2.00|&lt;5.00" --human-readable
            cpan
            - equal 1.00
            - greater than or equal 2.00
            - less than 5.00</code></pre><h2>DESCRIPTION</h2>
<p>&quot;vers-tool&quot; Version Range tool</p>
<p>A version range specifier (aka. &quot;vers&quot;) is a URI string using the &quot;vers&quot; URI-scheme with this syntax:</p>

<pre>  vers:&lt;versioning-scheme&gt;/&lt;version-constraint&gt;|&lt;version-constraint&gt;|...
</pre>
<p>&quot;vers&quot; is the URI-scheme and is an acronym for &quot;VErsion Range Specifier&quot;.</p>
<p>The pipe &quot;|&quot; is used as a simple separator between &quot;version-constraint&quot;. Each &quot;version-constraint&quot; in this pipe-separated list contains a comparator and a version:</p>

<pre>  &lt;comparator:version&gt;
</pre>
<p>This list of &quot;version-constraint&quot; are signposts in the version timeline of a package that specify version intervals.</p>
<p>A &quot;version&quot; satisfies a version range specifier if it is contained within any of the intervals defined by these &quot;version-constraint&quot;.</p>
<p>&lt;https://github.com/package-url/vers-spec&gt;</p> <h2>EXAMPLES</h2>
<p>Decode a &quot;vers&quot; string:</p>

<pre>    vers-tool &quot;vers:cpan/1.00|&gt;=2.00|&lt;5.00&quot; | jq
</pre>
<p>Check if a version is contained within a range:</p>

<pre>    vers-tool &quot;vers:cpan/1.00|&gt;=2.00|&lt;5.00&quot; --contains &quot;2.20&quot;
</pre>
<p>Humanize &quot;vers&quot;:</p>

<pre>    vers-tool &quot;vers:cpan/1.00|&gt;=2.00|&lt;5.00&quot; --human-readable
        cpan
        - equal 1.00
        - greater than or equal 2.00
        - less than 5.00
</pre> <h2>AUTHOR</h2>
<p>Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2022-2025 Giuseppe Di Terlizzi &lt;https://metacpan.org/author/gdt&gt;</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
