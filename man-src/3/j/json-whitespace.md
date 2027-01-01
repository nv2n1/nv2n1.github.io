---
title: "JSON::Whitespace(3)"
name: "json-whitespace"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-whitespace/"
description: "JSON::Whitespace – Alter the insignificant whitespace of JSON"
---

<p>JSON::Whitespace – Alter the insignificant whitespace of JSON</p> <h2>SYNOPSIS</h2>
<pre><code>    use JSON::Whitespace ':all';
    
    my $in = &lt;&lt;EOF;
    {
                "animals":{
                        "kingkong":"🦍"
                },
                "baka":[
                        "ドジ"
                ],
                "fruit":{
                        "grape":"🍇"
                },
                "moons":{
                        "🌑":0
                }
        }
    EOF
    my $minify = json_minify ($in);
    print $minify;</code></pre><p>This outputs</p><pre><code>    {"animals":{"kingkong":"🦍"},"baka":["ドジ"],"fruit":{"grape":"🍇"},"moons":{"🌑":0}}</code></pre><h2>VERSION</h2>
<p>This documents version 0.62 of JSON::Whitespace corresponding to git commit d04630086f6c92fea720cba4568faa0cbbdde5a6 &lt;https://github.com/benkasminbullock/JSON-Parse/commit/d04630086f6c92fea720cba4568faa0cbbdde5a6&gt; released on Sat Jul 16 08:23:13 2022 +0900.</p> <h2>DESCRIPTION</h2>
<p>This module offers functions to manipulate the &quot;insignificant whitespace&quot; part of a JSON string (the whitespace which is not inside strings). According to the JSON specification &quot;insignificant whitespace&quot; consists of space (%x20), horizontal tab (%x09), line feed or new line (%x0A) and carriage return (%x0D).</p> <h2>FUNCTIONS</h2> <h3>json_indent</h3>
<pre>    my $indented = json_indent ($json);
</pre>
<p>Add indentation to $json.</p> <h3>json_minify</h3>
<pre>    my $minified = json_minify ($json);
</pre>
<p>Remove all whitespace, including trailing newlines, from $json.</p> <h2>SEE ALSO</h2>
<p>Documentation about JSON is in JSON::Parse. JSON::Whitespace is based on JSON::Tokenize, which breaks JSON into tokens without putting it into Perl structures.</p> <h2>AUTHOR</h2>
<p>Ben Bullock, &lt;bkb@cpan.org&gt;</p> <h2>COPYRIGHT &amp; LICENCE</h2>
<p>This package and associated files are copyright (C) 2016-2022 Ben Bullock.</p>
<p>You can use, copy, modify and redistribute this package and associated files under the Perl Artistic Licence or the GNU General Public Licence.</p>
