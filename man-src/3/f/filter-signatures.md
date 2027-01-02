---
title: "Filter::signatures(3)"
name: "filter-signatures"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-signatures/"
description: "Filter::signatures – very simplistic signatures for Perl < 5.20"
---

<p>Filter::signatures – very simplistic signatures for Perl &lt; 5.20</p> <h2>SYNOPSIS</h2>
<pre><code>    use Filter::signatures;
    no warnings 'experimental::signatures'; # does not raise an error
    use feature 'signatures'; # this now works on &lt;5.20 as well
    sub hello( $name ) {
        print "Hello $name\n";
    }
    hello("World");
    sub hello2( $name="world" ) {
        print "Hello $name\n";
    }
    hello2(); # Hello world</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a backwards compatibility shim for formal Perl subroutine signatures that were introduced to the Perl core with Perl 5.20.</p> <h2>CAVEATS</h2>
<p>The technique used is a very simplistic transform to allow for using very simplistic named formal arguments in subroutine declarations. This module does not implement warning if more or fewer parameters than expected are passed in.</p>
<p>The module also implements default values for unnamed parameters by splitting the formal parameters on &quot;/,/&quot; and assigning the values if @_ contains fewer elements than expected. Function calls as default values may work by accident. Commas within default values happen to work due to the design of Filter::Simple, which removes them for the application of this filter.</p> <h3>Syntax peculiarities</h3>
<p>Note that this module inherits all the bugs of Filter::Simple and potentially adds some of its own.</p>
<p><i>Slashes</i></p>
<p>Most notable is that Filter::Simple sometimes will misinterpret the division operator &quot;/&quot; as a leading character to starting a regex match:</p>

<pre>    my $wait_time = $needed / $supply;
</pre>
<p>This will manifest itself through syntax errors appearing where everything seems in order. The hotfix is to add a comment to the code that &quot;closes&quot; the misinterpreted regular expression:</p>

<pre>    my $wait_time = $needed / $supply; # / for Filter::Simple
</pre>
<p>A better hotfix is to upgrade to Perl 5.20 or higher and use the native signatures support there. No other code change is needed, as this module will disable its functionality when it is run on a Perl supporting signatures.</p>
<p><i>Size operator interpreted as replacement</i></p>
<p>Filter::Simple sometimes will misinterpret the file size operator on the default filehandle &quot;-s _&quot; as the start of a replacement</p>

<pre>    my $filesize = -s _;
</pre>
<p># Misinterpreted as</p>

<pre>    my $filesize = -(s _;..._g);
</pre>
<p>This will manifest itself through syntax errors appearing where everything seems in order. The hotfix is to indicate that &quot;&lt;_&quot;&gt; is a filehandle by prefixing it with &quot;&lt;*&quot;&gt;:</p>

<pre>    my $filesize = -s *_;
</pre>
<p>A better hotfix is to upgrade to Perl 5.20 or higher and use the native signatures support there. No other code change is needed, as this module will disable its functionality when it is run on a Perl supporting signatures.</p> <h3>Parentheses in default expressisons</h3>
<p>Ancient versions of Perl before version 5.10 do not have recursive regular expressions. These will not be able to properly handle statements such as</p>

<pre>    sub foo ($timestamp = time()) {
    }
</pre>
<p>The hotfix is to rewrite these function signatures to not use parentheses. The better approach is to upgrade to Perl 5.20 or higher.</p> <h3>Regular expression matches in default expressions</h3>
<p>To keep the argument parser simple, the parsing of regular expressions has been omitted. For Perl below 5.10, you cannot use regular expressions as default expressions. For higher Perl versions, this means that parentheses, curly braces and commas need to be explicitly escaped with a backslash when used as default expressions:</p>

<pre>    sub foo( $x = /,/ ) { # WRONG!
    sub foo( $x = /\,/ ) { # GOOD!
    sub foo( $x = /[(]/ ) { # WRONG!
    sub foo( $x = /[\(]/ ) { # GOOD!
</pre>
<p>The hotfix is to rewrite these default expressions with explicitly quoted commas, parentheses and curly braces. The better approach is to upgrade to Perl 5.20 or higher.</p> <h3>Subroutine attributes</h3>
<p>Subroutine attributes are currently not supported at all.</p> <h3>Line Numbers</h3>
<p>Due to a peculiarity of how Filter::Simple treats here documents in some versions, line numbers may get out of sync if you use here documents.</p>
<p>If you spread your formal signatures across multiple lines, the line numbers may also go out of sync with the original document.</p> <h3>&quot;eval&quot;</h3>
<p>Filter::Simple does not trigger when using code such as</p>

<pre>  eval &lt;&lt;'PERL';
      use Filter::signatures;
      use feature 'signatures';
      sub foo (...) {
      }
  PERL
</pre>
<p>So, creating subroutines with signatures from strings won't work with this module. The workaround is to upgrade to Perl 5.20 or higher.</p> <h3>Deparsing</h3>
<p>The generated code does not deparse identically to the code generated on a Perl with native support for signatures.</p> <h2>ENVIRONMENT</h2>
<p>If you want to force the use of this module even under versions of Perl that have native support for signatures, set $ENV{FORCE_FILTER_SIGNATURES} to a true value before the module is imported.</p> <h2>USAGE WITHOUT SOURCE CODE MODIFICATION</h2>
<p>If you have a source file that was written for use with signatures and you cannot modify that source file, you can run it as follows:</p>

<pre>  perl -Mlib=some/directory -MFilter::signatures=global myscript.pl
</pre>
<p>This is intended as a quick-fix solution and is not very robust. If your script modifies @INC, the filtering may not get a chance to modify the source code of the loaded module.</p>
<p>This currently does not play well with (other) hooks in @INC as it only handles hooks that return a filehandle. Implementations for the rest are welcome.</p> <h2>SEE ALSO</h2>
<p>&quot;Signatures&quot; in perlsub</p>
<p>App::sigfix, which transforms your source code directly between the different notations without employing a source filter</p>
<p>signatures - a module that doesn't use a source filter but optree modification instead</p>
<p>Sub::Signatures - uses signatures to dispatch to different subroutines based on which subroutine matches the signature</p>
<p>Method::Signatures - this module implements subroutine signatures closer to Perl 6, but requires PPI and Devel::Declare</p>
<p>Function::Parameters - adds two new keywords for declaring subroutines and parses their signatures. It supports more features than core Perl, closer to Perl 6, but requires a C compiler and Perl 5.14+.</p> <h2>REPOSITORY</h2>
<p>The public repository of this module is &lt;http://github.com/Corion/filter-signatures&gt;.</p> <h2>SUPPORT</h2>
<p>The public support forum of this module is &lt;https://perlmonks.org/&gt;.</p> <h2>BUG TRACKER</h2>
<p>Please report bugs in this module via the RT CPAN bug queue at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Filter-signatures&gt; or via mail to filter-signatures-Bugs@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Max Maischein &quot;corion@cpan.org&quot;</p> <h2>COPYRIGHT (c)</h2>
<p>Copyright 2015-2023 by Max Maischein &quot;corion@cpan.org&quot;.</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
