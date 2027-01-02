---
title: "POD2::Base(3)"
name: "pod2-base"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod2-base/"
description: "POD2::Base – Base module for translations of Perl documentation"
---

<p>POD2::Base – Base module for translations of Perl documentation</p> <h2>SYNOPSIS</h2>
<pre><code>    use POD2::Base;
    $pod2 = POD2::Base-&gt;new({ lang =&gt; 'EO' });
    @dirs = $pod2-&gt;pod_dirs;
    $re = $pod2-&gt;search_perlfunc_re;</code></pre><h2>DESCRIPTION</h2>
<p>This module is an abstraction of the code in POD2::IT and POD2::FR. These modules belong to the Italian and the French translation projects of core Perl pods.</p>
<p>Once a translation package had been installed, the translated documentation can be accessed with:</p>

<pre>    $ perldoc POD2::&lt;lang&gt;::&lt;podname&gt;
</pre>
<p>(where &lt;lang&gt; is a language abbreviation like IT, FR, TLH, etc.)</p>
<p>This is guaranteed to work even for older versions of perldoc. It is not very convenient but always works.</p>
<p>To improve the support to read translated docs, the perldoc utility (since version 3.14_01) was updated to find translated PODs via:</p>

<pre>    $ perldoc -L IT &lt;podpage&gt;
    $ perldoc -L FR -f &lt;function&gt;
    $ perldoc -L TH -q &lt;FAQregex&gt;
</pre>
<p>(<i>Note</i>: this support was shipped together with the recently released 5.10.0 version the Perl interpreter.)</p>
<p>The objective of this class is to provide a minimum base to help &quot;perldoc&quot; and authors of translation packages to do their job.</p> <h2>SUBCLASSING</h2>
<p>If you want to write a translation package (and have some customization needs), your work may be diminished if you subclass &quot;Pod::Base&quot;.</p>
<p>For example, a minimum example is provided below:</p>

<pre>    package POD2::TLH; # Klingon
    use POD2::Base;
    our @ISA = qw( POD2::Base );
    sub search_perlfunc_re { # makes 'perldoc -f' work
        return 'Klingon Listing of Perl Functions';
    }
    1;
</pre>
<p>And then</p>

<pre>    $ perldoc -L tlh perlintro
</pre>
<p>will present you the introduction of Perl in Klingon language (provided a <i>POD2/TLH/perlintro.pod</i> file was shipped together with <i>POD2/TLH.pm</i>) and</p>

<pre>    $ perldoc -L tlh -f pack
</pre>
<p>will find you the Klingon documentation of &quot;pack&quot; (if <i>POD2/TLH/perlfunc.pod</i> was made available as well).</p> <h2>METHODS</h2>
<p>This module has been made into a proper class with a very small API.</p>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>    $pod2 = POD2::Base-&gt;new(\%args);
    $pod2 = POD2::ANY-&gt;new();
    </pre> <p>The constructor. An actual call might look like this:</p>  <pre>    $pod2 = POD2::Base-&gt;new({ lang =&gt; 'tlh' });
    </pre> <p>where the supported options are:</p> </dd>
</dl> <ul> <li>&quot;lang&quot; <p>Specifies the language code we're interested in. This is required, but can be extracted from the name of a subclass. Read below.</p> </li> <li>&quot;inc&quot; <p>This is used to override the list of Perl library directories where POD documents are searched (namely, @INC). Most of the time, you don't want to mess with that. It's handy for debugging and testing.</p> <p>It must be an array ref.</p> </li>
</ul> <p>If &quot;POD2::ANY&quot; is a subclass of &quot;POD2::Base&quot;, the inherited constructor will work without arguments pulling 'ANY' from the package name and using it as the intented language code.</p>
<p>Note that use of &quot;inc&quot; in the constructor freezes the list of library dirs searched by the &quot;POD2::Base&quot; instance. If this is not used, the up-to-date @INC is used at each call of &quot;pod_dirs&quot; (so that dynamic changes in the Perl library path are taken into account). That's what we meant with the &quot;Most of the time, you don't want to mess with that&quot; mentioned above.</p> <dl> 
<dt><b>pod_dirs</b></dt> 
<dd> <pre>    @dirs = $pod2-&gt;pod_dirs;
    @dirs = $pod2-&gt;pod_dirs(\%options);
    </pre> <p>Used by &quot;Pod::Perldoc&quot; to find out where to look for translated pods.</p> <p>The &quot;POD2::Base&quot; default behavior is to find <i>POD2/&lt;lang&gt;/</i> directories under the current Perl library directories (@INC) or the list given as argument &quot;inc&quot; in the constructor.</p> <p>The supported options are:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;test&quot; <p>By default, the return of &quot;pod_dirs&quot; do not include POD directories which do not exist (tested with &quot;-d&quot;). If an explicit false value for this option (like &quot;test =&gt; 0&quot;) is given, such test is not done and &quot;pod_dirs&quot; includes all possible candidates <i>POD2/&lt;lang&gt;/</i> under the library directories. (Handy for debugging this module. Not much practical use for anything else.)</p> </dd>
</dl> 
<dl> 
<dt><b>search_perlfunc_re</b></dt> 
<dd> <pre>    $re = $pod2-&gt;search_perlfunc_re;
    </pre> <p>To implement &quot;perldoc -f &lt;function&gt;&quot; the current code of &quot;Pod::Perldoc&quot; uses a hard coded string &quot;Alphabetical Listing of Perl Functions&quot; or the return of this method (in a regexp) to skip the introduction and reach the listing of core functions. Thus a translation package with a corresponding translated <i>perlfunc.pod</i> should define this method to make &quot;perldoc -L &lt;lang&gt; -f &lt;function&gt;&quot; work properly.</p> </dd>
</dl>
<p>There are other methods documented below. However, they will probably be superseded in future versions when more general methods to find and display metadata on translated PODs are designed and implemented.</p>
<dl> 
<dt><b>pod_info</b></dt> 
<dd> <pre>    $hashref = $pod2-&gt;pod_info;
    </pre> <p>Used by &quot;POD2::Base&quot; itself. The return contains some metadata on the translated PODs which is used by the methods &quot;print_pod&quot; and &quot;print_pods&quot;.</p> <p>When subclassing, you <b>should</b> override this with the current information on what POD translations the current package is providing.</p> </dd> 
<dt><b>print_pods</b></dt> 
<dd> <pre>    $pod2-&gt;print_pods;
    </pre> <p>Prints all translated pods and the corresponding Perl version of the original files.</p> </dd> 
<dt><b>print_pod</b></dt> 
<dd> <pre>    $pod2-&gt;print_pod(@pages);
    $pod2-&gt;print_pod(); # uses @ARGV
    </pre> <p>Prints the corresponding Perl version of the original files corresponding to the pods passed as arguments.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>POD2::TLH</h3>
<p>A slightly extended version of &quot;POD2::TLH&quot; goes like this:</p>

<pre>    package POD2::TLH; # Klingon
    use POD2::Base;
    our @ISA = qw( POD2::Base );
    sub search_perlfunc_re {
        return 'Klingon Listing of Perl Functions';
    }
    sub pod_info {
        return { perlintro =&gt; '5.8.8' };
    }
    1;
</pre>
<p>And you may try:</p>

<pre>    use POD2::TLH;
    my $pod2 = 'POD2::TLH';
    $pod2-&gt;print_pods();
    $pod2-&gt;print_pod('pod_foo', 'pod_baz', ...);
</pre> <h3>THE INSTALLED FILES</h3>
<p>If you want to find out which language-specific POD files are installed at your Perl, you could use a code similar to this.</p>

<pre>    use File::Find;
    use POD2::Base;
    my $pod2 = POD2::Base-&gt;new({ lang =&gt; $lang });
    my @files;
    find sub { push @files, $File::Find::name } if -f },
         $pod2-&gt;pod_dirs;
    print &quot;$_\n&quot; for @files;
</pre>
<p>In the &quot;POD2-Base&quot; distribution tarball, a script <i>eg/list.pl</i> is included with an improved version of this code.</p>
<p>The rules of finding POD in <i>.pod</i>, <i>.pm</i> files and others belong to Pod::Perldoc. So &quot;POD2::Base&quot; do not try to repeat them here.</p> <h2>AUTHORS</h2>
<p>Enrico Sorcinelli &lt;bepi at perl.it&gt; (the original POD2::IT code)</p>
<p>Adriano Ferreira &lt;ferreira at cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>POD2::IT, POD2::FR, POD2::LT, POD2::CN, perldoc, perl.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2004-2006 Perl.it / Perl Mongers Italia</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
