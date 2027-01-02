---
title: "MediaWiki::Bot::Constants(3)"
name: "mediawiki-bot-constants"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-bot-constants/"
description: "MediaWiki::Bot::Constants – constants for MediaWiki::Bot"
---

<p>MediaWiki::Bot::Constants – constants for MediaWiki::Bot</p> <h2>VERSION</h2>
<p>version 5.007000</p> <h2>CONSTANTS</h2>
<p>The available constants are divided into 5 tags, which can be imported individually:</p>
<ul> <li>err - the error constants, inherited from MediaWiki::API</li> <li>bool - boolean constants</li> <li>page - page existence</li> <li>file - file (image/media) existence status (which is not boolean)</li> <li>ns - some namespace numbers. <b>Achtung!</b> Incomplete! Use MediaWiki::Bot's functions for getting namespace information for your wiki.</li>
</ul> <h2>EXPORTS</h2>
<p>No symbols are exported by default. The available tags are err, bool, page, file, ns, and all.</p> <h2>SYNOPSIS</h2>
<pre><code>    use MediaWiki::Bot;
    use MediaWiki::Bot::Constants qw(:file);
    my $bot = MediaWiki::Bot-&gt;new();
    my $file_existence = $bot-&gt;test_image_exists("File:...");
    # Make sense of MediaWiki::Bot's random numbers
    if ($file_existence == FILE_LOCAL) {
        # Get from local media repository
    }
    elsif ($file_existence == FILE_SHARED) {
        # Get from shared (remote) media repository
    }</code></pre><h2>DESCRIPTION</h2>
<p>Exportable constants used by MediaWiki::Bot. Use these constants in your code to avoid the use of magical numbers, and to ensure compatibility with future changes in &quot;MediaWiki::Bot&quot;.</p>
<p>You can also import &quot;:constants&quot; or any constant name(s) from MediaWiki::Bot:</p>

<pre>    use MediaWiki::Bot qw(:constants);
    use MediaWiki::Bot qw(PAGE_NONEXISTENT);
</pre> <h2>AVAILABILITY</h2>
<p>The project homepage is &lt;https://metacpan.org/module/MediaWiki::Bot&gt;.</p>
<p>The latest version of this module is available from the Comprehensive Perl Archive Network (CPAN). Visit &lt;http://www.perl.com/CPAN/&gt; to find a CPAN site near you, or see &lt;https://metacpan.org/module/MediaWiki::Bot/&gt;.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot&gt; and may be cloned from &lt;git://github.com/MediaWiki-Bot/MediaWiki-Bot.git&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>You can make new bug reports, and view existing ones, through the web interface at &lt;https://github.com/MediaWiki-Bot/MediaWiki-Bot/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dan Collins &lt;dcollins@cpan.org&gt;</li> <li>Mike.lifeguard &lt;lifeguard@cpan.org&gt;</li> <li>Alex Rowe &lt;alex.d.rowe@gmail.com&gt;</li> <li>Oleg Alexandrov &lt;oleg.alexandrov@gmail.com&gt;</li> <li>jmax.code &lt;jmax.code@gmail.com&gt;</li> <li>Stefan Petrea &lt;stefan.petrea@gmail.com&gt;</li> <li>kc2aei &lt;kc2aei@gmail.com&gt;</li> <li>bosborne@alum.mit.edu</li> <li>Brian Obio &lt;brianobio@gmail.com&gt;</li> <li>patch and bug report contributors</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by the MediaWiki::Bot team &lt;perlwikibot@googlegroups.com&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
