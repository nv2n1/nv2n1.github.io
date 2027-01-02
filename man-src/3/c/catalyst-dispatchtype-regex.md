---
title: "Catalyst::DispatchType::Regex(3)"
name: "catalyst-dispatchtype-regex"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-dispatchtype-regex/"
description: "Catalyst::DispatchType::Regex – Regex DispatchType"
---

<p>Catalyst::DispatchType::Regex – Regex DispatchType</p> <h2>SYNOPSIS</h2>
<pre><code>See Catalyst::DispatchType.</code></pre><h2>DESCRIPTION</h2>
<p><b>Status: Deprecated.</b> Regex dispatch types have been deprecated and removed from Catalyst core. It is recommend that you use Chained methods or other techniques instead. As part of the refactoring, the dispatch priority of Regex vs Regexp vs LocalRegex vs LocalRegexp may have changed. Priority is now influenced by when the dispatch type is first seen in your application.</p>
<p>When loaded, a warning about the deprecation will be printed to STDERR. To suppress the warning set the CATALYST_NOWARN_DEPRECATE environment variable to a true value.</p>
<p>Dispatch type managing path-matching behaviour using regexes. For more information on dispatch types, see:</p>
<ul> <li>Catalyst::Manual::Intro for how they affect application authors</li> <li>Catalyst::DispatchType for implementation information.</li>
</ul> <h2>METHODS</h2> <h3>$self-&gt;list($c)</h3>
<p>Output a table of all regex actions, and their private equivalent.</p> <h3>$self-&gt;match( $c, $path )</h3>
<p>Checks path against every compiled regex, and offers the action for any regex which matches a chance to match the request. If it succeeds, sets action, match and captures on $c-&gt;req and returns 1. If not, returns 0 without altering $c.</p> <h3>$self-&gt;register( $c, $action )</h3>
<p>Registers one or more regex actions for an action object. Also registers them as literal paths.</p>
<p>Returns 1 if any regexps were registered.</p> <h3>$self-&gt;register_regex($c, $re, $action)</h3>
<p>Register an individual regex on the action. Usually called from the register method.</p> <h3>$self-&gt;uri_for_action($action, $captures)</h3>
<p>returns a URI for this action if it can find a regex attributes that contains the correct number of () captures. Note that this may function incorrectly in the case of nested captures - if your regex does (...(..))..(..) you'll need to pass the first and third captures only.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
