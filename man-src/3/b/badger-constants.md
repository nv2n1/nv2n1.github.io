---
title: "Badger::Constants(3)"
name: "badger-constants"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-constants/"
description: "Badger::Constants – defines constants for other Badger modules"
---

<p>Badger::Constants – defines constants for other Badger modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger::Constants 'HASH';
    
    if (ref $something eq HASH) {
        # rejoice!  No need to quote the word 'HASH'
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module defines a number of constants used by other &quot;Badger&quot; modules. They can be imported into the caller's namespace by naming them as options to the &quot;use Badger::Constants&quot; statement:</p>

<pre>    use Badger::Constants 'HASH';
    print HASH;   # HASH
</pre>
<p>Alternatively, one of the tagset identifiers may be specified to import different sets of constants.</p>

<pre>    use Badger::Constants ':types';
    print HASH;   # HASH
</pre> <h2>EXPORTABLE CONSTANTS</h2> <h3>CONSTANTS</h3>
<p>Set to &quot;Badger::Constants&quot;.</p> <h3>SCALAR</h3>
<p>The literal word &quot;SCALAR&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq SCALAR) {
        ...
    }
</pre> <h3>ARRAY</h3>
<p>The literal word &quot;ARRAY&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq ARRAY) {
        ...
    }
</pre> <h3>HASH</h3>
<p>The literal word &quot;HASH&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq HASH) {
        ...
    }
</pre> <h3>CODE</h3>
<p>The literal word &quot;CODE&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq CODE) {
        ...
    }
</pre> <h3>GLOB</h3>
<p>The literal word &quot;GLOB&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq GLOB) {
        ...
    }
</pre> <h3>REGEX</h3>
<p>The literal word &quot;Regexp&quot;, typically used for testing references.</p>

<pre>    if (ref $data eq REGEX) {
        ...
    }
</pre> <h3>FALSE</h3>
<p>A false value (0)</p> <h3>TRUE</h3>
<p>A true value (1)</p> <h3>OFF</h3>
<p>A generic flag used to disable things (0).</p> <h3>ON</h3>
<p>A generic flag used to enable things (1).</p> <h3>ALL</h3>
<p>The literal string &quot;all&quot;.</p> <h3>NONE</h3>
<p>The literal string &quot;none&quot;.</p> <h3>DEFAULT</h3>
<p>The literal string &quot;default&quot;.</p> <h3>WARN</h3>
<p>The literal string &quot;warn&quot;.</p> <h3>LAST</h3>
<p>The value -1, used to index the last item in an array.</p>

<pre>    $array[LAST];
</pre> <h3>CRLF</h3>
<p>An unambiguous carriage return and newline sequence: &quot;\015\012&quot;</p> <h3>PKG</h3>
<p>An alias for the &quot;::&quot; symbol used to delimiter Perl packages. Typically used to construct symbol references.</p>

<pre>    use Badger::Constants 'PKG';
    use constant EXAMPLE =&gt; 'EXAMPLE';
    
    my $var = ${ $pkg.PKG.EXAMPLE };   # same as: ${&quot;${pkg}::EXAMPLE&quot;}
</pre> <h3>DOT</h3>
<p>An alias for a dot &quot;.&quot;.</p> <h3>REFS</h3>
<p>The literal string &quot;refs&quot;. Typically used like so:</p>

<pre>    no strict REFS;
</pre> <h3>ONCE</h3>
<p>The literal string &quot;once&quot;. Typically used like so:</p>

<pre>    no warnings ONCE;
</pre> <h3>BLANK</h3>
<p>An empty string. How much more blank could this be? And the answer is none. None more blank.</p> <h3>SPACE</h3>
<p>A single space character. Not to be confused with the three dimensional fabric of reality that it happens to share a name with.</p> <h3>SLASH</h3>
<p>A forward slash as used to separate path segments in URIs and filesystem paths on sane operating systems.</p> <h3>DELIMITER</h3>
<p>A regular expression used to split whitespace delimited tokens. Also accepts commas with optional trailing whitespace as a delimiter.</p>

<pre>    $names = [ split DELIMITER, $names ] 
        unless ref $names eq ARRAY;
</pre> <h3>WILDCARD</h3>
<p>A regular expression used to match strings containing the &quot;*&quot; or &quot;?&quot; wildcard characters.</p>

<pre>    if ($path =~ WILDCARD) {
        # do something...
    }
</pre> <h3>UTF8</h3>
<p>The literal string &quot;utf8&quot;.</p> <h3>JSON</h3>
<p>The literal string &quot;json&quot;.</p> <h3>YAML</h3>
<p>The literal string &quot;yaml&quot;.</p> <h3>LOADED</h3>
<p>Contains the literal string &quot;BADGER_LOADED&quot;. The Badger::Class module uses it to define the $BADGER_LOADED variable in any modules that it loads.</p> <h2>EXPORTABLE TAG SETS</h2>
<p>The following tag sets and associated constants are defined:</p> <h3>:types</h3>
<pre>    SCALAR HASH ARRAY CODE REGEX
</pre> <h3>:values</h3>
<pre>    FALSE TRUE OFF ON ALL NONE DEFAULT
</pre> <h3>:all</h3>
<p>All the constants.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2009 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>See Badger::Exporter for more information on exporting variables.</p>
