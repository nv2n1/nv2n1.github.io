---
title: "Perl::PrereqScanner(3)"
name: "perl-prereqscanner"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner/"
description: "Perl::PrereqScanner – a tool to scan your Perl code for its prerequisites"
---

<p>Perl::PrereqScanner – a tool to scan your Perl code for its prerequisites</p> <h2>VERSION</h2>
<p>version 1.100</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perl::PrereqScanner;
  my $scanner = Perl::PrereqScanner-&gt;new;
  my $prereqs = $scanner-&gt;scan_ppi_document( $ppi_doc );
  my $prereqs = $scanner-&gt;scan_file( $file_path );
  my $prereqs = $scanner-&gt;scan_string( $perl_code );
  my $prereqs = $scanner-&gt;scan_module( $module_name );</code></pre><h2>DESCRIPTION</h2>
<p>The scanner will extract loosely your distribution prerequisites from your files.</p>
<p>The extraction may not be perfect but tries to do its best. It will currently find the following prereqs:</p>
<ul> <li>plain lines beginning with &quot;use&quot; or &quot;require&quot; in your perl modules and scripts, including minimum perl version</li> <li>regular inheritance declared with the &quot;base&quot; and &quot;parent&quot; pragmata</li> <li>Moose inheritance declared with the &quot;extends&quot; keyword</li> <li>Moose roles included with the &quot;with&quot; keyword</li> <li>OO namespace aliasing using the &quot;aliased&quot; module</li>
</ul> <h3>Scanner Plugins</h3>
<p>Perl::PrereqScanner works by running a series of scanners over a PPI::Document representing the code to scan. By default the &quot;Perl5&quot;, &quot;Moose&quot;, &quot;TestMore&quot;, &quot;POE&quot;, and &quot;Aliased&quot; scanners are run. You can supply your own scanners when constructing your PrereqScanner:</p>

<pre>  # Us only the Perl5 scanner:
  my $scanner = Perl::PrereqScanner-&gt;new({ scanners =&gt; [ qw(Perl5) ] });
  # Use any stock scanners, plus Example:
  my $scanner = Perl::PrereqScanner-&gt;new({ extra_scanners =&gt; [ qw(Example) ] });
</pre> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>scan_string</h3>
<pre>  my $prereqs = $scanner-&gt;scan_string( $perl_code );
</pre>
<p>Given a string containing Perl source code, this method returns a CPAN::Meta::Requirements object describing the modules it requires.</p>
<p>This method will throw an exception if PPI fails to parse the code.</p>
<p><b>Warning!</b> It isn't entirely clear whether PPI prefers to receive strings as octet strings or character strings. For now, my advice is to pass octet strings.</p> <h3>scan_file</h3>
<pre>  my $prereqs = $scanner-&gt;scan_file( $path );
</pre>
<p>Given a file path to a Perl document, this method returns a CPAN::Meta::Requirements object describing the modules it requires.</p>
<p>This method will throw an exception if PPI fails to parse the code.</p> <h3>scan_ppi_document</h3>
<pre>  my $prereqs = $scanner-&gt;scan_ppi_document( $ppi_doc );
</pre>
<p>Given a PPI::Document, this method returns a CPAN::Meta::Requirements object describing the modules it requires.</p> <h3>scan_module</h3>
<pre>  my $prereqs = $scanner-&gt;scan_module( $module_name );
</pre>
<p>Given the name of a module, eg 'PPI::Document', this method returns a CPAN::Meta::Requirements object describing the modules it requires.</p> <h2>SEE ALSO</h2>
<p>scan-perl-prereqs, in this distribution, is a command-line interface to the scanner</p> <h2>AUTHORS</h2>
<ul> <li>Jerome Quelin</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>bowtie &lt;bowtie@cpan.org&gt;</li> <li>celogeek &lt;me@celogeek.com&gt;</li> <li>Christopher J. Madsen &lt;perl@cjmweb.net&gt;</li> <li>Dan Book &lt;grinnz@grinnz.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ed J &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Jakob Voss &lt;voss@gbv.de&gt;</li> <li>Jérôme Quelin &lt;jquelin@gmail.com&gt;</li> <li>John SJ Anderson &lt;genehack@genehack.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Mark Gardner &lt;gardnerm@gsicommerce.com&gt;</li> <li>Neil Bowers &lt;neil@bowers.com&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Tina Mueller &lt;tinita@cpan.org&gt;</li> <li>Vyacheslav Matjukhin &lt;mmcleric@yandex-team.ru&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
