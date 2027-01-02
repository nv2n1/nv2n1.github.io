---
title: "JavaScript::Beautifier(3)"
name: "javascript-beautifier"
section: "3"
letter: "j"
url: "/docs/linux/man/3-javascript-beautifier/"
description: "JavaScript::Beautifier – Beautify Javascript (beautifier for javascript)"
---

<p>JavaScript::Beautifier – Beautify Javascript (beautifier for javascript)</p> <h2>SYNOPSIS</h2>
<pre><code>    use JavaScript::Beautifier qw/js_beautify/;
    my $pretty_js = js_beautify( $js_source_code, {
        indent_size =&gt; 4,
        indent_character =&gt; ' ',
    } );</code></pre><h2>DESCRIPTION</h2>
<p>This module is mostly a Perl-rewrite of &lt;http://github.com/einars/js-beautify/tree/master/beautify.js&gt;</p>
<p>You can check it through &lt;http://jsbeautifier.org/&gt;</p> <h2>FUNCTIONS</h2>
<p>$js_source_code = &lt;&lt;'EOF'; <br/> a = 12; <br/> {return '\\w+';} EOF</p> <h3>js_beautify( $js_source_code, $opts );</h3>
<p>Beautify javascript source code contained in a string with the included options, described below.</p>
<p><i>Options</i></p>
<dl> 
<dt>indent_size</dt> 
 
<dt>indent_character</dt> 
<dd>if you prefer Tab than Space, try:  <pre>    {
        indent_size =&gt; 1,
        indent_character =&gt; &quot;\t&quot;,
    }
    </pre> </dd> 
<dt>preserve_newlines</dt> 
<dd>Default is 1  <pre>    my $in = &quot;var\na=dont_preserve_newlines&quot;;
    my $out = &quot;var a = dont_preserve_newlines&quot;;
    my $js = js_beautify( $in, { preserve_newlines =&gt; 0 } );
    # $out eq $js
    $in = &quot;var\na=do_preserve_newlines&quot;;
    $out = &quot;var\na = do_preserve_newlines&quot;;
    $js = js_beautify( $in, { preserve_newlines =&gt; 1 } );
    # $out eq $js
    </pre> </dd> 
<dt>space_after_anon_function</dt> 
<dd>Default is 0</dd>
</dl> <h2>AUTHOR</h2>
<p>Fayland Lam, &quot;&lt;fayland at gmail.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2018 Fayland Lam, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
