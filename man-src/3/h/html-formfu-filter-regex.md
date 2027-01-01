---
title: "HTML::FormFu::Filter::Regex(3)"
name: "html-formfu-filter-regex"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-regex/"
description: "HTML::FormFu::Filter::Regex – regexp-based match/replace filter"
---

<p>HTML::FormFu::Filter::Regex – regexp-based match/replace filter</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<p>The following filter would turn "1234-5678" into "****-****".</p><pre><code>    type: Regex
    match: \d
    replace: *</code></pre><h2>DESCRIPTION</h2>
<p>Regular expression-based match / replace filter.</p> <h2>METHODS</h2> <h3>match</h3>
<p>A regex object or string to be used in the &quot;left-hand side&quot; of a &quot;s///g&quot; regular expression.</p>
<p>Default Value: qr/./</p> <h3>replace</h3>
<p>A string to be used in the &quot;right-hand side&quot; of a &quot;s///g&quot; regular expression. The string will replace every occurrence of &quot;match&quot;.</p>
<p>Default Value: ''</p> <h3>eval</h3>
<p>Arguments: $bool</p>
<p>If true, the regex modifier &quot;/e&quot; is used, so that the contents of the &quot;replace&quot; string are &quot;eval&quot;'d.</p>
<p>This allows the use of variables such as $1 or any other perl expression.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
