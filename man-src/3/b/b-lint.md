---
title: "B::Lint(3)"
name: "b-lint"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-lint/"
description: "B::Lint – Perl lint"
---

<p>B::Lint – Perl lint</p> <h2>SYNOPSIS</h2>
<pre><code>perl -MO=Lint[,OPTIONS] foo.pl</code></pre><h2>DESCRIPTION</h2>
<p>The B::Lint module is equivalent to an extended version of the <b>-w</b> option of <b>perl</b>. It is named after the program <i>lint</i> which carries out a similar process for C programs.</p> <h2>OPTIONS AND LINT CHECKS</h2>
<p>Option words are separated by commas (not whitespace) and follow the usual conventions of compiler backend options. Following any options (indicated by a leading <b>-</b>) come lint check arguments. Each such argument (apart from the special <b>all</b> and <b>none</b> options) is a word representing one possible lint check (turning on that check) or is <b>no-foo</b> (turning off that check). Before processing the check arguments, a standard list of checks is turned on. Later options override earlier ones. Available options are:</p>
<dl> 
<dt><b>magic-diamond</b></dt> 
<dd>Produces a warning whenever the magic &quot;&lt;&gt;&quot; readline is used. Internally it uses perl's two-argument open which itself treats filenames with special characters specially. This could allow interestingly named files to have unexpected effects when reading.  <pre>  % touch 'rm *|'
  % perl -pe 1
    </pre> <p>The above creates a file named &quot;rm *|&quot;. When perl opens it with &quot;&lt;&gt;&quot; it actually executes the shell program &quot;rm *&quot;. This makes &quot;&lt;&gt;&quot; dangerous to use carelessly.</p> </dd> 
<dt><b>context</b></dt> 
<dd>Produces a warning whenever an array is used in an implicit scalar context. For example, both of the lines  <pre>    $foo = length(@bar);
    $foo = @bar;
    </pre> <p>will elicit a warning. Using an explicit <b></b><b>scalar()</b><b></b> silences the warning. For example,</p>  <pre>    $foo = scalar(@bar);
    </pre> </dd> 
<dt><b>implicit-read</b> and <b>implicit-write</b></dt> 
<dd>These options produce a warning whenever an operation implicitly reads or (respectively) writes to one of Perl's special variables. For example, <b>implicit-read</b> will warn about these:  <pre>    /foo/;
    </pre> <p>and <b>implicit-write</b> will warn about these:</p>  <pre>    s/foo/bar/;
    </pre> <p>Both <b>implicit-read</b> and <b>implicit-write</b> warn about this:</p>  <pre>    for (@a) { ... }
    </pre> </dd> 
<dt><b>bare-subs</b></dt> 
<dd>This option warns whenever a bareword is implicitly quoted, but is also the name of a subroutine in the current package. Typical mistakes that it will trap are:  <pre>    use constant foo =&gt; 'bar';
    @a = ( foo =&gt; 1 );
    $b{foo} = 2;
    </pre> <p>Neither of these will do what a naive user would expect.</p> <p>Notice: Perl 5.22.0 does not report &quot;foo&quot; in $b{foo} as BARE token anymore. Therefore B::Lint test is not reliable here. See CPAN RT#101115 &lt;https://rt.cpan.org/Public/Bug/Display.html?id=101115&gt;.</p> </dd> 
<dt><b>dollar-underscore</b></dt> 
<dd>This option warns whenever $_ is used either explicitly anywhere or as the implicit argument of a <b>print</b> statement.</dd> 
<dt><b>private-names</b></dt> 
<dd>This option warns on each use of any variable, subroutine or method name that lives in a non-current package but begins with an underscore (&quot;_&quot;). Warnings aren't issued for the special case of the single character name &quot;_&quot; by itself (e.g. $_ and @_).</dd> 
<dt><b>undefined-subs</b></dt> 
<dd>This option warns whenever an undefined subroutine is invoked. This option will only catch explicitly invoked subroutines such as &quot;foo()&quot; and not indirect invocations such as &quot;&amp;$subref()&quot; or &quot;$obj-&gt;meth()&quot;. Note that some programs or modules delay definition of subs until runtime by means of the AUTOLOAD mechanism.</dd> 
<dt><b>regexp-variables</b></dt> 
<dd>This option warns whenever one of the regexp variables &quot;$`&quot;, $&amp; or &quot;$'&quot; is used. Any occurrence of any of these variables in your program can slow your whole program down. See perlre for details.</dd> 
<dt><b>all</b></dt> 
<dd>Turn all warnings on.</dd> 
<dt><b>none</b></dt> 
<dd>Turn all warnings off.</dd>
</dl> <h2>NON LINT-CHECK OPTIONS</h2>
<dl> 
<dt><b>-u Package</b></dt> 
<dd>Normally, Lint only checks the main code of the program together with all subs defined in package main. The <b>-u</b> option lets you include other package names whose subs are then checked by Lint.</dd>
</dl> <h2>EXTENDING LINT</h2>
<p>Lint can be extended by with plugins. Lint uses Module::Pluggable to find available plugins. Plugins are expected but not required to inform Lint of which checks they are adding.</p>
<p>The &quot;B::Lint-&gt;register_plugin( MyPlugin =&gt; \@new_checks )&quot; method adds the list of @new_checks to the list of valid checks. If your module wasn't loaded by Module::Pluggable then your class name is added to the list of plugins.</p>
<p>You must create a &quot;match( \%checks )&quot; method in your plugin class or one of its parents. It will be called on every op as a regular method call with a hash ref of checks as its parameter.</p>
<p>The class methods &quot;B::Lint-&gt;file&quot; and &quot;B::Lint-&gt;line&quot; contain the current filename and line number.</p>

<pre>  package Sample;
  use B::Lint;
  B::Lint-&gt;register_plugin( Sample =&gt; [ 'good_taste' ] );
  
  sub match {
      my ( $op, $checks_href ) = shift @_;
      if ( $checks_href-&gt;{good_taste} ) {
          ...
      }
  }
</pre> <h2>TODO</h2>
<dl> 
<dt>while(&lt;FH&gt;) stomps $_</dt> 
 
<dt>strict oo</dt> 
 
<dt>unchecked system calls</dt> 
 
<dt>more tests, validate against older perls</dt> 

</dl> <h2>BUGS</h2>
<p>This is only a very preliminary version.</p> <h2>AUTHOR</h2>
<p>Malcolm Beattie, mbeattie@sable.ox.ac.uk.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Sebastien Aperghis-Tramoni - bug fixes</p>
