---
title: "Module::CPANTS::Analyse(3)"
name: "module-cpants-analyse"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-cpants-analyse/"
description: "Module::CPANTS::Analyse – Generate Kwalitee ratings for a distribution"
---

<p>Module::CPANTS::Analyse – Generate Kwalitee ratings for a distribution</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::CPANTS::Analyse;
    my $analyser = Module::CPANTS::Analyse-&gt;new({
        dist =&gt; 'path/to/Foo-Bar-1.42.tgz',
    });
    $analyser-&gt;run;
    # results are in $analyser-&gt;d;</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p><i>new</i></p>

<pre>  my $analyser = Module::CPANTS::Analyse-&gt;new({dist =&gt; 'path/to/file'});
</pre>
<p>Plain old constructor.</p>
<p><i>unpack</i></p>
<p>Unpack the distribution into a temporary directory.</p>
<p>Returns an error if something went wrong, &quot;undef&quot; if all went well.</p>
<p><i>analyse</i></p>
<p>Run all analysers (defined in &quot;Module::CPANTS::Kwalitee::*&quot; on the dist.</p>
<p><i>calc_kwalitee</i></p>
<p>Check if the dist conforms to the Kwalitee indicators.</p>
<p><i>run</i></p>
<p>Unpacks, analyses, and calculates kwalitee, and returns a resulting stash.</p> <h3>Helper Methods</h3>
<p><i>testdir</i></p>
<p>Returns the path to the unique temp directory.</p>
<p><i>testfile</i></p>
<p>Returns the location of the unextracted tarball.</p>
<p><i>tarball</i></p>
<p>Returns the filename of the tarball.</p>
<p><i>x_opts</i></p>
<p>Returns a hash reference that holds normalized information set in the &quot;x_cpants&quot; custom META field.</p> <h2>WEBSITE</h2>
<p>&lt;https://cpants.cpanauthors.org/&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests, or send any patches, to &quot;bug-module-cpants-analyse at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/NoAuth/ReportBug.html?Queue=Module-CPANTS-Analyse&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>AUTHOR</h2>
<p>Thomas Klausner &lt;https://metacpan.org/author/domm&gt;</p>
<p>Please use the &quot;perl-qa&quot; mailing list for discussing all things CPANTS: &lt;https://lists.perl.org/list/perl-qa.html&gt;</p>
<p>Based on work by Léon Brocard &lt;https://metacpan.org/author/lbrocard&gt; and the original idea proposed by Michael G. Schwern &lt;https://metacpan.org/author/schwern&gt;.</p> <h2>LICENSE</h2>
<p>This code is Copyright © 2003–2006 Thomas Klausner &lt;https://metacpan.org/author/domm&gt;. All rights reserved.</p>
<p>You may use and distribute this module according to the same terms that Perl is distributed under.</p>
