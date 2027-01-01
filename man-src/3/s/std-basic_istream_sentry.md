---
title: "std::basic_istream_sentry(3)"
name: "std-basic_istream_sentry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_istream_sentry/"
description: "std::basic_istream< _CharT, _Traits >::sentry – Performs setup work for input streams."
---

<p>std::basic_istream&lt; _CharT, _Traits &gt;::sentry – Performs setup work for input streams.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;istream&gt;</code></pre><h3>Public Types</h3><pre><code>typedef __istream_type::__ctype_type __ctype_type
typedef _Traits::int_type __int_type
typedef basic_istream&lt; _CharT, _Traits &gt; __istream_type
typedef basic_streambuf&lt; _CharT, _Traits &gt; __streambuf_type
typedef _Traits traits_type
Easy access to dependent types.</code></pre><h3>Public Member Functions</h3><p>sentry (basic_istream&lt; _CharT, _Traits &gt; &amp;__is, bool __noskipws=false) The constructor performs all the work. operator bool () const Quick status checking.</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::basic_istream&lt; _CharT, _Traits &gt;::sentry&quot;Performs setup work for input streams.</p>
<p>Objects of this class are created before all of the standard extractors are run. It is responsible for <i>exception-safe prefix and suffix operations,</i> although only prefix actions are currently required by the standard.</p> <h2>Member Typedef Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; typedef _Traits <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::sentry::traits_type</h3>
<p>Easy access to dependent types.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::sentry::sentry (<b>basic_istream</b>&lt; _CharT, _Traits &gt; &amp; __is, bool __noskipws = false) [explicit]</h3>
<p>The constructor performs all the work.</p>
<p><b>Parameters</b></p>
<p><i>__is</i> The input stream to guard.
<br/>
<i>__noskipws</i> Whether to consume whitespace or not.</p>
<p>If the stream state is good (<i>__is.good()</i> is true), then the following actions are performed, otherwise the sentry state is false (<i>not okay</i>) and failbit is set in the stream state.</p>

<p>The sentry's preparatory actions are:</p>

<dl> 
<dt>1.</dt> 
<dd>if the stream is tied to an output stream, is.tie()-&gt;flush() is called to synchronize the output sequence</dd> 
<dt>2.</dt> 
<dd>if <i>__noskipws</i> is false, and ios_base::skipws is set in is.flags(), the sentry extracts and discards whitespace characters from the stream. The currently imbued locale is used to determine whether each character is whitespace.</dd>
</dl>
<p>If the stream state is still good, then the sentry state becomes true (<i>okay</i>).</p>
<p>References <b>std::basic_istream&lt; _CharT, _Traits &gt;::basic_istream()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::good()</b>, and <b>std::ios_base::goodbit</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_istream</b>&lt; _CharT, _Traits &gt;::sentry::operator bool () const [inline], [explicit]</h3>
<p>Quick status checking.</p>
<p><b>Returns</b></p>
<p>The sentry state.</p>
<p>For ease of use, sentries may be converted to booleans. The return value is that of the sentry state (true == okay).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
