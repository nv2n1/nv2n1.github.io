---
title: "Regexp::Common::URI::pop(3)"
name: "regexp-common-uri-pop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-uri-pop/"
description: "Regexp::Common::URI::pop – Returns a pattern for POP URIs."
---

<p>Regexp::Common::URI::pop -- Returns a pattern for POP URIs.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /URI/;
    while (&lt;&gt;) {
        /$RE{URI}{POP}/       and  print "Contains a POP URI.\n";
    }</code></pre><h2>DESCRIPTION</h2> <h3>$RE{URI}{POP}</h3>
<p>Returns a pattern that matches <i>POP</i> URIs, as defined by RFC 2384. POP URIs have the form:</p>

<pre>    &quot;pop:&quot; &quot;//&quot; [ user [ &quot;;AUTH&quot; ( &quot;*&quot; | auth_type ) ] &quot;@&quot; ]
                  host [ &quot;:&quot; port ]
</pre>
<p>Under &quot;{-keep}&quot;, the following are returned:</p>
<dl> 
<dt>$1</dt> 
<dd>The complete URI.</dd> 
<dt>$2</dt> 
<dd>The <i>scheme</i>.</dd> 
<dt>$3</dt> 
<dd>The <i>user</i>, if given.</dd> 
<dt>$4</dt> 
<dd>The <i>authentication type</i>, if given (could be a <i>*</i>).</dd> 
<dt>$5</dt> 
<dd>The <i>host</i>.</dd> 
<dt>$6</dt> 
<dd>The <i>port</i>, if given.</dd>
</dl> <h2>REFERENCES</h2>
<dl> 
<dt><b>[RFC 2384]</b></dt> 
<dd>Gellens, R.: <i>POP URL Scheme</i>. August 1998.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Regexp::Common::URI for other supported URIs.</p> <h2>AUTHOR</h2>
<p>Abigail. (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
