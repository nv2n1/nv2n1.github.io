---
title: "Dist::Zilla(3)"
name: "dist-zilla"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla/"
description: "Dist::Zilla – distribution builder; installer not included!"
---

<p>Dist::Zilla – distribution builder; installer not included!</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>Dist::Zilla builds distributions of code to be uploaded to the CPAN. In this respect, it is like ExtUtils::MakeMaker, Module::Build, or Module::Install. Unlike those tools, however, it is not also a system for installing code that has been downloaded from the CPAN. Since it's only run by authors, and is meant to be run on a repository checkout rather than on published, released code, it can do much more than those tools, and is free to make much more ludicrous demands in terms of prerequisites.</p>
<p>If you have access to the web, you can learn more and find an interactive tutorial at <b>dzil.org &lt;https://dzil.org/&gt;</b>. If not, try Dist::Zilla::Tutorial.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The name attribute (which is required) gives the name of the distribution to be built. This is usually the name of the distribution's main module, with the double colons (&quot;::&quot;) replaced with dashes. For example: &quot;Dist-Zilla&quot;.</p> <h3>version</h3>
<p>This is the version of the distribution to be created.</p> <h3>release_status</h3>
<p>This attribute sets the release status to one of the CPAN::META::Spec &lt;https://metacpan.org/pod/CPAN::Meta::Spec#release_status&gt; values: 'stable', 'testing' or 'unstable'.</p>
<p>If the $ENV{RELEASE_STATUS} environment variable exists, its value will be used as the release status.</p>
<p>For backwards compatibility, if $ENV{RELEASE_STATUS} does not exist and the $ENV{TRIAL} variable is true, the release status will be 'testing'.</p>
<p>Otherwise, the release status will be set from a ReleaseStatusProvider, if one has been configured.</p>
<p>For backwards compatibility, setting &quot;is_trial&quot; true in <i>dist.ini</i> is equivalent to using a &quot;ReleaseStatusProvider&quot;. If &quot;is_trial&quot; is false, it has no effect.</p>
<p>Only <b>one</b> &quot;ReleaseStatusProvider&quot; may be used.</p>
<p>If no providers are used, the release status defaults to 'stable' unless there is an &quot;_&quot; character in the version, in which case, it defaults to 'testing'.</p> <h3>abstract</h3>
<p>This is a one-line summary of the distribution. If none is given, one will be looked for in the &quot;main_module&quot; of the dist.</p> <h3>main_module</h3>
<p>This is the module where Dist::Zilla might look for various defaults, like the distribution abstract. By default, it's derived from the distribution name. If your distribution is Foo-Bar, and <i>lib/Foo/Bar.pm</i> exists, that's the main_module. Otherwise, it's the shortest-named module in the distribution. This may change!</p>
<p>You can override the default by specifying the file path explicitly, ie:</p>

<pre>  main_module = lib/Foo/Bar.pm
</pre> <h3>license</h3>
<p>This is the Software::License object for this dist's license and copyright.</p>
<p>It will be created automatically, if possible, with the &quot;copyright_holder&quot; and &quot;copyright_year&quot; attributes. If necessary, it will try to guess the license from the POD of the dist's main module.</p>
<p>A better option is to set the &quot;license&quot; name in the dist's config to something understandable, like &quot;Perl_5&quot;.</p> <h3>authors</h3>
<p>This is an arrayref of author strings, like this:</p>

<pre>  [
    'Ricardo Signes &lt;rjbs@cpan.org&gt;',
    'X. Ample, Jr &lt;example@example.biz&gt;',
  ]
</pre>
<p>This is likely to change at some point in the near future.</p> <h3>files</h3>
<p>This is an arrayref of objects implementing Dist::Zilla::Role::File that will, if left in this arrayref, be built into the dist.</p>
<p>Non-core code should avoid altering this arrayref, but sometimes there is not other way to change the list of files. In the future, the representation used for storing files <b>will be changed</b>.</p> <h3>root</h3>
<p>This is the root directory of the dist, as a Path::Tiny. It will nearly always be the current working directory in which &quot;dzil&quot; was run.</p> <h3>is_trial</h3>
<p>This attribute tells us whether or not the dist will be a trial release, i.e. whether it has &quot;release_status&quot; 'testing' or 'unstable'.</p>
<p>Do not set this directly, it will be derived from &quot;release_status&quot;.</p> <h3>plugins</h3>
<p>This is an arrayref of plugins that have been plugged into this Dist::Zilla object.</p>
<p>Non-core code <b>must not</b> alter this arrayref. Public access to this attribute <b>may go away</b> in the future.</p> <h3>distmeta</h3>
<p>This is a hashref containing the metadata about this distribution that will be stored in META.yml or META.json. You should not alter the metadata in this hash; use a MetaProvider plugin instead.</p> <h3>prereqs</h3>
<p>This is a Dist::Zilla::Prereqs object, which is a thin layer atop CPAN::Meta::Prereqs, and describes the distribution's prerequisites.</p> <h3>logger</h3>
<p>This attribute stores a Log::Dispatchouli::Proxy object, used to log messages. By default, a proxy to the dist's Chrome is taken.</p>
<p>The following methods are delegated from the Dist::Zilla object to the logger:</p>
<ul> <li>log</li> <li>log_debug</li> <li>log_fatal</li>
</ul> <h2>METHODS</h2> <h3>register_prereqs</h3>
<p>Allows registration of prerequisites; delegates to &quot;register_prereqs&quot; in Dist::Zilla::Prereqs via our &quot;prereqs&quot; attribute.</p> <h3>plugin_named</h3>
<pre>  my $plugin = $zilla-&gt;plugin_named( $plugin_name );
</pre> <h3>plugins_with</h3>
<pre>  my $roles = $zilla-&gt;plugins_with( -SomeRole );
</pre>
<p>This method returns an arrayref containing all the Dist::Zilla object's plugins that perform the named role. If the given role name begins with a dash, the dash is replaced with &quot;Dist::Zilla::Role::&quot;</p> <h3>find_files</h3>
<pre>  my $files = $zilla-&gt;find_files( $finder_name );
</pre>
<p>This method will look for a FileFinder-performing plugin with the given name and return the result of calling &quot;find_files&quot; on it. If no plugin can be found, an exception will be raised.</p> <h3>stash_named</h3>
<pre>  my $stash = $zilla-&gt;stash_named( $name );
</pre>
<p>This method will return the stash with the given name, or undef if none exists. It looks for a local stash (for this dist) first, then falls back to a global stash (from the user's global configuration).</p> <h2>STABILITY PROMISE</h2>
<p>None.</p>
<p>I will try not to break things within any major release. Minor releases are not extensively tested before release. In major releases, anything goes, although I will try to publish a complete list of known breaking changes in any major release.</p>
<p>If Dist::Zilla was a tool, it would have yellow and black stripes and there would be no UL certification &lt;https://en.wikipedia.org/wiki/UL_(safety_organization)&gt; on it. It is nasty, brutish, and large.</p> <h2>SUPPORT</h2>
<p>There are usually people on &quot;irc.perl.org&quot; in &quot;#distzilla&quot;, even if they're idling.</p>
<p>The Dist::Zilla website &lt;https://dzil.org/&gt; has several valuable resources for learning to use Dist::Zilla.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>In the Dist::Zilla distribution:</dd>
</dl> <ul> <li>Plugin bundles: @Basic, @Filter.</li> <li>Major plugins: GatherDir, Prereqs, AutoPrereqs, MetaYAML, MetaJSON, ...</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>On the CPAN:</dd>
</dl> <ul> <li>Search for plugins: &lt;https://metacpan.org/search?q=Dist::Zilla::Plugin::&gt;</li> <li>Search for plugin bundles: &lt;https://metacpan.org/search?q=Dist::Zilla::PluginBundle::&gt;</li>
</ul>  <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Ævar Arnfjörð Bjarmason &lt;avarab@gmail.com&gt;</li> <li>Alastair McGowan-Douglas &lt;alastair.mcgowan@opusvl.com&gt;</li> <li>Alceu Rodrigues de Freitas Junior &lt;glasswalk3r@yahoo.com.br&gt;</li> <li>Alexei Znamensky &lt;russoz@cpan.org&gt;</li> <li>Alex Vandiver &lt;alexmv@mit.edu&gt;</li> <li>ambs &lt;ambs@cpan.org&gt;</li> <li>Andrew Rodland &lt;andrew@hbslabs.com&gt;</li> <li>Andy Jack &lt;andyjack@cpan.org&gt;</li> <li>Apocalypse &lt;APOCAL@cpan.org&gt;</li> <li>ben hengst &lt;ben.hengst@gmail.com&gt;</li> <li>Bernardo Rechea &lt;brbpub@gmail.com&gt;</li> <li>Branislav Zahradník &lt;happy.barney@gmail.com&gt;</li> <li>Brian Fraser &lt;fraserbn@gmail.com&gt;</li> <li>Caleb Cushing &lt;xenoterracide@gmail.com&gt;</li> <li>Chase Whitener &lt;cwhitener@gmail.com&gt;</li> <li>Chisel &lt;chisel@chizography.net&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Christopher Bottoms &lt;molecules@users.noreply.github.com&gt;</li> <li>Christopher J. Madsen &lt;cjm@cjmweb.net&gt;</li> <li>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</li> <li>Cory G Watson &lt;gphat@onemogin.com&gt;</li> <li>csjewell &lt;perl@csjewell.fastmail.us&gt;</li> <li>Curtis Brandt &lt;curtisjbrandt@gmail.com&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Damien KRotkine &lt;dkrotkine@booking.com&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>Daniel Böhmer &lt;post@daniel-boehmer.de&gt;</li> <li>Danijel Tasov &lt;dt@korn.shell.la&gt;</li> <li>Dave Lambley &lt;dave@lambley.me.uk&gt;</li> <li>Dave O'Neill &lt;dmo@dmo.ca&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David H. Adler &lt;dha@pobox.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>David Zurborg &lt;port@david-zurb.org&gt;</li> <li>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</li> <li>Dimitar Petrov &lt;mitakaa@gmail.com&gt;</li> <li>Doug Bell &lt;doug@preaction.me&gt;</li> <li>Elvin Aslanov &lt;rwp.primary@gmail.com&gt;</li> <li>Erik Carlsson &lt;info@code301.com&gt;</li> <li>Fayland Lam &lt;fayland@gmail.com&gt;</li> <li>Felix Ostmann &lt;felix.ostmann@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Fred Moyer &lt;fred@redhotpenguin.com&gt;</li> <li>fREW Schmidt &lt;frioux@gmail.com&gt;</li> <li>gardnerm &lt;gardnerm@gsicommerce.com&gt;</li> <li>Gianni Ceccarelli &lt;gianni.ceccarelli@net-a-porter.com&gt;</li> <li>Graham Barr &lt;gbarr@pobox.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Graham Ollis &lt;plicease@cpan.org&gt;</li> <li>Grzegorz Rożniecki &lt;xaerxess@gmail.com&gt;</li> <li>Håkon Hægland &lt;hakon.hagland@gmail.com&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@weftsoar.net&gt;</li> <li>Hunter McMillen &lt;mcmillhj@gmail.com&gt;</li> <li>Ivan Bessarabov &lt;ivan@bessarabov.ru&gt;</li> <li>Jakob Voss &lt;jakob@nichtich.de&gt;</li> <li>jantore &lt;jantore@32k.org&gt;</li> <li>Jérôme Quelin &lt;jquelin@gmail.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Jesse Vincent &lt;jesse@bestpractical.com&gt;</li> <li>JJ Merelo &lt;jjmerelo@gmail.com&gt;</li> <li>John Napiorkowski &lt;jjnapiork@cpan.org&gt;</li> <li>jonasbn &lt;jonasbn@gmail.com&gt;</li> <li>Jonathan C. Otsuka &lt;djgoku@gmail.com&gt;</li> <li>Jonathan Rockway &lt;jrockway@cpan.org&gt;</li> <li>Jonathan Scott Duff &lt;duff@pobox.com&gt;</li> <li>Jonathan Yu &lt;jawnsy@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Leon Timmermans &lt;fawaka@gmail.com&gt;</li> <li>Lucas Theisen &lt;lucastheisen@pastdev.com&gt;</li> <li>Luc St-Louis &lt;lucs@pobox.com&gt;</li> <li>Marcel Gruenauer &lt;hanekomu@gmail.com&gt;</li> <li>Mark Flickinger &lt;mark.flickinger@grantstreet.com&gt;</li> <li>Martin McGrath &lt;mcgrath.martin@gmail.com&gt;</li> <li>Mary Ehlers &lt;regina.verb.ae@gmail.com&gt;</li> <li>Mateu X Hunter &lt;hunter@missoula.org&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>mauke &lt;l.mai@web.de&gt;</li> <li>Michael Conrad &lt;mike@nrdvana.net&gt;</li> <li>Michael G. Schwern &lt;schwern@pobox.com&gt;</li> <li>Michael Jemmeson &lt;mjemmeson@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li> <li>Mike Doherty &lt;mike@mikedoherty.ca&gt;</li> <li>Mohammad S Anwar &lt;mohammad.anwar@yahoo.com&gt;</li> <li>Moritz Onken &lt;onken@netcubed.de&gt;</li> <li>Neil Bowers &lt;neil@bowers.com&gt;</li> <li>Nickolay Platonov &lt;nickolay@desktop.(none)&gt;</li> <li>Nick Tonkin &lt;1nickt@users.noreply.github.com&gt;</li> <li>nperez &lt;nperez@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Paul Cochrane &lt;paul@liekut.de&gt;</li> <li>Paulo Custodio &lt;pauloscustodio@gmail.com&gt;</li> <li>Pedro Melo &lt;melo@simplicidade.org&gt;</li> <li>perlancar (@pc-office) &lt;perlancar@gmail.com&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>raf &lt;68724930+rafork@users.noreply.github.com&gt;</li> <li>Randy Stauner &lt;rwstauner@cpan.org&gt;</li> <li>reneeb &lt;info@perl-services.de&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>robertkrimen &lt;robertkrimen@gmail.com&gt;</li> <li>Rob Hoelz &lt;rob@hoelz.ro&gt;</li> <li>Robin Smidsrød &lt;robin@smidsrod.no&gt;</li> <li>Roy Ivy III &lt;rivy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@gmail.com&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li> <li>Smylers &lt;Smylers@stripey.com&gt;</li> <li>Steffen Schwigon &lt;ss5@renormalist.net&gt;</li> <li>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Upasana Shukla &lt;me@upasana.me&gt;</li> <li>Van de Bugger &lt;van.de.bugger@gmail.com&gt;</li> <li>Vyacheslav Matjukhin &lt;mmcleric@yandex-team.ru&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
