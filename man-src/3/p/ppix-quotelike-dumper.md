---
title: "PPIx::QuoteLike::Dumper(3)"
name: "ppix-quotelike-dumper"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-quotelike-dumper/"
description: "PPIx::QuoteLike::Dumper – Dump the results of parsing quotelike things"
---

<p>PPIx::QuoteLike::Dumper – Dump the results of parsing quotelike things</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::QuoteLike::Dumper;
 PPIx::QuoteLike::Dumper-&gt;new( '"foo$bar baz"' )
   -&gt;print();</code></pre><h2>DESCRIPTION</h2>
<p>This class generates a formatted dump of a PPIx::QuoteLike object, or a string that can be made into such an object.</p> <h2>METHODS</h2>
<p>This class supports the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>new</h3>
<pre> my $dumper = PPIx::QuoteLike::Dumper-&gt;new(
     '&quot;foo$bar baz&quot;',
     variables  =&gt; 1,
 );
</pre>
<p>This static method instantiates the dumper. It takes the string or PPIx::QuoteLike object to be dumped as the first argument. Optional further arguments may be passed as name/value pairs.</p>
<p>The following optional arguments are recognized:</p>
<dl> 
<dt>encoding name</dt> 
<dd>This argument is the encoding of the object to be dumped. It is passed through to PPIx::QuoteLike <b>new()</b> unless the first argument was a PPIx::QuoteLike object, in which case it is ignored.</dd> 
<dt>indent number</dt> 
<dd>This argument specifies the number of additional spaces to indent each level of the parse hierarchy. This is ignored if the &quot;tokens&quot; argument is true. <p>The default is 2.</p> </dd> 
<dt>margin number</dt> 
<dd>This argument is the number of additional spaces to indent the parse hierarchy, over those specified by the margin. <p>The default is 0.</p> </dd> 
<dt>perl_version Boolean</dt> 
<dd>This argument specifies whether or not the perl versions introduced and removed are included in the dump. <p>The default is 0 (i.e. false).</p> </dd> 
<dt>postderef Boolean</dt> 
<dd><b>THIS ARGUMENT IS DEPRECATED</b>. See DEPRECATION NOTICE in PPIx::QuoteLike for the details. <p>This argument specifies whether or not postfix dereferences are recognized in interpolations. It is passed through to PPIx::QuoteLike <b>new()</b> unless the first argument was a PPIx::QuoteLike object, in which case it is ignored.</p> </dd> 
<dt>ppi Boolean</dt> 
<dd>This argument specifies whether or not a PPI dump is provided for interpolations. <p>The default is 0 (i.e. false).</p> </dd> 
<dt>short Boolean</dt> 
<dd>If true, leading 'PPIx::QuoteLike::' will be removed from the class names in the output.</dd> 
<dt>tokens boolean</dt> 
<dd>If true, this argument causes an unstructured dump of tokens found in the parse. <p>The default is 0 (i.e. false).</p> </dd> 
<dt>variables Boolean</dt> 
<dd>If true, this argument causes all variables actually interpolated by any interpolations to be dumped. <p>The default is 0 (i.e. false).</p> </dd>
</dl> <h3>dump</h3>
<pre> print PPIx::Regexp::Dumper-&gt;dump( 'foo/bar.pl',
     variables =&gt; 1,
 );
</pre>
<p>This static method returns a string that represents a dump of its first argument. It takes the same optional arguments as <b>new()</b>. This method differs from <b>new()</b> in its interpretation of the first argument.</p>
<ul> <li>If the first argument is the name of a file, or is a SCALAR reference, it is made into a PPI::Document and all strings in the document are dumped.</li> <li>If the first argument is a PPI::Node all strings in the node are dumped. Note that a PPI::Document is a PPI::Node.</li>
</ul>
<p>Otherwise the first argument is handled just like <b>new()</b> would handle it.</p>
<p>The return is the string representation of the dump.</p>
<p>In addition to the optional arguments accepted by <b>new()</b>, the following can be specified:</p>
<dl> 
<dt>none</dt> 
<dd>This argument specifies a string to return if no dump can be produced (typically because the first argument is neither a file name nor text that is recognized by this package). If unspecified, or specified as &quot;undef&quot;, nothing is returned in this case.</dd>
</dl>
<p>The output for an individual quote-like object differs from the <b>string()</b> output on the same object in that it is preceded by the literal sting being dumped, and file and location information if that can be determined.</p> <h3>list</h3>
<pre> print map { &quot;$_\n&quot; } $dumper-&gt;list();
</pre>
<p>This method returns an array containing the dump output. one line per element. The output has no left margin applied, and no trailing newlines. Embedded newlines are probable if the &quot;ppi&quot; argument was specified when the dumper was instantiated.</p> <h3>print</h3>
<pre> $dumper-&gt;print();
</pre>
<p>This method simply prints the result of &quot;string&quot; to standard out.</p> <h3>string</h3>
<pre> print $dumper-&gt;string();
</pre>
<p>This method adds left margin and newlines to the output of &quot;list&quot;, concatenates the result into a single string, and returns that string.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-QuoteLike/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2016-2022, 2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the files <i>LICENSE-Artistic</i> and <i>LICENSE-GPL</i>.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
