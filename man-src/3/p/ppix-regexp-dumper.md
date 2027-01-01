---
title: "PPIx::Regexp::Dumper(3)"
name: "ppix-regexp-dumper"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ppix-regexp-dumper/"
description: "PPIx::Regexp::Dumper – Dump the results of parsing regular expressions"
---

<p>PPIx::Regexp::Dumper – Dump the results of parsing regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code> use PPIx::Regexp::Dumper;
 PPIx::Regexp::Dumper-&gt;new( 'qr{foo}smx' )
     -&gt;print();</code></pre><h2>INHERITANCE</h2>
<p>&quot;PPIx::Regexp::Dumper&quot; is a PPIx::Regexp::Support.</p>
<p>&quot;PPIx::Regexp::Dumper&quot; has no descendants.</p> <h2>DESCRIPTION</h2>
<p>This class generates a formatted dump of a PPIx::Regexp::Element object (or any subclass thereof), a PPIx::Regexp::Tokenizer object, or a string that can be made into one of these.</p> <h2>METHODS</h2>
<p>This class provides the following public methods. Methods not documented here are private, and unsupported in the sense that the author reserves the right to change or remove them without notice.</p> <h3>new</h3>
<pre> my $dumper = PPIx::Regexp::Dumper-&gt;new(
     '/foo/', ordinal =&gt; 1,
 );
</pre>
<p>This static method instantiates the dumper. It takes the string, PPI::Element, PPIx::Regexp::Element, or PPIx::Regexp::Tokenizer to be dumped as the first argument. Optional further arguments may be passed as name/value pairs.</p>
<p>The following options are recognized:</p>
<dl> 
<dt>default_modifiers array_reference</dt> 
<dd>This argument is a reference to a list of default modifiers to be applied to the statement being parsed. See PPIx::Regexp <b>new()</b> for the details.</dd> 
<dt>encoding name</dt> 
<dd>This argument is the name of the encoding of the regular expression. If specified, it is passed through to PPIx::Regexp-&gt;<b>new()</b>. It also causes an &quot;Encode::encode&quot; to be done on any parse content dumped.</dd> 
<dt>explain Boolean</dt> 
<dd>If true, this option causes the explain() output of each object to be dumped.</dd> 
<dt>indent number</dt> 
<dd>This argument is the number of additional spaces to indent each level of the parse hierarchy. This is ignored if either the &quot;test&quot; or &quot;tokens&quot; argument is true. <p>The default is 2.</p> </dd> 
<dt>margin number</dt> 
<dd>This is the number of spaces to indent the top level of the parse hierarchy. This is ignored if the &quot;test&quot; argument is true. <p>The default is zero.</p> </dd> 
<dt>ordinal Boolean</dt> 
<dd>If true, this option causes the &quot;ordinal&quot; values of PPIx::Regexp::Token::Literal objects to be dumped.</dd> 
<dt>perl_version Boolean</dt> 
<dd>If true, this option causes the &quot;perl_version_introduced&quot; and &quot;perl_version_removed&quot; values associated with each object dumped to be displayed.</dd> 
<dt>ppi Boolean</dt> 
<dd>If true, any Perl code contained in the object will be dumped.</dd> 
<dt>short Boolean</dt> 
<dd>If true, leading 'PPIx::Regexp::' will be removed from the class names in the output.</dd> 
<dt>strict Boolean</dt> 
<dd>This option is passed on to the parser, where it specifies whether the parse should assume &quot;use re 'strict'&quot; is in effect. <p>The 'strict' pragma was introduced in Perl 5.22, and its documentation says that it is experimental, and that there is no commitment to backward compatibility. The same applies to the parse produced when this option is asserted.</p> <p>The default is false.</p> </dd> 
<dt>significant Boolean</dt> 
<dd>If true, this option causes only significant elements to be dumped. <p>The default is false.</p> </dd> 
<dt>test Boolean</dt> 
<dd>If true, this option causes the output to be formatted as a regression test rather than as a straight dump. The output produced by asserting this option is explicitly undocumented, in the sense that the author reserves the right to change the generated output without notice of any kind. <p>The default is false.</p> </dd> 
<dt>tokens Boolean</dt> 
<dd>If true, this option causes a dump of tokenizer output rather than of a full parse of the regular expression. This is forced true if the dump is of a PPIx::Regexp::Tokenizer. <p>The default is false.</p> </dd> 
<dt>trace number</dt> 
<dd>If greater than zero, this option causes a trace of the parse. This option is unsupported in the sense that the author reserves the right to change it without notice. <p>The default is zero.</p> </dd> 
<dt>verbose number</dt> 
<dd>If greater than zero, this option causes additional information to be given about the elements found. This option is unsupported in the sense that the author reserves the right to change it without notice. <p>The default is zero.</p> </dd> 
<dt>width Boolean</dt> 
<dd>If true, this option causes a dump of the width of the object.</dd>
</dl>
<p>If the thing to be dumped was a string, unrecognized arguments are passed to &quot;PPIx::Regexp::Tokenizer-&gt;new()&quot;. Otherwise they are ignored.</p> <h3>list</h3>
<pre> print map { &quot;$_\n&quot; } $dumper-&gt;list();
</pre>
<p>This method produces an array containing the dump output, one line per element. The output has no left margin applied, and no newlines.</p> <h3>print</h3>
<pre> $dumper-&gt;print();
</pre>
<p>This method simply prints the result of &quot;string&quot; to standard out.</p> <h3>string</h3>
<pre> print $dumper-&gt;string();
</pre>
<p>This method adds left margin and newlines to the output of &quot;list&quot;, concatenates the result into a single string, and returns that string.</p> <h2>SUPPORT</h2>
<p>Support is by the author. Please file bug reports at &lt;https://github.com/trwyant/perl-PPIx-Regexp/issues&gt; or in electronic mail to the author.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>harryfmudd at comcast dot net</i></p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2009-2023, 2025-2026 by Thomas R. Wyant, III</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl 5.10.0. For more details, see the full text of the licenses in the directory LICENSES.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
