---
title: "Filter::m4(3)"
name: "filter-m4"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-m4/"
description: "Filter::m4 – M4 source filter"
---

<p>Filter::m4 – M4 source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::m4;
    use Filter::m4 'prefix';</code></pre><h2>DESCRIPTION</h2>
<p>This source filter pipes the current source file through the M4 macro processor (&quot;m4&quot;) if it is available.</p>
<p>As with all source filters its scope is limited to the current source file only. Every file you want to be processed by the filter must have the following line near the top.</p>

<pre>    use Filter::m4;
</pre> <h2>EXAMPLE</h2>
<p>Here is a small example that shows how to define and use an M4 macro:</p>

<pre>    use Filter::m4;
    define(`foo', `$1 =~ s/bar/baz/r')
    $a = &quot;foobar&quot;;
    print &quot;a = &quot; . foo(`$a') . &quot;\n&quot;;
</pre>
<p>The output of the above example:</p>

<pre>    a = foobaz
</pre> <h2>NOTES</h2>
<p>By default, M4 uses ` and ' as quotes; however, this is configurable using M4's &quot;changequote&quot; builtin.</p>
<p>M4 uses $1, $2, etc., to indicate arguments in macros. To avoid clashes with Perl regex syntax it is recommended to use Perl's alternative forms &quot;${1}&quot;, &quot;${1}&quot;, etc.</p>
<p>The following keywords in M4 and Perl are identical:</p>

<pre>    eval
    format
    index
    mkstemp
    shift
    substr
</pre>
<p>If you need such keywords in your Perl code you have to use one of the following three solutions.</p>
<ul> <li>Protect the keyword with M4 quotes, for example `shift'.</li> <li>Redefine the problematic M4 builtin using &quot;defn&quot;, as outlined in section <i>Renaming macros</i> of the M4 info manual.</li> <li>Use the &quot;prefix&quot; option. This adds the prefix &quot;m4_&quot; to all M4 builtins (but not to user-defined macros). For example, you will have to use &quot;m4_shift&quot; instead of &quot;shift&quot;.</li>
</ul> <h2>AUTHOR</h2>
<p>Werner Lemberg</p> <h2>DATE</h2>
<p>17th March 2018.</p>
