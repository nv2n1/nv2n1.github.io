---
title: "BibTeX::Parser::Author(3)"
name: "bibtex-parser-author"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bibtex-parser-author/"
description: "BibTeX::Author – Contains a single author for a BibTeX document."
---

<p>BibTeX::Author – Contains a single author for a BibTeX document.</p> <h2>SYNOPSIS</h2>
<p>This class is a wrapper for a single BibTeX author. It is usually created by a BibTeX::Parser.</p><pre><code>    use BibTeX::Parser::Author;
    my $entry = BibTeX::Parser::Author-&gt;new($full_name);
    
    my $firstname = $author-&gt;first;
    my $von       = $author-&gt;von;
    my $last      = $author-&gt;last;
    my $jr        = $author-&gt;jr;
    # or ...
    
    my ($first, $von, $last, $jr) = BibTeX::Author-&gt;split($fullname);</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>Create new author object. Expects full name as parameter.</p> <h3>first</h3>
<p>Set or get first name(s).</p> <h3>von</h3>
<p>Set or get 'von' part of name.</p> <h3>last</h3>
<p>Set or get last name(s).</p> <h3>jr</h3>
<p>Set or get 'jr' part of name.</p> <h3>split</h3>
<p>Split name into (firstname, von part, last name, jr part). Returns array with four strings, some of them possibly empty.</p> <h3>to_string</h3>
<p>Return string representation of the name, as described next.</p> <h2>NOTES</h2>
<p>BibTeX allows three representations of a person's name:</p>
<dl> 
<dt>1.</dt> 
<dd>First von Last</dd> 
<dt>2.</dt> 
<dd>von Last, First</dd> 
<dt>3.</dt> 
<dd>von Last, Jr, First</dd>
</dl>
<p>The module always converts the first form to the second or third one to allow simple string comparisons.</p>
<p>The algorithm to determine the von part is the following: von part consists of tokens where the first letter at brace level 0 is in lower case. Anything in a &quot;special characters&quot; is on brace level 0. Thus the following tokens are considered von parts: &quot;von&quot;, &quot;\NOOP{von}Von&quot;, and the following token is not: &quot;{von}&quot;</p> <h2>VERSION</h2>
<p>version 1.95</p> <h2>AUTHOR</h2>
<p>Gerhard Gossen &lt;gerhard.gossen@googlemail.com&gt; and Boris Veytsman &lt;boris@varphi.com&gt; and Karl Berry &lt;karl@freefriends.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2013-2026 Gerhard Gossen, Boris Veytsman, Karl Berry</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
