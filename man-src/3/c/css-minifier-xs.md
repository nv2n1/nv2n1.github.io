---
title: "CSS::Minifier::XS(3)"
name: "css-minifier-xs"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-minifier-xs/"
description: "CSS::Minifier::XS – XS based CSS minifier"
---

<p>CSS::Minifier::XS – XS based CSS minifier</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::Minifier::XS qw(minify);
  my $css      = '...';
  my $minified = minify($css);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CSS::Minifier::XS&quot; is a CSS &quot;minifier&quot;; its designed to remove unnecessary whitespace and comments from CSS files, while also <b>not</b> breaking the CSS.</p>
<p>&quot;CSS::Minifier::XS&quot; is similar in function to &quot;CSS::Minifier&quot;, but is substantially faster as its written in XS and not just pure Perl.</p> <h2>METHODS</h2>
<dl> 
<dt>minify($css)</dt> 
<dd>Minifies the given $css, returning the minified CSS back to the caller.</dd>
</dl> <h2>HOW IT WORKS</h2>
<p>&quot;CSS::Minifier::XS&quot; minifies the CSS by removing unnecessary whitespace from CSS documents. Comment blocks are also removed, <i>except</i> when (a) they contain the word &quot;copyright&quot; in them, or (b) they're needed to implement the &quot;Mac/IE Comment Hack&quot;.</p>
<p>Internally, the minification is done by taking multiple passes through the CSS document:</p> <h3>Pass 1: Tokenize</h3>
<p>First, we go through and parse the CSS document into a series of tokens internally. The tokenizing process <b>does not</b> check to make sure that you've got syntactically valid CSS, it just breaks up the text into a stream of tokens suitable for processing by the subsequent stages.</p> <h3>Pass 2: Collapse</h3>
<p>We then march through the token list and collapse certain tokens down to their smallest possible representation. <i>If</i> they're still included in the final results we only want to include them at their shortest.</p>
<dl> 
<dt>Whitespace</dt> 
<dd>Runs of multiple whitespace characters are reduced down to a single whitespace character. If the whitespace contains any &quot;end of line&quot; (EOL) characters, then the end result is the <i>first</i> EOL character encountered. Otherwise, the result is the first whitespace character in the run.</dd> 
<dt>Comments</dt> 
<dd>Comments implementing the &quot;Mac/IE Comment Hack&quot; are collapsed down to the smallest possible comment that would still implement the hack (&quot;/*\*/&quot; to start the hack, and &quot;/**/&quot; to end it).</dd> 
<dt>Zero Units</dt> 
<dd>Zero Units (e.g. &quot;0px&quot;) are reduced down to just &quot;0&quot;, as the CSS specification indicates that the unit is not required when its a zero value.</dd>
</dl> <h3>Pass 3: Pruning</h3>
<p>We then go back through the token list and prune and remove unnecessary tokens.</p>
<dl> 
<dt>Whitespace</dt> 
<dd>Wherever possible, whitespace is removed; before+after comment blocks, and before+after various symbols/sigils.</dd> 
<dt>Comments</dt> 
<dd>Comments that either (a) are needed to implement the &quot;Mac/IE Comment Hack&quot;, or that (b) contain the word &quot;copyright&quot; in them are preserved. <b>All</b> other comments are removed.</dd> 
<dt>Symbols/Sigils</dt> 
<dd>Semi-colons that are immediately followed by a closing brace (e.g. &quot;;}&quot;) are removed; semi-colons are needed to separate multiple declarations, but aren't required at the end of a group.</dd> 
<dt>Everything else</dt> 
<dd>We keep everything else; identifiers, quoted literal strings, symbols/sigils, etc.</dd>
</dl> <h3>Pass 4: Re-assembly</h3>
<p>Lastly, we go back through the token list and re-assemble it all back into a single CSS string, which is then returned back to the caller.</p> <h2>AUTHOR</h2>
<p>Graham TerMarsch (cpan@howlingfrog.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-, Graham TerMarsch. All Rights Reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same license as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;CSS::Minifier&quot;.</p>
