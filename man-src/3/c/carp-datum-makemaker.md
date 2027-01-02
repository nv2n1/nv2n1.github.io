---
title: "Carp::Datum::MakeMaker(3)"
name: "carp-datum-makemaker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-datum-makemaker/"
description: "Carp::Datum::MakeMaker – Offer to strip Carp::Datum calls statically"
---

<p>Carp::Datum::MakeMaker – Offer to strip Carp::Datum calls statically</p> <h2>SYNOPSIS</h2>
<pre><code> # Put this at the top of the Makefile.PL for your module
 use ExtUtils::MakeMaker;       # you may omit this line
 use Carp::Datum::MakeMaker;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Carp::Datum::MakeMaker&quot; module supersedes the regular <b>WriteMakefile()</b> routine of &quot;ExtUtils::MakeMaker&quot;.</p>
<p>When running the Makefile.PL from a module interactively, the user will be asked whether calls to &quot;Carp::Datum&quot; should be stripped at build time.</p>
<p>By default, or when running non-interactively, most calls to Carp::Datum routines will be removed: the &quot;datum_strip&quot; program will be invoked to filter *.pm files during the build process. This program is a mere wrapper for the <b>datum_strip()</b> routine, defined in &quot;Carp::Datum::Strip&quot;.</p>
<p>The only call that will not be stripped is the <b>DTRACE()</b> call. However, it will be dynamically remapped to a &quot;Log::Agent&quot; call. It cannot be statically remapped because of its baroque interface.</p>
<p>At the top of Makefile.PL, insert</p>

<pre>    use Carp::Datum::MakeMaker;
</pre>
<p>which will take care of loading &quot;ExtUtils::MakeMaker&quot;. Note that it makes sense to refer to this module, since &quot;Carp::Datum&quot; is being used internally, and therefore the user will not be able to install the module if they do not have &quot;Carp::Datum&quot; already installed.</p>
<p>If you wish to be nicer about &quot;Carp::Datum&quot; not being installed, you can say instead:</p>

<pre>    use ExtUtils::MakeMaker;
    eval &quot;use Carp::Datum::MakeMaker;&quot;;
    WriteMakefile(
        'NAME'      =&gt; &quot;Your::module::name&quot;,
        'PREREQ_PM' =&gt; {
            'Carp::Datum'  =&gt; '0.100',
        },
    );
</pre>
<p>It will allow them to run the Makefile.PL, and yet be reminded about the missing &quot;Carp::Datum&quot; module. Chances are they won't be able to go much farther though...</p> <h2>AUTHORS</h2>
<p>Christophe Dehaudt and Raphael Manfredi are the original authors.</p>
<p>Send bug reports, hints, tips, suggestions to Dave Hoover at &lt;squirrel@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b>Carp::Datum::Strip</b>(3), <b>ExtUtils::MakeMaker</b>(3).</p>
