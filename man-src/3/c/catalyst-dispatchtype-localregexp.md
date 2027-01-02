---
title: "Catalyst::DispatchType::LocalRegexp(3)"
name: "catalyst-dispatchtype-localregexp"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-localregexp/"
description: "Catalyst::DispatchType::LocalRegexp – LocalRegexp DispatchType"
---

<p>Catalyst::DispatchType::LocalRegexp – LocalRegexp DispatchType</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::DispatchType.</code></pre><h2>DESCRIPTION</h2>
<p><b>Status: Deprecated.</b> Regex dispatch types have been deprecated and removed from Catalyst core. It is recommend that you use Chained methods or other techniques instead. As part of the refactoring, the dispatch priority of Regex vs Regexp vs LocalRegex vs LocalRegexp may have changed. Priority is now influenced by when the dispatch type is first seen in your application.</p>
<p>When loaded, a warning about the deprecation will be printed to STDERR. To suppress the warning set the CATALYST_NOWARN_DEPRECATE environment variable to a true value.</p>
<p>Dispatch type managing path-matching behaviour using regexes. This simply supports the alternate spelling of &quot;LocalRegex&quot;. All the work is done in Catalyst::DispatchType::LocalRegex. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
