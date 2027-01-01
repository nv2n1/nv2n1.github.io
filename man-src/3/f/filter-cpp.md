---
title: "Filter::cpp(3)"
name: "filter-cpp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-cpp/"
description: "Filter::cpp – cpp source filter"
---

<p>Filter::cpp – cpp source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::cpp ;</code></pre><h2>DESCRIPTION</h2>
<p>This source filter pipes the current source file through the C pre-processor (cpp) if it is available.</p>
<p>As with all source filters its scope is limited to the current source file only. Every file you want to be processed by the filter must have a</p>

<pre>    use Filter::cpp ;
</pre>
<p>near the top.</p>
<p>Here is an example script which uses the filter:</p>

<pre>    use Filter::cpp ;
    #define FRED 1
    $a = 2 + FRED ;
    print &quot;a = $a\n&quot; ;
    #ifdef FRED
    print &quot;Hello FRED\n&quot; ;
    #else
    print &quot;Where is FRED\n&quot; ;
    #endif
</pre>
<p>And here is what it will output:</p>

<pre>    a = 3
    Hello FRED
</pre>
<p>This example below, provided by Michael G Schwern, shows a clever way to get Perl to use a C pre-processor macro when the Filter::cpp module is available, or to use a Perl sub when it is not.</p>

<pre>    # use Filter::cpp if we can.
    BEGIN { eval 'use Filter::cpp' }
    sub PRINT {
        my($string) = shift;
    #define PRINT($string) \
        (print $string.&quot;\n&quot;)
    }
     
    PRINT(&quot;Mu&quot;);
</pre>
<p>Look at Michael's Tie::VecArray module for a practical use.</p> <h2>AUTHOR</h2>
<p>Paul Marquess</p> <h2>DATE</h2>
<p>11th December 1995.</p>
