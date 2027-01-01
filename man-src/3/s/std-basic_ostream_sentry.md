---
title: "std::basic_ostream_sentry(3)"
name: "std-basic_ostream_sentry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-basic_ostream_sentry/"
description: "std::basic_ostream< _CharT, _Traits >::sentry – Performs setup work for output streams."
---

<p>std::basic_ostream&lt; _CharT, _Traits &gt;::sentry – Performs setup work for output streams.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ostream&gt;</code></pre><h3>Public Member Functions</h3><p>sentry (basic_ostream&lt; _CharT, _Traits &gt; &amp;__os) The constructor performs preparatory work. ~sentry () Possibly flushes the stream. operator bool () const Quick status checking.</p><h2>Detailed Description</h2> <h3>template&lt;typename _CharT, typename _Traits&gt;</h3>
<p>class std::basic_ostream&lt; _CharT, _Traits &gt;::sentry&quot;Performs setup work for output streams.</p>
<p>Objects of this class are created before all of the standard inserters are run. It is responsible for <i>exception-safe prefix and suffix operations</i>.</p> <h2>Constructor &amp; Destructor Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::sentry::sentry (<b>basic_ostream</b>&lt; _CharT, _Traits &gt; &amp; __os) [explicit]</h3>
<p>The constructor performs preparatory work.</p>
<p><b>Parameters</b></p>
<p><i>__os</i> The output stream to guard.</p>
<p>If the stream state is good (<i>__os.good()</i> is true), then if the stream is tied to another output stream, is.tie()-&gt;flush() is called to synchronize the output sequences.</p>

<p>If the stream state is still good, then the sentry state becomes true (<i>okay</i>).</p>
<p>References <b>std::basic_ostream&lt; _CharT, _Traits &gt;::basic_ostream()</b>, <b>std::ios_base::failbit</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::good()</b>, <b>std::basic_ios&lt; _CharT, _Traits &gt;::setstate()</b>, and <b>std::basic_ios&lt; _CharT, _Traits &gt;::tie()</b>.</p> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::sentry::~sentry () [inline]</h3>
<p>Possibly flushes the stream. If ios_base::unitbuf is set in os.flags(), and std::uncaught_exception() is true, the sentry destructor calls flush() on the output stream.</p>
<p>References <b>std::ios_base::badbit</b>, and <b>std::ios_base::unitbuf</b>.</p> <h2>Member Function Documentation</h2> <h3>template&lt;typename _CharT, typename _Traits&gt; <b>std::basic_ostream</b>&lt; _CharT, _Traits &gt;::sentry::operator bool () const [inline], [explicit]</h3>
<p>Quick status checking.</p>
<p><b>Returns</b></p>
<p>The sentry state.</p>
<p>For ease of use, sentries may be converted to booleans. The return value is that of the sentry state (true == okay).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
