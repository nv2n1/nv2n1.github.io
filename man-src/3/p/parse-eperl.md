---
title: "Parse::ePerl(3)"
name: "parse-eperl"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-eperl/"
description: "Parse::ePerl – Perl interface to the ePerl parser"
---

<p>Parse::ePerl – Perl interface to the ePerl parser</p> <h2>SYNOPSIS</h2>
<pre><code>  use Parse::ePerl;
  $rc = Parse::ePerl::Preprocess($p);
  $rc = Parse::ePerl::Translate($p);
  $rc = Parse::ePerl::Precompile($p);
  $rc = Parse::ePerl::Evaluate($p);
  $rc = Parse::ePerl::Expand($p);</code></pre><h2>DESCRIPTION</h2>
<p>Parse::ePerl is the Perl 5 interface package to the functionality of the ePerl parser (see <b>eperl</b>(1) for more details about the stand-alone program). It directly uses the parser code from ePerl to translate a sprinkled script into a plain Perl script and additionally provides functions to precompile such scripts into P-code and evaluate those scripts to a buffer.</p>
<p>All functions are parameterized via a hash reference $p which provide the necessary parameters. The result is a return code $rc which indicates success (1) or failure (0).</p> <h3><b>PREPROCESSOR: </b><b>$rc</b><b> = Parse::ePerl::Preprocess($p)</b></h3>
<p>This is the ePerl preprocessor which expands &quot;#include&quot; directives. See <b>eperl</b>(1) for more details.</p>
<p>Possible parameters for $p:</p>
<dl> 
<dt><i>Script</i></dt> 
<dd>Scalar holding the input script in source format.</dd> 
<dt><i>Result</i></dt> 
<dd>Reference to scalar receiving the resulting script in sprinkled ePerl format.</dd> 
<dt><i>BeginDelimiter</i></dt> 
<dd>Scalar specifying the begin delimiter. Default is &quot;&lt;:&quot;.</dd> 
<dt><i>EndDelimiter</i></dt> 
<dd>Scalar specifying the end delimiter. Default is &quot;:&gt;&quot;.</dd> 
<dt><i>INC</i></dt> 
<dd>A reference to a list specifying include directories. Default is &quot;\@INC&quot;.</dd>
</dl> <h3><b>TRANSLATION: </b><b>$rc</b><b> = Parse::ePerl::Translate($p)</b></h3>
<p>This is the actual ePerl parser, i.e. this function converts a sprinkled ePerl-style script (provided in &quot;$p-&quot;{Script}&gt; as a scalar) to a plain Perl script. The resulting script is stored into a buffer provided via a scalar reference in &quot;$p-&quot;{Result}&gt;. The translation is directly done by the original C function <b>Bristled2Plain()</b> from ePerl, so the resulting script is exactly the same as with the stand-alone program <i>eperl</i>.</p>
<p>Possible parameters for $p:</p>
<dl> 
<dt><i>Script</i></dt> 
<dd>Scalar holding the input script in sprinkled format.</dd> 
<dt><i>Result</i></dt> 
<dd>Reference to scalar receiving the resulting script in plain Perl format.</dd> 
<dt><i>BeginDelimiter</i></dt> 
<dd>Scalar specifying the begin delimiter. Default is &quot;&lt;:&quot;.</dd> 
<dt><i>EndDelimiter</i></dt> 
<dd>Scalar specifying the end delimiter. Default is &quot;:&gt;&quot;.</dd> 
<dt><i>CaseDelimiters</i></dt> 
<dd>Boolean flag indicating if the delimiters are case-sensitive (1=default) or case-insensitive (0).</dd>
</dl>
<p>Example: The following code</p>

<pre>  $script = &lt;&lt;'EOT';
  foo
  &lt;: print &quot;bar&quot;; :&gt;
  quux
  EOT
  Parse::ePerl::Translate({
      Script =&gt; $script,
      Result =&gt; \$script,
  });
</pre>
<p>translates the script in $script to the following plain Perl format:</p>

<pre>  print &quot;foo\n&quot;;
  print &quot;bar&quot;; print &quot;\n&quot;;
  print &quot;quux\n&quot;;
</pre> <h3><b>COMPILATION: </b><b>$rc</b><b> = Parse::ePerl::Precompile($p);</b></h3>
<p>This is an optional step between translation and evaluation where the plain Perl script is compiled from ASCII representation to P-code (the internal Perl bytecode). This step is used in rare cases only, for instance from within for caching purposes.</p>
<p>Possible parameters for $p:</p>
<dl> 
<dt><i>Script</i></dt> 
<dd>Scalar holding the input script in plain Perl format, usually the result from a previous <b>Parse::ePerl::Translate</b>(3) call.</dd> 
<dt><i>Result</i></dt> 
<dd>Reference to scalar receiving the resulting code reference. This code can be later directly used via the &amp;$var construct or given to the <b>Parse::ePerl::Evaluate</b>(3) function.</dd> 
<dt><i>Error</i></dt> 
<dd>Reference to scalar receiving possible error messages from the compilation (e.g. syntax errors).</dd> 
<dt><i>Cwd</i></dt> 
<dd>Directory to switch to while precompiling the script.</dd> 
<dt><i>Name</i></dt> 
<dd>Name of the script for informal references inside error messages.</dd>
</dl>
<p>Example: The following code</p>

<pre>  Parse::ePerl::Precompile({
      Script =&gt; $script,
      Result =&gt; \$script,
  });
</pre>
<p>translates the plain Perl code (see above) in $script to a code reference and stores the reference again in $script. The code later can be either directly used via &amp;$script instead of eval($script) or passed to the <b>Parse::ePerl::Evaluate</b>(3) function.</p> <h3><b>EVALUATION: </b><b>$rc</b><b> = Parse::ePerl::Evaluate($p);</b></h3>
<p>Beside <b>Parse::ePerl::Translate</b>(3) this is the second main function of this package. It is intended to evaluate the result of <b>Parse::ePerl::Translate</b>(3) in a ePerl-like environment, i.e. this function tries to emulate the runtime environment and behavior of the program <i>eperl</i>. This actually means that it changes the current working directory and evaluates the script while capturing data generated on STDOUT/STDERR.</p>
<p>Possible parameters for $p:</p>
<dl> 
<dt><i>Script</i></dt> 
<dd>Scalar (standard case) or reference to scalar (compiled case) holding the input script in plain Perl format or P-code, usually the result from a previous <b>Parse::ePerl::Translate</b>(3) or <b>Parse::ePerl::Precompile</b>(3) call.</dd> 
<dt><i>Result</i></dt> 
<dd>Reference to scalar receiving the resulting code reference.</dd> 
<dt><i>Error</i></dt> 
<dd>Reference to scalar receiving possible error messages from the evaluation (e.g. runtime errors).</dd> 
<dt><i>ENV</i></dt> 
<dd>Hash containing the environment for %ENV which should be used while evaluating the script.</dd> 
<dt><i>Cwd</i></dt> 
<dd>Directory to switch to while evaluating the script.</dd> 
<dt><i>Name</i></dt> 
<dd>Name of the script for informal references inside error messages.</dd>
</dl>
<p>Example: The following code</p>

<pre>  $script = &lt;&lt;'EOT';
  print &quot;foo\n&quot;;
  print &quot;bar&quot;; print &quot;\n&quot;;
  print &quot;quux\n&quot;;
  EOT
  Parse::ePerl::Evaluate({
      Script =&gt; $script,
      Result =&gt; \$script,
  });
</pre>
<p>translates the script in $script to the following plain data:</p>

<pre>  foo
  bar
  quux
</pre> <h3><b>ONE-STEP EXPANSION: </b><b>$rc</b><b> = Parse::ePerl::Expand($p);</b></h3>
<p>This function just combines, <b>Parse::ePerl::Translate</b>(3) and <b>Parse::ePerl::Evaluate</b>(3) into one step. The parameters in $p are the union of the possible parameters for both functions. This is intended as a high-level interface for Parse::ePerl.</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre> <h2>SEE ALSO</h2>
<p><b>eperl</b>(1)</p>
<p>Web-References:</p>

<pre>  Perl:  perl(1),  http://www.perl.com/
  ePerl: eperl(1), http://www.engelschall.com/sw/eperl/
</pre>
