---
title: "Biblio::Citation::Parser::Citebase(3)"
name: "biblio-citation-parser-citebase"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-citation-parser-citebase/"
description: "Biblio::Citation::Parser::Citebase – Citebase's citation parsing module"
---

<p>Biblio::Citation::Parser::Citebase – Citebase's citation parsing module</p> <h2>DESCRIPTION</h2>
<p>This module is an updated (and hopefully improved) version of Zhuoan Jiao's citation-parsing modules.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Biblio::Citation::Parser::Citebase;
        $parser = new Biblio::Citation::Parser::Citebase([$source_identifier]);
        $metadata = $parser-&gt;parse($citation);
        print "Author: ", $metadata-&gt;{aufirst}, " ", $metadata-&gt;{aulast}, "\n";</code></pre><dl> 
<dt>$p = new Biblio::Citation::Parser::Citebase([$citation],[$source_identifier]);</dt> 
<dd>Create a new citation parser, optionally parsing $citation with $source_identifier. If a citation is given the return blessed hash will contain the structured data.</dd> 
<dt>$md = $p-&gt;parse($citation, [$source_identifier]);</dt> 
<dd>Parses a string, $citation, and returns a blessed hash of the structured data.</dd>
</dl>
