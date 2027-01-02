---
title: "Dist::Zilla::Prereqs(3)"
name: "dist-zilla-prereqs"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-prereqs/"
description: "Dist::Zilla::Prereqs – the prerequisites of a Dist::Zilla distribution"
---

<p>Dist::Zilla::Prereqs – the prerequisites of a Dist::Zilla distribution</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Dist::Zilla::Prereqs is a subcomponent of Dist::Zilla. The &quot;prereqs&quot; attribute on your Dist::Zilla object is a Dist::Zilla::Prereqs object, and is responsible for keeping track of the distribution's prerequisites.</p>
<p>In fact, a Dist::Zilla::Prereqs object is just a thin layer over a CPAN::Meta::Prereqs object, stored in the &quot;cpan_meta_prereqs&quot; attribute.</p>
<p>Almost everything this object does is proxied to the CPAN::Meta::Prereqs object, so you should really read how <i>that</i> works.</p>
<p>Dist::Zilla::Prereqs proxies the following methods to the CPAN::Meta::Prereqs object:</p>
<ul> <li>finalize</li> <li>is_finalized</li> <li>requirements_for</li> <li>as_string_hash</li>
</ul> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>register_prereqs</h3>
<pre>  $prereqs-&gt;register_prereqs(%prereqs);
  $prereqs-&gt;register_prereqs(\%arg, %prereqs);
</pre>
<p>This method adds new minimums to the prereqs object. If a hashref is the first arg, it may have entries for &quot;phase&quot; and &quot;type&quot; to indicate what kind of prereqs are being registered. (For more information on phase and type, see CPAN::Meta::Spec.) For example, you might say:</p>

<pre>  $prereqs-&gt;register_prereqs(
    { phase =&gt; 'test', type =&gt; 'recommends' },
    'Test::Foo' =&gt; '1.23',
    'XML::YZZY' =&gt; '2.01',
  );
</pre>
<p>If not given, phase and type default to runtime and requires, respectively.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
