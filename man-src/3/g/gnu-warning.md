---
title: "gnu::warning(3)"
name: "gnu-warning"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnu-warning/"
description: "gnu::warning, gnu::error – diagnose function calls not removed by optimizations"
---

<p>gnu::warning, gnu::error – diagnose function calls not removed by optimizations</p> <h2>SYNOPSIS</h2>
<pre><code>[[gnu::warning(msg)]]
[[gnu::error(msg)]]</code></pre><h2>DESCRIPTION</h2>
<p>This attribute can be applied to a function. If the function call is not removed by optimizations, a diagnostic is emitted. The diagnostic contains the message <i>msg</i> and the location of the call in the source code.</p>
<p><b>[[gnu::error()]]</b> terminates the compilation after emitting the diagnostic.</p> <h2>VERSIONS</h2>
<dl> 
<dt><b>__attribute__((warning(</b><i>msg</i><b>)))</b></dt> 
 
<dt><b>__attribute__((error(</b><i>msg</i><b>)))</b></dt> 

</dl> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gcc 4.3, g++ 4.3, clang 14, clang++ 14.</p> <h2>CAVEATS</h2>
<p>This diagnostic is emitted by the compiler, so it doesn't take into account linker optimizations.</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdlib.h&gt;
[[gnu::warning(&quot;foo&quot;)]] void dontcall(void);
int
main(void)
{
	dontcall();  // Warning.
	if (0)
		dontcall();  // No warning.
	exit(EXIT_SUCCESS);
}
</pre>
