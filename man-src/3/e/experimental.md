---
title: "experimental(3)"
name: "experimental"
section: "3"
letter: "e"
url: "/docs/linux/man/3-experimental/"
description: "experimental – Experimental features made easy"
---

<p>experimental – Experimental features made easy</p> <h2>VERSION</h2>
<p>version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code> use experimental 'lexical_subs', 'signatures';
 my sub plus_one($value) { $value + 1 }</code></pre><h2>DESCRIPTION</h2>
<p>This pragma provides an easy and convenient way to enable or disable experimental features.</p>
<p>Every version of perl has some number of features present but considered &quot;experimental.&quot; For much of the life of Perl 5, this was only a designation found in the documentation. Starting in Perl v5.10.0, and more aggressively in v5.18.0, experimental features were placed behind pragmata used to enable the feature and disable associated warnings.</p>
<p>The &quot;experimental&quot; pragma exists to combine the required incantations into a single interface stable across releases of perl. For every experimental feature, this should enable the feature and silence warnings for the enclosing lexical scope:</p>

<pre>  use experimental 'feature-name';
</pre>
<p>To disable the feature and, if applicable, re-enable any warnings, use:</p>

<pre>  no experimental 'feature-name';
</pre>
<p>The supported features, documented further below, are:</p>
<ul> <li>&quot;args_array_with_signatures&quot; - allow @_ to be used in signatured subs. <p>This is supported on perl 5.20.0 and above, but is likely to be removed in the future.</p> </li> <li>&quot;array_base&quot; - allow the use of $[ to change the starting index of @array. <p>This was removed in perl 5.30.0.</p> </li> <li>&quot;autoderef&quot; - allow push, each, keys, and other built-ins on references. <p>This was added in perl 5.14.0 and removed in perl 5.24.0.</p> </li> <li>&quot;bitwise&quot; - allow the new stringwise bit operators <p>This was added in perl 5.22.0.</p> </li> <li>&quot;builtin&quot; - allow the use of the functions in the builtin:: namespace <p>This was added in perl 5.36.0</p> </li> <li>&quot;const_attr&quot; - allow the :const attribute on subs <p>This was added in perl 5.22.0.</p> </li> <li>&quot;declared_refs&quot; - enables aliasing via assignment to references <p>This was added in perl 5.26.0.</p> </li> <li>&quot;defer&quot; - enables the use of defer blocks <p>This was added in perl 5.36.0</p> </li> <li>&quot;extra_paired_delimiters&quot; - enables the use of more paired string delimiters than the traditional four, &quot;&lt;  &gt;&quot;, &quot;( )&quot;, &quot;{ }&quot;, and &quot;[ ]&quot;. <p>This was added in perl 5.36.</p> </li> <li>&quot;for_list&quot; - allows iterating over multiple values at a time with &quot;for&quot; <p>This was added in perl 5.36.0</p> </li> <li>&quot;isa&quot; - allow the use of the &quot;isa&quot; infix operator <p>This was added in perl 5.32.0.</p> </li> <li>&quot;lexical_topic&quot; - allow the use of lexical $_ via &quot;my $_&quot;. <p>This was added in perl 5.10.0 and removed in perl 5.24.0.</p> </li> <li>&quot;lexical_subs&quot; - allow the use of lexical subroutines. <p>This was added in 5.18.0, and became non-experimental (and always enabled) in 5.26.0.</p> </li> <li>&quot;postderef&quot; - allow the use of postfix dereferencing expressions <p>This was added in perl 5.20.0, and became non-experimental (and always enabled) in 5.24.0.</p> </li> <li>&quot;postderef_qq&quot; - allow the use of postfix dereferencing expressions inside interpolating strings <p>This was added in perl 5.20.0, and became non-experimental (and always enabled) in 5.24.0.</p> </li> <li>&quot;re_strict&quot; - enables strict mode in regular expressions <p>This was added in perl 5.22.0.</p> </li> <li>&quot;refaliasing&quot; - allow aliasing via &quot;\$x = \$y&quot; <p>This was added in perl 5.22.0.</p> </li> <li>&quot;regex_sets&quot; - allow extended bracketed character classes in regexps <p>This was added in perl 5.18.0, and became non-experimental (and always enabled) in 5.36.0.</p> <p>This is documented at &quot;Extended Bracketed Character Classes&quot; in perlrecharclass.</p> </li> <li>&quot;signatures&quot; - allow subroutine signatures (for named arguments) <p>This was added in perl 5.20.0.</p> </li> <li>&quot;smartmatch&quot; - allow the use of &quot;~~&quot; <p>This was added in perl 5.10.0, but it should be noted there are significant incompatibilities between 5.10.0 and 5.10.1.</p> <p>The feature was deprecated in perl 5.38.0, and undeprecated in 5.42.0.</p> </li> <li>&quot;switch&quot; - allow the use of &quot;~~&quot;, given, and when <p>This was added in perl 5.10.0.</p> <p>The feature was deprecated in perl 5.38.0, and undeprecated in 5.42.0.</p> </li> <li>&quot;try&quot; - allow the use of &quot;try&quot; and &quot;catch&quot; <p>This was added in perl 5.34.0</p> </li> <li>&quot;win32_perlio&quot; - allows the use of the :win32 IO layer. <p>This was added on perl 5.22.0.</p> </li>
</ul> <h3>Ordering matters</h3>
<p>Using this pragma to 'enable an experimental feature' is another way of saying that this pragma will disable the warnings which would result from using that feature. Therefore, the order in which pragmas are applied is important. In particular, you probably want to enable experimental features <i>after</i> you enable warnings:</p>

<pre>  use warnings;
  use experimental 'smartmatch';
</pre>
<p>You also need to take care with modules that enable warnings for you. A common example being Moose. In this example, warnings for the 'smartmatch' feature are first turned on by the warnings pragma, off by the experimental pragma and back on again by the Moose module (fix is to switch the last two lines):</p>

<pre>  use warnings;
  use experimental 'smartmatch';
  use Moose;
</pre> <h3>Disclaimer</h3>
<p>Because of the nature of the features it enables, forward compatibility can not be guaranteed in any way.</p> <h2>SEE ALSO</h2>
<p>perlexperiment contains more information about experimental features.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
