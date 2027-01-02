---
title: "Pod::Weaver::Role::StringFromComment(3)"
name: "pod-weaver-role-stringfromcomment"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-weaver-role-stringfromcomment/"
description: "Pod::Weaver::Role::StringFromComment – Extract a string from a specially formatted comment"
---

<p>Pod::Weaver::Role::StringFromComment – Extract a string from a specially formatted comment</p> <h2>VERSION</h2>
<p>version 4.020</p> <h2>OVERVIEW</h2>
<p>This role assists Pod::Weaver sections by allowing them to pull strings from the source comments formatted like:</p>

<pre>    # KEYNAME: Some string...
</pre>
<p>This is probably the most familiar to people using lines like the following to allow the Name section to determine a module's abstract:</p>

<pre>    # ABSTRACT: Provides the HypnoToad with mind-control powers
</pre>
<p>It will extract these strings by inspecting the &quot;ppi_document&quot; which must be given.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>PRIVATE METHODS</h2>
<p>This role supplies only methods meant to be used internally by its consumer.</p> <h3>_extract_comment_content($ppi_doc, $key)</h3>
<p>Given a key, try to find a comment matching &quot;# $key:&quot; in the $ppi_document and return everything but the prefix.</p>
<p>e.g., given a document with a comment in it of the form:</p>

<pre>    # ABSTRACT: Yada yada...
</pre>
<p>...and this is called...</p>

<pre>    $self-&gt;_extract_comment_content($ppi, 'ABSTRACT')
</pre>
<p>...it returns to us:</p>

<pre>    Yada yada...
</pre> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
