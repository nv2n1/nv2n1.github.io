---

title: "perlfaq2(1)"
name: "perlfaq2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlfaq2/"
description: "perlfaq2 – Obtaining and Learning about Perl"
---

<p>perlfaq2 – Obtaining and Learning about Perl</p> <h2>VERSION</h2>
<p>version 5.20250619</p> <h2>DESCRIPTION</h2>
<p>This section of the FAQ answers questions about where to find source and documentation for Perl, support, and related matters.</p> <h3>What machines support Perl? Where do I get it?</h3>
<p>The standard release of Perl (the one maintained by the Perl development team) is distributed only in source code form. You can find the latest releases at &lt;http://www.cpan.org/src/&gt;.</p>
<p>Perl builds and runs on a bewildering number of platforms. Virtually all known and current Unix derivatives are supported (perl's native platform), as are other systems like VMS, DOS, OS/2, Windows, QNX, BeOS, OS X, MPE/iX and the Amiga.</p>
<p>Binary distributions for some proprietary platforms can be found in the &lt;http://www.cpan.org/ports/&gt; directory. Because these are not part of the standard distribution, they may and in fact do differ from the base perl port in a variety of ways. You'll have to check their respective release notes to see just what the differences are. These differences can be either positive (e.g. extensions for the features of the particular platform that are not supported in the source release of perl) or negative (e.g. might be based upon a less current source release of perl).</p> <h3>How can I get a binary version of Perl?</h3>
<p>See CPAN Ports &lt;http://www.cpan.org/ports/&gt;</p> <h3>I don't have a C compiler. How can I build my own Perl interpreter?</h3>
<p>For Windows, use a binary version of Perl, Strawberry Perl &lt;http://strawberryperl.com/&gt; and ActivePerl &lt;http://www.activestate.com/activeperl&gt; come with a bundled C compiler.</p>
<p>Otherwise if you really do want to build Perl, you need to get a binary version of &quot;gcc&quot; for your system first. Use a search engine to find out how to do this for your operating system.</p> <h3>I copied the Perl binary from one machine to another, but scripts don't work.</h3>
<p>That's probably because you forgot libraries, or library paths differ. You really should build the whole distribution on the machine it will eventually live on, and then type &quot;make install&quot;. Most other approaches are doomed to failure.</p>
<p>One simple way to check that things are in the right place is to print out the hard-coded @INC that perl looks through for libraries:</p>

<pre>    % perl -le 'print for @INC'
</pre>
<p>If this command lists any paths that don't exist on your system, then you may need to move the appropriate libraries to these locations, or create symbolic links, aliases, or shortcuts appropriately. @INC is also printed as part of the output of</p>

<pre>    % perl -V
</pre>
<p>You might also want to check out &quot;How do I keep my own module/library directory?&quot; in perlfaq8.</p> <h3>I grabbed the sources and tried to compile but gdbm/dynamic loading/malloc/linking/... failed. How do I make it work?</h3>
<p>Read the <i>INSTALL</i> file, which is part of the source distribution. It describes in detail how to cope with most idiosyncrasies that the &quot;Configure&quot; script can't work around for any given system or architecture.</p> <h3>What modules and extensions are available for Perl? What is CPAN?</h3>
<p>CPAN stands for Comprehensive Perl Archive Network, a multi-gigabyte archive replicated on hundreds of machines all over the world. CPAN contains tens of thousands of modules and extensions, source code and documentation, designed for <i>everything</i> from commercial database interfaces to keyboard/screen control and running large web sites.</p>
<p>You can search CPAN on &lt;http://metacpan.org&gt;.</p>
<p>The master web site for CPAN is &lt;http://www.cpan.org/&gt;, &lt;http://www.cpan.org/SITES.html&gt; lists all mirrors.</p>
<p>See the CPAN FAQ at &lt;http://www.cpan.org/misc/cpan-faq.html&gt; for answers to the most frequently asked questions about CPAN.</p>
<p>The Task::Kensho module has a list of recommended modules which you should review as a good starting point.</p> <h3>Where can I get information on Perl?</h3>
<ul> <li>&lt;http://www.perl.org/&gt;</li> <li>&lt;http://perldoc.perl.org/&gt;</li> <li>&lt;http://learn.perl.org/&gt;</li>
</ul>
<p>The complete Perl documentation is available with the Perl distribution. If you have Perl installed locally, you probably have the documentation installed as well: type &quot;perldoc perl&quot; in a terminal or view online &lt;http://perldoc.perl.org/perl.html&gt;.</p>
<p>(Some operating system distributions may ship the documentation in a different package; for instance, on Debian, you need to install the &quot;perl-doc&quot; package.)</p>
<p>Many good books have been written about Perl--see the &quot;Perl Books&quot; section for more details.</p> <h3>What is perl.com? Perl Mongers? pm.org? perl.org? cpan.org?</h3>
<p>Perl.com &lt;http://www.perl.com/&gt; used to be part of the O'Reilly Network, a subsidiary of O'Reilly Media. Although it retains most of the original content from its O'Reilly Network, it is now hosted by The Perl Foundation &lt;http://www.perlfoundation.org/&gt;.</p>
<p>The Perl Foundation is an advocacy organization for the Perl language which maintains the web site &lt;http://www.perl.org/&gt; as a general advocacy site for the Perl language. It uses the domain to provide general support services to the Perl community, including the hosting of mailing lists, web sites, and other services. There are also many other sub-domains for special topics like learning Perl and jobs in Perl, such as:</p>
<ul> <li>&lt;http://www.perl.org/&gt;</li> <li>&lt;http://learn.perl.org/&gt;</li> <li>&lt;http://jobs.perl.org/&gt;</li> <li>&lt;http://lists.perl.org/&gt;</li>
</ul>
<p>Perl Mongers &lt;http://www.pm.org/&gt; uses the pm.org domain for services related to local Perl user groups, including the hosting of mailing lists and web sites. See the Perl Mongers web site &lt;http://www.pm.org/&gt; for more information about joining, starting, or requesting services for a Perl user group.</p>
<p>CPAN, or the Comprehensive Perl Archive Network &lt;http://www.cpan.org/&gt;, is a replicated, worldwide repository of Perl software. See What is CPAN?.</p> <h3>Where can I post questions?</h3>
<p>There are many Perl mailing lists &lt;https://lists.perl.org&gt; for various topics, specifically the beginners list &lt;http://lists.perl.org/list/beginners.html&gt; may be of use.</p>
<p>Other places to ask questions are on the PerlMonks site &lt;http://www.perlmonks.org/&gt; or stackoverflow &lt;http://stackoverflow.com/questions/tagged/perl&gt;.</p> <h3>Perl Books</h3>
<p>There are many good books on Perl &lt;http://www.perl.org/books/library.html&gt;.</p> <h3>Which magazines have Perl content?</h3>
<p>There are no current magazines that focus on Perl, although you sometimes will find Perl content in more general interest programming titles.</p>
<p>In the distant past, there have been a few Perl magazines. The first was <i>The Perl</i> <i>Journal</i>, published by Jon Orwant. After that, there was <i>The Perl Review</i>, published by brian d foy, and <i>$foo</i><i> Magazin</i>, published by Renée Bäcker (&lt;http://www.foo-magazin.de&gt;).</p>
<p>The closest you might find today is Perl Weekly, (&lt;https://perlweekly.com&gt;), an online newsletter with a magazine-like format.</p> <h3>Which Perl blogs should I read?</h3>
<p>Perl News &lt;http://perlnews.org/&gt; covers some of the major events in the Perl world, Perl Weekly &lt;http://perlweekly.com/&gt; is a weekly e-mail (and RSS feed) of hand-picked Perl articles.</p>
<p>&lt;http://blogs.perl.org/&gt; hosts many Perl blogs, there are also several blog aggregators: Perlsphere &lt;http://perlsphere.net/&gt; and IronMan &lt;http://ironman.enlightenedperl.org/&gt; are two of them.</p> <h3>What mailing lists are there for Perl?</h3>
<p>A comprehensive list of Perl-related mailing lists can be found at &lt;http://lists.perl.org/&gt;</p> <h3>Where can I buy a commercial version of Perl?</h3>
<p>Perl already <i>is</i> commercial software: it has a license that you can grab and carefully read to your manager. It is distributed in releases and comes in well-defined packages. There is a very large and supportive user community and an extensive literature.</p>
<p>If you still need commercial support ActiveState &lt;http://www.activestate.com/activeperl&gt; offers this.</p> <h3>Where do I send bug reports?</h3>
<p>(contributed by brian d foy)</p>
<p>First, ensure that you've found an actual bug. Second, ensure you've found an actual bug.</p>
<p>If you've found a bug with the perl interpreter or one of the modules in the standard library (those that come with Perl), submit a bug report to the GitHub issue tracker at &lt;https://github.com/Perl/perl5/issues&gt;.</p>
<p>To determine if a module came with your version of Perl, you can install and use Module::CoreList. It knows the modules (with their versions) included with each release of Perl:</p>

<pre>    $ corelist File::Copy
    Data for 2023-07-02
    File::Copy was first released with perl 5.002
    $ corelist Business::ISBN
    Data for 2023-07-02
    Business::ISBN was not in CORE (or so I think)
</pre>
<p>If the module does not come with Perl, report its issues using the tool that the particular module author decided to use, such as a GitHub or Google Code. The quickest way may be to check the MetaCPAN page for the module (for example, &lt;https://metacpan.org/pod/Business::ISBN&gt;), which shows the denoted bugtracker in the left sidebar as the &quot;Issues&quot; link.</p>
<p>Also check the module's documentation, <i>README</i>, the build files (<i>Makefile.PL</i> or &quot;Build.PL&quot;), or <i>META.{json,yml}</i> files. Although many module authors follow the same pattern, some have their own way. Use the directions you find.</p>
<p>Sometimes the module author does not declare a bugtracker. For a long time, everyone assumed that the CPAN Request Tracker (&lt;https://rt.cpan.org&gt;) was the bugtracker since every distribution had an RT queue generated automatically. In some cases, the author might use CPAN RT. They also might have not declared a different bugtracker but don't use CPAN RT.</p>
<p>Submit bugs to RT either through its web interface, &lt;https://rt.cpan.org&gt;, or by email. Send email to <i>bug-&lt;distribution-name&gt;@rt.cpan.org</i>. For example, if you wanted to report a bug in the example module &quot;Foo::Bar&quot;, you could send a message to <i>bug-Foo-Bar@rt.cpan.org</i>.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 1997-2010 Tom Christiansen, Nathan Torkington, and other authors as noted. All rights reserved.</p>
<p>This documentation is free; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Irrespective of its distribution, all code examples here are in the public domain. You are permitted and encouraged to use this code and any derivatives thereof in your own programs for fun or for profit as you see fit. A simple comment in the code giving credit to the FAQ would be courteous but is not required.</p>
