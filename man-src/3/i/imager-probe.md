---
title: "Imager::Probe(3)"
name: "imager-probe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-probe/"
description: "Imager::Probe – hot needle of inquiry for libraries"
---

<p>Imager::Probe – hot needle of inquiry for libraries</p> <h2>SYNOPSIS</h2>
<pre><code>  require Imager::Probe;
  my %probe = 
    (
     # short name of what we're looking for (displayed to user)
     name =&gt; "FOO",
     # pkg-config lookup
     pkg =&gt; [ qw/name1 name2 name3/ ],
     # perl subs that probe for the library
     code =&gt; [ \&amp;foo_probe1, \&amp;foo_probe2 ],
     # or just: code =&gt; \&amp;foo_probe,
     inccheck =&gt; sub { ... },
     libcheck =&gt; sub { ... },
     # search for this library if libcheck not supplied
     libbase =&gt; "foo",
     # library link time options, uses libbase to build options otherwise
     libopts =&gt; "-lfoo",
     # C code to check the library is sane
     testcode =&gt; "...",
     # header files needed
     testcodeheaders =&gt; [ "stdio.h", "foo.h" ],
    );
  my $result = Imager::Probe-&gt;probe(\%probe)
    or print "Foo library not found: ",Imager::Probe-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Does the probes that were hidden in Imager's <i>Makefile.PL</i>, pulled out so the file format libraries can be externalized.</p>
<p>The return value is either nothing if the probe fails, or a hash containing:</p>
<ul> <li>&quot;INC&quot; - &quot;-I&quot; and other C options</li> <li>&quot;LIBS&quot; - &quot;-L&quot;, &quot;-l&quot; and other link-time options</li> <li>&quot;DEFINE&quot; - &quot;-D&quot; options, if any.</li>
</ul>
<p>The possible values for the hash supplied to the <b>probe()</b> method are:</p>
<ul> <li>&quot;pkg&quot; - an array of <i>pkg-config</i> names to probe for. If the <i>pkg-config</i> checks pass, &quot;inccheck&quot; and &quot;libcheck&quot; aren't used.</li> <li>&quot;inccheck&quot; - a code reference that checks if the supplied include directory contains the required header files.</li> <li>&quot;libcheck&quot; - a code reference that checks if the supplied library directory contains the required library files. Note: the <i>Makefile.PL</i> version of this was supplied all of the library file names instead. &quot;libcheck&quot; can also be an arrayref of library check code references, all of which must find a match for the library to be considered &quot;found&quot;.</li> <li>&quot;libbase&quot; - if &quot;inccheck&quot; is supplied, but &quot;libcheck&quot; isn't, then a &quot;libcheck&quot; that checks for &quot;lib&quot;<i>libbase</i><i>$Config</i><i>{_a}</i> and &quot;lib&quot;<i>libbase</i>.<i></i><i>$Config</i><i>{so}</i> is created. If &quot;libopts&quot; isn't supplied then that can be synthesized as &quot;-l<i>libbase</i>&quot;. &quot;libbase&quot; can also be an arrayref of library base names to search for, in which case all of the libraries mentioned must be found for the probe to succeed.</li> <li>&quot;libopts&quot; - if the libraries are found via &quot;inccheck&quot;/&quot;libcheck&quot;, these are the &quot;-l&quot; options to supply during the link phase.</li> <li>&quot;code&quot; - a code reference to perform custom checks. Returns the probe result directly. Can also be an array ref of functions to call.</li> <li>&quot;testcode&quot; - test C code that is run with Devel::CheckLib. You also need to set &quot;testcodeheaders&quot;.</li> <li>&quot;testcodeprologue&quot; - C code to insert between the headers and the main function.</li> <li>&quot;incpath&quot; - $Config{path_sep} separated list of header file directories to check, or a reference to an array of such.</li> <li>&quot;libpath&quot; - $Config{path_sep} separated list of library file directories to check, or a reference to an array of such.</li> <li>&quot;alternatives&quot; - an optional array reference of alternate configurations (as hash references) to test if the primary configuration isn't successful. Each alternative should include an &quot;altname&quot; key describing the alternative. Any key not mentioned in an alternative defaults to the value from the main configuration.</li>
</ul> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
