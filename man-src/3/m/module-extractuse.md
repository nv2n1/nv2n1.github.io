---
title: "Module::ExtractUse(3)"
name: "module-extractuse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-extractuse/"
description: "Module::ExtractUse – Find out what modules are used"
---

<p>Module::ExtractUse – Find out what modules are used</p> <h2>VERSION</h2>
<p>version 0.344</p> <h2>SYNOPSIS</h2>
<pre><code>  use Module::ExtractUse;
  
  # get a parser
  my $p=Module::ExtractUse-&gt;new;
  
  # parse from a file
  $p-&gt;extract_use('/path/to/module.pm');
  
  # or parse from a ref to a string in memory
  $p-&gt;extract_use(\$string_containg_code);
  
  # use some reporting methods
  my $used=$p-&gt;used;           # $used is a HASHREF
  print $p-&gt;used('strict')     # true if code includes 'use strict'
  
  my @used=$p-&gt;array;
  my $used=$p-&gt;string;
  
  # you can get optional modules, that is used in eval context, in the same style
  my $used=$p-&gt;used_in_eval;           # $used is a HASHREF
  print $p-&gt;used_in_eval('strict')     # true if code includes 'use strict'
  
  my @used=$p-&gt;array_in_eval;
  my $used=$p-&gt;string_in_eval;
  
  # and mandatory modules, that is used out of eval context, in the same style, also.
  my $used=$p-&gt;used_out_of_eval;           # $used is a HASHREF
  print $p-&gt;used_out_of_eval('strict')     # true if code includes 'use strict'
  
  my @used=$p-&gt;array_out_of_eval;
  my $used=$p-&gt;string_out_of_eval;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Module::ExtractUse&quot; is basically a Parse::RecDescent grammar to parse Perl code. It tries very hard to find all modules (whether pragmas, Core, or from CPAN) used by the parsed code.</p>
<p>&quot;Usage&quot; is defined by either calling &quot;use&quot; or &quot;require&quot;.</p> <h3>Methods</h3>
<p><i>new</i></p>

<pre> my $p=Module::ExtractUse-&gt;new;
</pre>
<p>Returns a parser object</p>
<p><i>extract_use($code_to_parse)</i></p>

<pre>  $p-&gt;extract_use('/path/to/module.pm');
  $p-&gt;extract_use(\$string_containg_code);
</pre>
<p>Runs the parser.</p>
<p>$code_to_parse can be either a SCALAR, in which case &quot;Module::ExtractUse&quot; tries to open the file specified in $code_to_parse. Or a reference to a SCALAR, in which case &quot;Module::ExtractUse&quot; assumes the referenced scalar contains the source code.</p>
<p>The code will be stripped from POD (using Pod::Strip) and split on &quot;;&quot; (semicolon). Each statement (i.e. the stuff between two semicolons) is checked by a simple regular expression.</p>
<p>If the statement contains either 'use' or 'require', the statement is handed over to the parser, who then tries to figure out, <b>what</b> is used or required. The results will be saved in a data structure that you can examine afterwards.</p>
<p>You can call &quot;extract_use&quot; several times on different files. It will count how many files were examined and how often each module was used.</p> <h3>Accessor Methods</h3>
<p>Those are various ways to get at the result of the parse.</p>
<p>Note that &quot;extract_use&quot; returns the parser object, so you can say</p>

<pre>  print $p-&gt;extract_use($code_to_parse)-&gt;string;
</pre>
<p><i>used</i></p>

<pre>    my $used=$p-&gt;used;           # $used is a HASHREF
    print $p-&gt;used('strict')     # true if code includes 'use strict'
</pre>
<p>If called without an argument, returns a reference to a hash of all used modules. Keys are the names of the modules, values are the number of times they were used.</p>
<p>If called with an argument, looks up the value of the argument in the hash and returns the number of times it was found during parsing.</p>
<p>This is the preferred accessor.</p>
<p><i>used_in_eval</i></p>
<p>Same as &quot;used&quot;, except for considering in-eval-context only.</p>
<p><i>used_out_of_eval</i></p>
<p>Same as &quot;used&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>required</i></p>
<p>Same as &quot;used&quot;, except for considering 'require'd modules only.</p>
<p><i>required_in_eval</i></p>
<p>Same as &quot;required&quot;, except for considering in-eval-context only.</p>
<p><i>required_out_of_eval</i></p>
<p>Same as &quot;required&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>noed</i></p>
<p>Same as &quot;used&quot;, except for considering 'no'ed modules only.</p>
<p><i>noed_in_eval</i></p>
<p>Same as &quot;noed&quot;, except for considering in-eval-context only.</p>
<p><i>noed_out_of_eval</i></p>
<p>Same as &quot;noed&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>string</i></p>

<pre>    print $p-&gt;string($seperator)
</pre>
<p>Returns a sorted string of all used modules, joined using the value of $seperator or using a blank space as a default;</p>
<p>Module names are sorted by ascii value (i.e by &quot;sort&quot;)</p>
<p><i>string_in_eval</i></p>
<p>Same as &quot;string&quot;, except for considering in-eval-context only.</p>
<p><i>string_out_of_eval</i></p>
<p>Same as &quot;string&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>array</i></p>

<pre>    my @array = $p-&gt;array;
</pre>
<p>Returns an array of all used modules.</p>
<p><i>array_in_eval</i></p>
<p>Same as &quot;array&quot;, except for considering in-eval-context only.</p>
<p><i>array_out_of_eval</i></p>
<p>Same as &quot;array&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>arrayref</i></p>

<pre>    my $arrayref = $p-&gt;arrayref;
</pre>
<p>Returns a reference to an array of all used modules. Surprise!</p>
<p><i>arrayref_in_eval</i></p>
<p>Same as &quot;array_ref&quot;, except for considering in-eval-context only.</p>
<p><i>arrayref_out_of_eval</i></p>
<p>Same as &quot;array_ref&quot;, except for considering NOT-in-eval-context only.</p>
<p><i>files</i></p>
<p>Returns the number of files parsed by the parser object.</p> <h2>RE-COMPILING THE GRAMMAR</h2>
<p>If - for some reasons - you need to alter the grammar, edit the file <i>grammar</i> and afterwards run:</p>

<pre>  perl -MParse::RecDescent - grammar Module::ExtractUse::Grammar
</pre>
<p>Make sure you're in the right directory, i.e. in <i>.../Module/ExtractUse/</i></p> <h2>EXPORTS</h2>
<p>Nothing.</p> <h2>SEE ALSO</h2>
<p>Parse::RecDescent, Module::Extract::Use, Module::ScanDeps, Module::Info, Module::CPANTS::Analyse, Perl::PrereqScanner, Perl::PrereqScanner::Lite, Perl::PrereqScanner::NotQuiteLite</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Anthony Brummett &lt;https://github.com/brummett&gt; implemented support for &quot;Module::Runtime&quot; and &quot;Class::Load&quot; while participating in the CPAN Pull Request Challenge &lt;http://cpan-prc.org/&gt;</li> <li>Jeremy Mates &lt;https://github.com/thrig&gt; fixed some documentation errors</li> <li>Jonathan Yu provided a nice script, &quot;example/extractuse.pl&quot;</li>
</ul>
<p>If I forgot to mention your contribution, please send an email or open an issue / ticket.</p> <h2>AUTHORS</h2>
<ul> <li>Thomas Klausner &lt;domm@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;kishigaki@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 - 2021 by Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
