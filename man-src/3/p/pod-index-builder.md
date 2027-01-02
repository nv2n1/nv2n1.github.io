---
title: "Pod::Index::Builder(3)"
name: "pod-index-builder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-index-builder/"
description: "Pod::Index::Builder – Build a pod index"
---

<p>Pod::Index::Builder – Build a pod index</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Index::Builder;
    my $p = Pod::Index::Builder-&gt;new(
        pi_base =&gt; $base_path,
    );
    for my $file (@ARGV) {
        $p-&gt;parse_from_file($file);
    }
    $p-&gt;print_index;</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Pod::Parser that reads POD and outputs nothing. However, it saves the position of every X&lt;&gt; entry it sees. The index can be retrieved as a hashref, or printed in a format that is understandable by Pod::Index::Search.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd>The constructor, inherited from Pod::Parser. The only optional argument that cares about is &quot;pi_base&quot;. If given, it is used as a base when converting pathnames to package names. For example, if &quot;pi_path&quot; = &quot;lib&quot;, the filename <i>lib/Pod/Index.pm</i> will turn into &quot;Pod::Index&quot;, instead of the undesirable &quot;lib::Pod::Index&quot;.</dd> 
<dt>pod_index</dt> 
<dd>Retrieves the index as a hashref. The hash keys are the keywords contained in the X&lt;&gt; tags, <i>normalized to lowercase</i>; the values are array references of Pod::Index::Entry objects.</dd> 
<dt>print_index</dt> 
<dd> <pre>    $parser-&gt;print_index($fh);
    $parser-&gt;print_index($filename);
    $parser-&gt;print_index();
    </pre> <p>Prints the index to the given output filename or filehandle (or STDOUT by default). The format is tab-delimited, with the following columns:</p>  <pre>    1) keyword
    2) podname 
    3) line number
    4) context (title of section containing this entry)
    </pre> <p>The index is sorted by keyword in a case-insensitive way.</p> </dd>
</dl> <h2>VERSION</h2>
<p>0.14</p> <h2>SEE ALSO</h2>
<p>Pod::Index, Pod::Index::Entry, Pod::Index::Search, Pod::Parser, perlpod</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
