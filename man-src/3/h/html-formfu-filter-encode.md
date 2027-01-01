---
title: "HTML::FormFu::Filter::Encode(3)"
name: "html-formfu-filter-encode"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-encode/"
description: "HTML::FormFu::Filter::Encode – Encode/Decode Submitted Values"
---

<p>HTML::FormFu::Filter::Encode – Encode/Decode Submitted Values</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>   # in your config:
   elements:
      - type: Text
        filters:
           - type: Encode
             candidates:
                - utf8
                - Hebrew
   # if you want to encode the decoded string to something else
   elements:
      - type: Text
        filters:
           - type: Encode
             candidates:
                - utf8
                - Hebrew
             encode_to: UTF-32BE</code></pre><h2>AUTHOR</h2>
<p>Copyright (c) 2007 Daisuke Maki &lt;daisuke@endeworks.jp&gt; All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
