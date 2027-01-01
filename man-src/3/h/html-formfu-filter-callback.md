---
title: "HTML::FormFu::Filter::Callback(3)"
name: "html-formfu-filter-callback"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-filter-callback/"
description: "HTML::FormFu::Filter::Callback – filter with custom subroutine"
---

<p>HTML::FormFu::Filter::Callback – filter with custom subroutine</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    $field-&gt;filter({
        type     =&gt; 'Callback',
        callback =&gt; \&amp;my_filter,
    });
    ---
    elements:
      - type: Text
        name: foo
        filters:
          - type: Callback
            callback: "main::my_filter"
    sub my_filter {
        my ($value) = @_;
        # do something to $value
        return $value;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Filter using a user-provided subroutine.</p> <h2>METHODS</h2> <h3>callback</h3>
<p>Arguments: \&amp;code-reference</p>
<p>Arguments: &quot;subroutine-name&quot;</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p>
<p>Based on the original source code of HTML::Widget::Filter::Callback, by Lyo Kato, &quot;lyo.kato@gmail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
