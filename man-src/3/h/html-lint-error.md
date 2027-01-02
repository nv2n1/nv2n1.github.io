---
title: "HTML::Lint::Error(3)"
name: "html-lint-error"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-lint-error/"
description: "HTML::Lint::Error – Error object for the Lint functionality"
---

<p>HTML::Lint::Error – Error object for the Lint functionality</p> <h2>SYNOPSIS</h2>
<pre><code>See HTML::Lint for all the gory details.</code></pre><h2>EXPORTS</h2>
<p>None. It's all object-based.</p> <h2>METHODS</h2>
<p>Almost everything is an accessor.</p> <h2>Error types: &quot;STRUCTURE&quot;, &quot;HELPER&quot;, &quot;FLUFF&quot;</h2>
<p>Each error has a type. Note that these roughly, but not exactly, go from most severe to least severe.</p>
<ul> <li>&quot;STRUCTURE&quot; <p>For problems that relate to the structural validity of the code. Examples: Unclosed &lt;TABLE&gt; tags, incorrect values for attributes, and repeated attributes.</p> </li> <li>&quot;HELPER&quot; <p>Helpers are notes that will help you with your HTML, or that will help the browser render the code better or faster. Example: Missing HEIGHT and WIDTH attributes in an IMG tag.</p> </li> <li>&quot;FLUFF&quot; <p>Fluff is for items that don't hurt your page, but don't help it either. This is usually something like an unknown attribute on a tag.</p> </li>
</ul> <h3><b>new()</b></h3>
<p>Create an object. It's not very exciting.</p> <h3>is_type( $type1 [, $type2 ] )</h3>
<p>Tells if any of <i></i><i>$type1</i><i></i>, <i></i><i>$type2</i><i></i>... match the error's type. Returns the type that matched.</p>

<pre>    if ( $err-&gt;is_type( HTML::Lint::Error::STRUCTURE ) ) {....
</pre> <h3><b>where()</b></h3>
<p>Returns a formatted string that describes where in the file the error has occurred.</p>
<p>For example,</p>

<pre>    (14:23)
</pre>
<p>for line 14, column 23.</p>
<p>The terrible thing about this function is that it's both a plain ol' formatting function as in</p>

<pre>    my $str = where( 14, 23 );
</pre>
<p>AND it's an object method, as in:</p>

<pre>    my $str = $error-&gt;where();
</pre>
<p>I don't know what I was thinking when I set it up this way, but it's bad practice.</p> <h3><b>as_string()</b></h3>
<p>Returns a nicely-formatted string for printing out to stdout or some similar user thing.</p> <h3><b>file()</b></h3>
<p>Returns the filename of the error, as set by the caller.</p> <h3><b>line()</b></h3>
<p>Returns the line number of the error.</p> <h3><b>column()</b></h3>
<p>Returns the column number, starting from 0</p> <h3><b>errcode()</b></h3>
<p>Returns the HTML::Lint error code. Don't rely on this, because it will probably go away.</p> <h3><b>errtext()</b></h3>
<p>Descriptive text of the error</p> <h3><b>type()</b></h3>
<p>Type of the error</p> <h2>POSSIBLE ERRORS</h2>
<p>Each possible error in HTML::Lint has a code. These codes are used to identify each error for when you need to turn off error checking for a specific error.</p> <h3>api-parse-not-called</h3>
<p>You called the &quot;errors()&quot; method before calling &quot;parse()&quot; and &quot;eof()&quot;.</p> <h3>api-eof-not-called</h3>
<p>You called the &quot;errors()&quot; method before calling &quot;eof()&quot;.</p> <h3>config-unknown-directive</h3>
<p>Unknown directive &quot;DIRECTIVE&quot;</p>
<p>You specified a directive in a comment for HTML::Lint that it didn't recognize.</p> <h3>config-unknown-value</h3>
<p>Unknown value &quot;VALUE&quot; for DIRECTIVE directive</p>
<p>Directive values can only be &quot;on&quot;, &quot;off&quot;, &quot;yes&quot;, &quot;no&quot;, &quot;true&quot;, &quot;false&quot;, &quot;0&quot; and &quot;1&quot;.</p> <h3>elem-unknown</h3>
<p>HTML::Lint doesn't know recognize the tag.</p> <h3>elem-unopened</h3>
<p>&quot;&lt;/tag&gt;&quot; with no opening &quot;&lt;tag&gt;&quot;.</p> <h3>elem-unclosed</h3>
<p>&quot;&lt;tag&gt;&quot; at WHERE is never closed.</p> <h3>elem-empty-but-closed</h3>
<p>&quot;&lt;tag&gt;&quot; is not a container -- &quot;&lt;/tag&gt;&quot; is not allowed.</p> <h3>elem-img-alt-missing</h3>
<p>&quot;&lt;img src=&quot;FILENAME.PNG&quot;&gt;&quot; does not have ALT text defined.</p> <h3>elem-img-sizes-missing</h3>
<p>&quot;&lt;img src=&quot;FILENAME.PNG&quot;&gt;&quot; tag has no HEIGHT and WIDTH attributes.</p> <h3>elem-nonrepeatable</h3>
<p>&quot;&lt;tag&gt;&quot; is not repeatable, but already appeared at WHERE.</p> <h3>doc-tag-required</h3>
<p>&quot;&lt;tag&gt;&quot; tag is required.</p> <h3>attr-repeated</h3>
<p>ATTR attribute in &quot;&lt;tag&gt;&quot; is repeated.</p> <h3>attr-unknown</h3>
<p>Unknown attribute &quot;ATTR&quot; for tag &quot;&lt;tag&gt;&quot;.</p> <h3>text-unclosed-entity</h3>
<p>Entity ENTITY is missing its closing semicolon</p> <h3>text-unknown-entity</h3>
<p>Entity ENTITY is unknown</p> <h3>text-use-entity</h3>
<p>Character &quot;CHAR&quot; should be written as ENTITY</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2018 Andy Lester.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License v2.0.</p>
<p>http://www.opensource.org/licenses/Artistic-2.0</p>
<p>Please note that these modules are not products of or supported by the employers of the various contributors to the code.</p> <h2>AUTHOR</h2>
<p>Andy Lester, &quot;andy at petdance.com&quot;</p>
