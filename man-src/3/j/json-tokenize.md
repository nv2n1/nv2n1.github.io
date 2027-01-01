---
title: "JSON::Tokenize(3)"
name: "json-tokenize"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-tokenize/"
description: "JSON::Tokenize – Tokenize JSON"
---

<p>JSON::Tokenize – Tokenize JSON</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Tokenize ':all';
    
    my $input = '{"tuttie":["fruity", true, 100]}';
    my $token = tokenize_json ($input);
    print_tokens ($token, 0);
    
    sub print_tokens
    {
        my ($token, $depth) = @_;
        while ($token) {
            my $start = tokenize_start ($token);
            my $end = tokenize_end ($token);
            my $type = tokenize_type ($token);
            print "   " x $depth;
            my $value = substr ($input, $start, $end - $start);
            print "'$value' has type '$type'.\n";
            my $child = tokenize_child ($token);
            if ($child) {
                print_tokens ($child, $depth+1);
            }
            my $next = tokenize_next ($token);
            $token = $next;
        }
    }</code></pre><p>This outputs</p><pre><code>    '{"tuttie":["fruity", true, 100]}' has type 'object'.
       '"tuttie"' has type 'string'.
       ':' has type 'colon'.
       '["fruity", true, 100]' has type 'array'.
          '"fruity"' has type 'string'.
          ',' has type 'comma'.
          'true' has type 'literal'.
          ',' has type 'comma'.
          '100' has type 'number'.</code></pre><h2>VERSION</h2>
<p>This documents version 0.62 of JSON::Tokenize corresponding to git commit d04630086f6c92fea720cba4568faa0cbbdde5a6 &lt;https://github.com/benkasminbullock/JSON-Parse/commit/d04630086f6c92fea720cba4568faa0cbbdde5a6&gt; released on Sat Jul 16 08:23:13 2022 +0900.</p> <h2>DESCRIPTION</h2>
<p>This is a module for tokenizing a JSON string. &quot;Tokenizing&quot; means breaking the string into individual tokens, without creating any Perl structures. It uses the same underlying code as JSON::Parse. Tokenizing can be used for tasks such as picking out or searching through parts of a large JSON structure without storing each part of the entire structure in memory.</p>
<p>This module is an experimental part of JSON::Parse and its interface is likely to change. The tokenizing functions are currently written in a very primitive way.</p> <h2>FUNCTIONS</h2> <h3>tokenize_child</h3>
<pre>    my $child = tokenize_child ($child);
</pre>
<p>Walk the tree of tokens.</p> <h3>tokenize_end</h3>
<pre>    my $end = tokenize_end ($token);
</pre>
<p>Get the end of the token as a byte offset from the start of the string. Note this is a byte offset not a character offset.</p> <h3>tokenize_json</h3>
<pre>    my $token = tokenize_json ($json);
</pre> <h3>tokenize_next</h3>
<pre>    my $next = tokenize_next ($token);
</pre>
<p>Walk the tree of tokens.</p> <h3>tokenize_start</h3>
<pre>    my $start = tokenize_start ($token);
</pre>
<p>Get the start of the token as a byte offset from the start of the string. Note this is a byte offset not a character offset.</p> <h3>tokenize_text</h3>
<pre>    my $text = tokenize_text ($json, $token);
</pre>
<p>Given a token $token from this parsing and the JSON in $json, return the text which corresponds to the token. This is a convenience function written in Perl which uses &quot;tokenize_start&quot; and &quot;tokenize_end&quot; and &quot;substr&quot; to get the string from $json.</p> <h3>tokenize_type</h3>
<pre>    my $type = tokenize_type ($token);
</pre>
<p>Get the type of the token as a string. The possible return values are</p>

<pre>    &quot;array&quot;,
    &quot;initial state&quot;,
    &quot;invalid&quot;,
    &quot;literal&quot;,
    &quot;number&quot;,
    &quot;object&quot;,
    &quot;string&quot;,
    &quot;unicode escape&quot;
</pre> <h2>AUTHOR</h2>
<p>Ben Bullock, &lt;bkb@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENCE</h2>
<p>This package and associated files are copyright (C) 2016-2022 Ben Bullock.</p>
<p>You can use, copy, modify and redistribute this package and associated files under the Perl Artistic Licence or the GNU General Public Licence.</p>
