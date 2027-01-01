---
title: "boolean(3)"
name: "boolean"
section: "3"
letter: "b"
url: "/docs/linux/man/3-boolean/"
description: "boolean – Boolean support for Perl"
---

<p>boolean – Boolean support for Perl</p> <h2>VERSION</h2>
<p>This document describes boolean version <b>0.46</b>.</p> <h2>SYNOPSIS</h2>
<pre><code>    use boolean;
    do &amp;always if true;
    do &amp;never if false;
    do &amp;maybe if boolean($value)-&gt;isTrue;</code></pre><p>and:</p><pre><code>    use boolean ':all';
    $guess = int(rand(2)) % 2 ? true : false;
    do &amp;something if isTrue($guess);
    do &amp;something_else if isFalse($guess);</code></pre><h2>DESCRIPTION</h2>
<p>Most programming languages have a native &quot;Boolean&quot; data type. Perl does not.</p>
<p>Perl has a simple and well known Truth System. The following scalar values are false:</p>

<pre>    $false1 = undef;
    $false2 = 0;
    $false3 = 0.0;
    $false4 = '';
    $false5 = '0';
</pre>
<p>Every other scalar value is true.</p>
<p>This module provides basic Boolean support, by defining two special objects: &quot;true&quot; and &quot;false&quot;.</p> <h2>RATIONALE</h2>
<p>When sharing data between programming languages, it is important to support the same group of basic types. In Perlish programming languages, these types include: Hash, Array, String, Number, Null and Boolean. Perl lacks native Boolean support.</p>
<p>Data interchange modules like YAML and JSON can now &quot;use boolean&quot; to encode<i>decode</i>roundtrip Boolean values.</p> <h2>FUNCTIONS</h2>
<p>This module defines the following functions:</p>
<dl> 
<dt>&quot;true&quot;</dt> 
<dd>This function returns a scalar value which will evaluate to true. The value is a singleton object, meaning there is only one &quot;true&quot; value in a Perl process at any time. You can check to see whether the value is the &quot;true&quot; object with the isTrue function described below.</dd> 
<dt>&quot;false&quot;</dt> 
<dd>This function returns a scalar value which will evaluate to false. The value is a singleton object, meaning there is only one &quot;false&quot; value in a Perl process at any time. You can check to see whether the value is the &quot;false&quot; object with the isFalse function described below.</dd> 
<dt>&quot;boolean($scalar)&quot;</dt> 
<dd>Casts the scalar value to a boolean value. If $scalar is true, it returns &quot;boolean::true&quot;, otherwise it returns &quot;boolean::false&quot;.</dd> 
<dt>&quot;isTrue($scalar)&quot;</dt> 
<dd>Returns &quot;boolean::true&quot; if the scalar passed to it is the &quot;boolean::true&quot; object. Returns &quot;boolean::false&quot; otherwise.</dd> 
<dt>&quot;isFalse($scalar)&quot;</dt> 
<dd>Returns &quot;boolean::true&quot; if the scalar passed to it is the &quot;boolean::false&quot; object. Returns &quot;boolean::false&quot; otherwise.</dd> 
<dt>&quot;isBoolean($scalar)&quot;</dt> 
<dd>Returns &quot;boolean::true&quot; if the scalar passed to it is the &quot;boolean::true&quot; or &quot;boolean::false&quot; object. Returns &quot;boolean::false&quot; otherwise.</dd>
</dl> <h2>METHODS</h2>
<p>Since true and false return objects, you can call methods on them.</p>
<dl> 
<dt>&quot;$boolean-&gt;isTrue&quot;</dt> 
<dd>Same as isTrue($boolean).</dd> 
<dt>&quot;$boolean-&gt;isFalse&quot;</dt> 
<dd>Same as isFalse($boolean).</dd>
</dl> <h2>USE OPTIONS</h2>
<p>By default this module exports the &quot;true&quot;, &quot;false&quot; and &quot;boolean&quot; functions.</p>
<p>The module also defines these export tags:</p>
<dl> 
<dt>&quot;:all&quot;</dt> 
<dd>Exports &quot;true&quot;, &quot;false&quot;, &quot;boolean&quot;, &quot;isTrue&quot;, &quot;isFalse&quot;, &quot;isBoolean&quot;</dd>
</dl> <h2>DEPRECATIONS</h2>
<p>This module offered an export tag, &quot;-truth&quot;, that overrides the Perl interpreter's internal values for true and false. This has been found to corrupt the interpreter in some circumstances. Also, these overrides will no longer be possible as of Perl 5.22. Therefore, the &quot;-truth&quot; import tag is deprecated.</p> <h2>JSON SUPPORT</h2>
<p>JSON::MaybeXS (or less preferably JSON.pm ) will encode Perl data with boolean.pm values correctly if you use the &quot;convert_blessed&quot; option:</p>

<pre>    use JSON::MaybeXS;
    use boolean -truth;
    my $json = JSON::MaybeXS-&gt;new-&gt;convert_blessed;
    say $json-&gt;encode({false =&gt; (0 == 1)});     # Says: '{&quot;false&quot;:false}',
</pre> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007-2016. Ingy döt Net.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
