---
title: "News::FormArticle(3)"
name: "news-formarticle"
section: "3"
letter: "n"
url: "/docs/linux/man/3-news-formarticle/"
description: "News::FormArticle – derivative of News::Article"
---

<p>News::FormArticle – derivative of News::Article</p> <h2>SYNOPSIS</h2>
<pre><code>  use News::FormArticle;</code></pre><p>See below for functions available.</p><h2>DESCRIPTION</h2>
<p>Like News::Article, but designed to be constructed from a file containing form text with substitutions.</p>
<p>Currently, the source text is substituted as follows:</p>
<p>Variables are denoted by $NAME or @NAME (where NAME is any simple identifier). (The sequences $$ and @@ denote literal $ and @ characters.) Variables of the form $NAME are expected to supply scalar values which are interpolated; variables of the form @NAME are expected to supply lists (or references to arrays) which are interpolated with separating newlines.</p>
<p>Values of variables are found by consulting the list of sources supplied. Each source may be either a reference to a hash, or a reference to code.</p>
<p>Source hashes may contain as values either the desired value (scalar or reference to array), or a typeglob, or a code reference which will be called to return the result. (Since typeglobs are allowed values, it is possible to supply a reference to a module symbol table as a valid source.)</p>
<p>Code references supplied as sources are invoked with the variable name (including the leading $ or @) as the only parameter. In the degenerate case, all variables accessible in the source scope may be made available for interpolation by supplying the following as a source:</p>

<pre>  sub { eval shift }
</pre>
<p>If multiple sources are supplied, then each is consulted in turn until a defined value is found.</p> <h2>USAGE</h2>
<pre>  use News::FormArticle;
</pre>
<p>Exports nothing.</p> <h2>Constructor</h2>
<dl> 
<dt>new ( FILE [, SOURCE [...]] )</dt> 
<dd>Construct an article from the specified file, performing variable substitution with values supplied by the &quot;SOURCE&quot; parameters (see Description). FILE is any form of data recognised by News::Article\'s <b>read()</b> method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997 Andrew Gierth &lt;andrew@erlenstar.demon.co.uk&gt;</p>
<p>This code may be used and/or distributed under the same terms as Perl itself.</p>
