---
title: "Dist::Zilla::Plugin::Git(3)"
name: "dist-zilla-plugin-git"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git/"
description: "Dist::Zilla::Plugin::Git – Update your git repository after release"
---

<p>Dist::Zilla::Plugin::Git – Update your git repository after release</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>DESCRIPTION</h2>
<p>This set of plugins for Dist::Zilla can do interesting things for module authors using Git (&lt;https://git-scm.com&gt;) to track their work.</p>
<p>You need Git 1.5.4 or later to use these plugins. Some plugins require a more recent version of Git for certain features.</p> <h3>The @Git Bundle</h3>
<p>The most commonly used plugins are part of the @Git bundle. They are:</p>
<ul> <li>Git::Check <p>Before a release, check that the repo is in a clean state (you have committed your changes).</p> </li> <li>Git::Commit <p>After a release, commit updated files.</p> </li> <li>Git::Tag <p>After a release, tag the just-released version.</p> </li> <li>Git::Push <p>After a release, push the released code &amp; tag to your public repo.</p> </li>
</ul> <h3>Non-Bundled Plugins</h3>
<p>The other plugins in this distribution are not included in the @Git bundle, either because they conflict with Dist::Zilla's @Basic bundle or because they have more specialized uses.</p>
<ul> <li>Git::CommitBuild <p>Commits the released files to a separate branch of your repo.</p> </li> <li>Git::GatherDir <p>A replacement for Dist::Zilla's standard GatherDir plugin that gathers files based on whether they are tracked by Git (conflicts with @Basic because that includes GatherDir).</p> </li> <li>Git::Init <p>Can be used in a minting profile (&lt;http://dzil.org/tutorial/minting-profile.html&gt;) to initialize and configure your Git repo automatically when you do &quot;dzil new&quot;.</p> </li> <li>Git::NextVersion <p>Calculates the version number of your distribution from your Git tags using Version::Next.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Christopher J. Madsen &lt;perl@cjmweb.net&gt;</li> <li>Jérôme Quelin &lt;jquelin@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kent Fredric &lt;kentfredric@gmail.com&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</li> <li>Stephen R. Scaffidi &lt;sscaffid@akamai.com&gt;</li> <li>Apocalypse &lt;perl@0ne.us&gt;</li> <li>Curtis Jewell &lt;CSJEWELL@cpan.org&gt;</li> <li>Graham Barr &lt;gbarr@pobox.com&gt;</li> <li>Mike Doherty &lt;doherty@cs.dal.ca&gt;</li> <li>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</li> <li>Randy Stauner &lt;randy@magnificent-tears.com&gt;</li> <li>Alessandro Ghedini &lt;al3xbio@gmail.com&gt;</li> <li>Alexandr Ciornii &lt;alexchorny@gmail.com&gt;</li> <li>Brendan Byrd &lt;Perl@ResonatorSoft.org&gt;</li> <li>Brian Phillips &lt;bphillips@digitalriver.com&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Geoffrey Broadwell &lt;geoffb@corp.sonic.net&gt;</li> <li>Harley Pig &lt;harleypig@gmail.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Matt Follett &lt;matt.follett@gmail.com&gt;</li> <li>Michael McClimon &lt;michael@mcclimon.org&gt;</li> <li>Michael Schout &lt;mschout@gkg.net&gt;</li> <li>Nigel Metheringham &lt;nigel.metheringham@dev.intechnology.co.uk&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Tuomas Jormola &lt;tj@solitudo.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
