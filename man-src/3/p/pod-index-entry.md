---
title: "Pod::Index::Entry(3)"
name: "pod-index-entry"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-index-entry/"
description: "Pod::Index::Entry – Represents Pod search result"
---

<p>Pod::Index::Entry – Represents Pod search result</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::Index::Entry;
    my $entry =  Pod::Index::Entry-&gt;new(
        keyword  =&gt; 'constructors',
        podname  =&gt; 'perlobj',
        line     =&gt; 42,
        filename =&gt; '/usr/lib/perl5/5.8.7/pod/perlobj.pod',
        context  =&gt; 'Using POD',
    );
    # trivial accessors
    my $podname  = $entry-&gt;podname;
    my $filename = $entry-&gt;filename;
    my $line     = $entry-&gt;line;
    my $context  = $entry-&gt;context;
    my $keyword  = $entry-&gt;keyword;
    # extract the POD for this entry
    my $pod      = $entry-&gt;pod;</code></pre><h2>DESCRIPTION</h2>
<p>This class represents a POD index entry. An entry is defined by the podname/filename, line number, and context. The entry object also has the ability to extract the POD &quot;scope&quot; from the filename.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $q = Pod::Index::Entry-&gt;new(%args);
    </pre> <p>Create a new search object. Possible arguments are:</p> </dd>
</dl> <dl> 
<dt>podname</dt> 
<dd>The name of the pod, such as .</dd> 
<dt>filename</dt> 
<dd>The filename for the pod, such as <i>Data/Dumper.pm</i>.</dd> 
<dt>line</dt> 
<dd>The line number where the scope of this entry begins.</dd> 
<dt>context</dt> 
<dd>The title of the section that contains this entry.</dd>
</dl> 
<dl> 
<dt>podname</dt> 
 
<dt>filename</dt> 
 
<dt>line</dt> 
 
<dt>context</dt> 
<dd>These are just simple accessors that return the value of these properties, as given to the constructor.</dd> 
<dt>pod</dt> 
<dd>Extracts the POD for the scope of the entry from $self-&gt;filename, beginning at $self-&gt;line. For a definition of <i>scope</i>, see Pod::Index. The POD extraction is delegated to the Pod::Index::Extract module.</dd>
</dl> <h2>VERSION</h2>
<p>0.14</p> <h2>SEE ALSO</h2>
<p>Pod::Index, Pod::Index::Search, Pod::Index::Extract</p> <h2>AUTHOR</h2>
<p>Ivan Tubert-Brohman &lt;itub@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 Ivan Tubert-Brohman. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
