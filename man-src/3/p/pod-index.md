---
title: "Pod::Index(3)"
name: "pod-index"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-index/"
description: "Pod::Index – Index and search PODs using X<> entries."
---

<p>Pod::Index – Index and search PODs using X&lt;&gt; entries.</p> <h2>SYNOPSIS</h2>
<pre><code>    ### to create an index:
    use Pod::Index::Builder;
    my $p = Pod::Index::Builder-&gt;new;
    for my $file (@ARGV) {
        $p-&gt;parse_from_file($file);
    }
    $p-&gt;print_index("index.txt");
    ### to search for a keyword in the index:
    use Pod::Index::Search;
    my $q = Pod::Index::Search-&gt;new(
        filename =&gt; 'index.txt',
    );
    my @results = $q-&gt;search('getprotobyname');
    for my $r (@results) {
        printf "%s\t%s\n", $r-&gt;podname, $r-&gt;line;
        print $r-&gt;pod;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The Pod-Index distribution includes various modules for indexing and searching POD that is appropriately marked with X&lt;&gt; POD codes.</p>
<p>&quot;Pod::Index&quot;, as a module, does nothing. Everything is done by Pod::Index::Builder, Pod::Index::Search, and other helper modules.</p>
<p>This document discusses some of the general issues with POD indexing; specifically, the recommended conventions for the use of X&lt;&gt; codes.</p> <h2>BACKGROUND</h2>
<p>The little-known (or at least little-used) X&lt;&gt; formatting code is described in perlpod:</p>

<pre>  &quot;X&lt;topic name&gt;&quot; -- an index entry
    This is ignored by most formatters, but some may use it for build-
    ing indexes.  It always renders as empty-string.  Example: &quot;X&lt;abso-
    lutizing relative URLs&gt;&quot;
</pre> <h2>CONVENTIONS FOR THE USE OF X&lt;&gt; CODES</h2> <h3>Placement of the X&lt;&gt; entries</h3>
<p>First, a definition. By &quot;scope&quot;, I mean the part of the document that is deemed relevant to an index entry, and that may be extracted and shown in isolation by a processing or display tool. For example, perldoc -f considers the scope of a function to end at the beginning of the next =item, or at the end of the enclosing =over.</p>
<p>The X&lt;&gt; entries should be added at the end of a command or textblock paragraph (verbatim paragraphs are excluded). The scope of the index entry starts at the beginning of the paragraph to which it was attached; the end of the scope depends on the command type:</p>
<p>1) if the X&lt;&gt; is at the end of a textblock, the scope is that paragraph and zero or more verbatim paragraphs immediately following it.</p>
<p>2) if the X&lt;&gt; is at the end of a command paragraph, it depends on the type of command:</p>
<dl> 
<dt>=head1, head2, etc.</dt> 
<dd>The scope ends right before the next heading with equal or higher level. That is, a =head1 ends at the next =head1, and a =head2 ends at the next =head2 or =head1.</dd> 
<dt>=item</dt> 
<dd>The scope ends right before the next =item, or the =back that terminates the containing list. Note: &quot;empty&quot; items are not counted for terminating scopes, to allow for cases where multiple =items head a block of text. For example,  <pre>    =item function
    X&lt;function&gt;
    X&lt;otherfunction&gt;
    =item otherfunction
    C&lt;function&gt; and C&lt;otherfunction&gt; do the same thing,
    even if they    have different names...
    =item lemonade
    </pre> <p>Here the scope of the X&lt;function&gt; and X&lt;otherfunction&gt; entries starts with &quot;=item function&quot;, and ends right before &quot;=item lemonade&quot;.</p> </dd>
</dl>
<p>3) other command paragraphs, such as =back, =over, =begin, =end, and =for should not be used for attaching X&lt;&gt; entries.</p> <h3>Content of the X&lt;&gt; entry.</h3>
<ul> <li>It should contain plain text without further formatting codes (with the possible exception of E&lt;&gt;).</li> <li>It should be in lowercase, unless caps are required due to case-sensitivity or correctness.</li> <li>Non-word characters are allowed, so one can list things like operators and special variables.</li> <li>Use of synonyms is encouraged, to make things easier to find.</li> <li>To be consistent, words should be normalized to the singular whenever possible. For example, use X&lt;operator&gt; instead of X&lt;operators&gt;.</li> <li>The use of a comma in an index entry has a special meaning: it separates levels of hierarchy (or namespaces), as a way of classifying entries in more specific ways. For example, &quot;X&lt;operator, logical&gt;&quot;, or &quot;X&lt;operator, logical, xor&gt;&quot;. This information may be used by processing programs to arrange the entries, or for listing results when a user searches for a namespace that contains several entries.</li> <li>There's no limitation as to the number of times that a given entry can appear in a document or collection of documents. That is, it is not an error to have X&lt;whatever&gt; appear twice in the same file.</li>
</ul> <h2>VERSION</h2>
<p>0.14</p> <h2>SEE ALSO</h2>
<p>Pod::Index::Builder, Pod::Index::Search, Pod::Index::Entry, perlpod</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
