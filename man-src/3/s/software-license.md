---
title: "Software::License(3)"
name: "software-license"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-license/"
description: "Software::License – packages that provide templated software licenses"
---

<p>Software::License – packages that provide templated software licenses</p> <h2>VERSION</h2>
<p>version 0.104007</p> <h2>SYNOPSIS</h2>
<pre><code>  my $license = Software::License::Discordian-&gt;new({
    holder =&gt; 'Ricardo Signes',
  });
  print $output_fh $license-&gt;fulltext;</code></pre><h2>PERL VERSION</h2>
<p>This module is part of CPAN toolchain, or is treated as such. As such, it follows the agreement of the Perl Toolchain Gang to require no newer version of perl than one released in the last ten years. This version may change by agreement of the Toolchain Gang, but for now is governed by the Lancaster Consensus &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/lancaster-consensus.md&gt; of 2013 and the Lyon Amendment of 2023 (described at the linked-to document).</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $license = $subclass-&gt;new(\%arg);
</pre>
<p>This method returns a new license object for the given license class. Valid arguments are:</p>
<dl> 
<dt>holder</dt> 
<dd>the holder of the copyright; required</dd> 
<dt>year</dt> 
<dd>the year of copyright; defaults to current year</dd> 
<dt>program</dt> 
<dd>the name of software for use in the middle of a sentence</dd> 
<dt>Program</dt> 
<dd>the name of software for use in the beginning of a sentence</dd>
</dl>
<p>&quot;program&quot; and &quot;Program&quot; arguments may be specified both, either one or none. Each argument, if not specified, is defaulted to another one, or to properly capitalized &quot;this program&quot;, if both arguments are omitted.</p> <h3>year</h3> <h3>holder</h3>
<p>These methods are attribute readers.</p> <h3>program</h3>
<p>Name of software for using in the middle of a sentence.</p>
<p>The method returns value of &quot;program&quot; constructor argument (if it evaluates as true, i. e. defined, non-empty, non-zero), or value of &quot;Program&quot; constructor argument (if it is true), or &quot;this program&quot; as the last resort.</p> <h3>Program</h3>
<p>Name of software for using in the middle of a sentence.</p>
<p>The method returns value of &quot;Program&quot; constructor argument (if it is true), or value of &quot;program&quot; constructor argument (if it is true), or &quot;This program&quot; as the last resort.</p> <h3>name</h3>
<p>This method returns the name of the license, suitable for shoving in the middle of a sentence, generally with a leading capitalized &quot;The.&quot;</p> <h3>url</h3>
<p>This method returns the URL at which a canonical text of the license can be found, if one is available. If possible, this will point at plain text, but it may point to an HTML resource.</p> <h3>notice</h3>
<p>This method returns a snippet of text, usually a few lines, indicating the copyright holder and year of copyright, as well as an indication of the license under which the software is distributed.</p> <h3>license</h3>
<p>This method returns the full text of the license.</p> <h3>fulltext</h3>
<p>This method returns the complete text of the license, preceded by the copyright notice.</p> <h3>version</h3>
<p>This method returns the version of the license. If the license is not versioned, this method will return false.</p> <h3>meta_name</h3>
<p>This method returns the string that should be used for this license in the CPAN META.yml file, according to the CPAN Meta spec v1, or undef if there is no known string to use.</p>
<p>This method may also be invoked as &quot;meta_yml_name&quot; for legacy reasons.</p> <h3>meta2_name</h3>
<p>This method returns the string that should be used for this license in the CPAN META.json or META.yml file, according to the CPAN Meta spec v2, or undef if there is no known string to use. If this method does not exist, and &quot;meta_name&quot; returns open_source, restricted, unrestricted, or unknown, that value will be used.</p> <h3>spdx_expression</h3>
<p>This method should return the string with the spdx identifier as indicated by &lt;https://spdx.org/licenses/&gt;</p> <h2>LOOKING UP LICENSE CLASSES</h2>
<p>If you have an entry in a <i>META.yml</i> or <i>META.json</i> file, or similar metadata, and want to look up the Software::License class to use, there are useful tools in Software::LicenseUtils.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>register licenses with aliases to allow $registry-&gt;get('gpl', 2);</dd>
</dl> <h2>SEE ALSO</h2>
<p>The specific license:</p>
<ul> <li>Software::License::AGPL_3</li> <li>Software::License::Apache_1_1</li> <li>Software::License::Apache_2_0</li> <li>Software::License::Artistic_1_0</li> <li>Software::License::Artistic_1_0_Perl</li> <li>Software::License::Artistic_2_0</li> <li>Software::License::BSD</li> <li>Software::License::CC0_1_0</li> <li>Software::License::Custom</li> <li>Software::License::EUPL_1_1</li> <li>Software::License::EUPL_1_2</li> <li>Software::License::FreeBSD</li> <li>Software::License::GFDL_1_2</li> <li>Software::License::GFDL_1_3</li> <li>Software::License::GPL_1</li> <li>Software::License::GPL_2</li> <li>Software::License::GPL_3</li> <li>Software::License::LGPL_2_1</li> <li>Software::License::LGPL_3_0</li> <li>Software::License::MIT</li> <li>Software::License::Mozilla_1_0</li> <li>Software::License::Mozilla_1_1</li> <li>Software::License::Mozilla_2_0</li> <li>Software::License::None</li> <li>Software::License::OpenSSL</li> <li>Software::License::Perl_5</li> <li>Software::License::PostgreSQL</li> <li>Software::License::QPL_1_0</li> <li>Software::License::SSLeay</li> <li>Software::License::Sun</li> <li>Software::License::Zlib</li>
</ul>
<p>Extra licenses are maintained on CPAN in separate modules.</p>
<p>The App::Software::License module comes with a script software-license &lt;https://metacpan.org/pod/distribution/App-Software-License/script/software-license&gt;, which provides a command-line interface to Software::License.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Kapranoff &lt;kappa@yandex.ru&gt;</li> <li>Andrew Grangaard &lt;granny-github@ofb.net&gt;</li> <li>Axel Beckert &lt;abe@deuxchevaux.org&gt;</li> <li>Bernardo Rechea &lt;brbpub@gmail.com&gt;</li> <li>Bernhard Amann &lt;bernhard@icsi.berkeley.edu&gt;</li> <li>bowtie &lt;bowtie@cpan.org&gt;</li> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Brian Phillips &lt;bphillips@digitalriver.com&gt;</li> <li>Craig Scrivner &lt;scrivner@geology.cwu.edu&gt;</li> <li>Curtis Brandt &lt;curtis@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Dominique Dumont &lt;dod@debian.org&gt;</li> <li>Dylan William Hardison &lt;dylan@hardison.net&gt;</li> <li>Flavio Poletti &lt;flavio@polettix.it&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Justin Baker &lt;me@jbaker.dev&gt;</li> <li>jvolkening &lt;jdv@base2bio.com&gt;</li> <li>Kang-min Liu &lt;gugod@gugod.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>Kivanc Yazan &lt;kivancyazan@gmail.com&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>magnolia &lt;magnolia.k@me.com&gt;</li> <li>Marcel Telka &lt;marcel@telka.sk&gt;</li> <li>mikegrb &lt;mgreb@linode.com&gt;</li> <li>Neil Bowers &lt;neil@bowers.com&gt;</li> <li>Nicolas Rochelemagne &lt;rochelemagne@cpanel.net&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Pablo Rodríguez González &lt;pablo.rodriguez.gonzalez@gmail.com&gt;</li> <li>Petr Písař &lt;ppisar@redhat.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Shlomi Fish &lt;shlomif@iglu.org.il&gt;</li> <li>srchulo &lt;violapiratejunky@gmail.com&gt;</li> <li>Syohei YOSHIDA &lt;syohex@gmail.com&gt;</li> <li>Tomasz Konojacki &lt;me@xenu.pl&gt;</li> <li>Van de Bugger &lt;van.de.bugger@gmail.com&gt;</li> <li>Wesley Schwengle &lt;wesley@schwengle.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
