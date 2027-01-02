---
title: "Catalyst::Plugin::I18N::Manual(3)"
name: "catalyst-plugin-i18n-manual"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-i18n-manual/"
description: "Catalyst::Plugin::I18N::Manual – (Draft) I18N and L10N with Catalyst and Template Toolkit."
---

<p>Catalyst::Plugin::I18N::Manual – (Draft) I18N and L10N with Catalyst and Template Toolkit.</p> <h2>OUTLINE</h2>
<pre>    Prerequisites:
     - perl &gt;= 5.8.0
     - Catalyst &gt;= 5.33
     - Catalyst::Plugin::I18N &gt;= 0.04
     - Catalyst::Plugin::Unicode &gt;= 0.2
     - Catlayst::View::TT &amp;&amp; Template-Toolkit &gt;= 2.14
     - GNU gettext utilities
     - An editor that understands UTF-8 and Byte Order Mark (BOM)
    $ catalyst.pl MyApp
    created &quot;MyApp&quot;
    created &quot;MyApp/script&quot;
    created &quot;MyApp/lib&quot;
    created &quot;MyApp/root&quot;
    created &quot;MyApp/root/static&quot;
    created &quot;MyApp/root/static/images&quot;
    created &quot;MyApp/t&quot;
    created &quot;MyApp/lib/MyApp&quot;
    created &quot;MyApp/lib/MyApp/Model&quot;
    created &quot;MyApp/lib/MyApp/View&quot;
    created &quot;MyApp/lib/MyApp/Controller&quot;
    created &quot;MyApp/lib/MyApp.pm&quot;
    created &quot;MyApp/Makefile.PL&quot;
    created &quot;MyApp/README&quot;
    created &quot;MyApp/Changes&quot;
    created &quot;MyApp/t/01app.t&quot;
    created &quot;MyApp/t/02pod.t&quot;
    created &quot;MyApp/t/03podcoverage.t&quot;
    created &quot;MyApp/root/static/images/catalyst_logo.png&quot;
    created &quot;MyApp/root/static/images/btn_120x50_built.png&quot;
    created &quot;MyApp/root/static/images/btn_120x50_built_shadow.png&quot;
    created &quot;MyApp/root/static/images/btn_120x50_powered.png&quot;
    created &quot;MyApp/root/static/images/btn_120x50_powered_shadow.png&quot;
    created &quot;MyApp/root/static/images/btn_88x31_built.png&quot;
    created &quot;MyApp/root/static/images/btn_88x31_built_shadow.png&quot;
    created &quot;MyApp/root/static/images/btn_88x31_powered.png&quot;
    created &quot;MyApp/root/static/images/btn_88x31_powered_shadow.png&quot;
    created &quot;MyApp/root/favicon.ico&quot;
    created &quot;MyApp/script/myapp_cgi.pl&quot;
    created &quot;MyApp/script/myapp_fastcgi.pl&quot;
    created &quot;MyApp/script/myapp_server.pl&quot;
    created &quot;MyApp/script/myapp_test.pl&quot;
    created &quot;MyApp/script/myapp_create.pl&quot;
    $ cd MyApp
    $ vim lib/MyApp.pm
    use Catalyst qw/-Debug I18N Unicode/;
    
    sub begin : Private {
        my ( $self, $c ) = @_;
        
        my $locale = $c-&gt;request-&gt;param('locale');
        
        $c-&gt;response-&gt;headers-&gt;push_header( 'Vary' =&gt; 'Accept-Language' );  # hmm vary and param?
        $c-&gt;languages( $locale ? [ $locale ] : undef );
    }
    sub default : Private {
        my ( $self, $c ) = @_;
        my $name = $c-&gt;request-&gt;param('name') || $c-&gt;loc('Guest');
        $c-&gt;response-&gt;content_type('text/plain; charset=utf-8');
        $c-&gt;response-&gt;body( $c-&gt;loc( 'Welcome [_1]!', $name ) );
    }
    $ mkdir lib/MyApp/I18N
    $ xgettext.pl --output=lib/MyApp/I18N/messages.pot --directory=lib/
    $ ls lib/MyApp/I18N/
    messages.pot
    $ msginit --input=lib/MyApp/I18N/messages.pot --output=lib/MyApp/I18N/sv.po --locale=sv
    Created lib/MyApp/I18N/sv.po.
    $ vim lib/MyApp/I18N/sv.po
    &quot;Content-Type: text/plain; charset=utf-8\n&quot;
    #: lib/MyApp.pm:50
    msgid &quot;Guest&quot;
    msgstr &quot;Gäst&quot;
    #. ($name)
    #: lib/MyApp.pm:54
    msgid &quot;Welcome %1!&quot;
    msgstr &quot;Välkommen %1!&quot;
    $ perl script/myapp_server.pl
    [Fri Dec  2 03:52:45 2005] [catalyst] [debug] Debug messages enabled
    [Fri Dec  2 03:52:47 2005] [catalyst] [debug] Loaded plugins:
    .------------------------------------------------------------------------------.
    | Catalyst::Plugin::I18N                                                       |
    | Catalyst::Plugin::Unicode                                                    |
    '------------------------------------------------------------------------------'
    [Fri Dec  2 03:52:47 2005] [catalyst] [debug] Loaded dispatcher &quot;Catalyst::Dispatcher&quot;
    [Fri Dec  2 03:52:47 2005] [catalyst] [debug] Loaded engine &quot;Catalyst::Engine::HTTP&quot;
    [Fri Dec  2 03:52:47 2005] [catalyst] [debug] Found home &quot;/Users/chansen/MyApp&quot;
    [Fri Dec  2 03:52:48 2005] [catalyst] [debug] Initialized i18n &quot;MyApp::I18N&quot;
    [Fri Dec  2 03:52:48 2005] [catalyst] [debug] Loaded Private actions:
    .----------------------+----------------------------------------+--------------.
    | Private              | Class                                  | Method       |
    +----------------------+----------------------------------------+--------------+
    | /default             | MyApp                                  | default      |
    '----------------------+----------------------------------------+--------------'
    [Fri Dec  2 03:52:48 2005] [catalyst] [info] MyApp powered by Catalyst 5.57
    You can connect to your server at http://localhost:3000
    # point your browser to http://localhost:3000/?name=Joe
    # output should render:
    Välkommen Joe!
    $ vim lib/MyApp.pm
    sub default : Private {
        # ...
        $c-&gt;response-&gt;body( $c-&gt;loc( 'Welcome to my homepage [_1]!', $name ) );
    }
    
    $ xgettext.pl --output=lib/MyApp/I18N/messages.pot --directory=lib/
    $ msgmerge --update lib/MyApp/I18N/sv.po lib/MyApp/I18N/messages.pot
    . done.
    $ vim lib/MyApp/I18N/sv.po
    #. ($name)
    #: lib/MyApp.pm:54
    msgid &quot;Welcome to my homepage %1!&quot;
    msgstr &quot;Välkommen till min hemsida %1!&quot;
    $ perl script/myapp_server.pl
    # point your browser to http://localhost:3000/?name=Joe
    # output should render:
    Välkommen till min hemsida Joe!
    $ perl script/myapp_create.pl view TT TT
     exists &quot;/Users/chansen/MyApp/script/../lib/MyApp/View&quot;
     exists &quot;/Users/chansen/MyApp/script/../t&quot;
    created &quot;/Users/chansen/MyApp/script/../lib/MyApp/View/TT.pm&quot;
    created &quot;/Users/chansen/MyApp/script/../t/view_TT.t&quot;
    
    $ vim lib/MyApp.pm
    sub default : Private {
        my ( $self, $c ) = @_;
        my $name = $c-&gt;request-&gt;param('name') || $c-&gt;loc('Guest');
        $c-&gt;response-&gt;content_type('text/plain; charset=utf-8');
        $c-&gt;stash(
            name     =&gt; $name,
            template =&gt; 'test.tt' 
        );
        
        $c-&gt;forward('MyApp::View::TT');
    }
    $ vim root/test.tt # Save file in UTF-8 with BOM
    
    [% c.loc( 'Welcome to my place [_1]!', c.stash.name ) %]
    
    $ xgettext.pl --output=lib/MyApp/I18N/messages.pot --directory=lib/ --directory=root/
    $ msgmerge --update lib/MyApp/I18N/sv.po lib/MyApp/I18N/messages.pot
    . done.    
    
    $ vim lib/MyApp/I18N/sv.po
    #. (c.stash.name)
    #: root/test.tt:1
    msgid &quot;Welcome to my place %1!&quot;
    msgstr &quot;Välkommen till mitt ställe %1!&quot;
    
    $ perl script/myapp_server.pl 
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Debug messages enabled
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Loaded plugins:
    .------------------------------------------------------------------------------.
    | Catalyst::Plugin::I18N                                                       |
    | Catalyst::Plugin::Unicode                                                    |
    '------------------------------------------------------------------------------'
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Loaded dispatcher &quot;Catalyst::Dispatcher&quot;
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Loaded engine &quot;Catalyst::Engine::HTTP&quot;
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Found home &quot;/Users/chansen/MyApp&quot;
    [Fri Dec  2 05:12:58 2005] [catalyst] [debug] Initialized i18n &quot;MyApp::I18N&quot;
    [Fri Dec  2 05:12:59 2005] [catalyst] [debug] Loaded components:
    .-------------------------------------------------------------------+----------.
    | Class                                                             | Type     |
    +-------------------------------------------------------------------+----------+
    | MyApp::View::TT                                                   | instance |
    '-------------------------------------------------------------------+----------'
    [Fri Dec  2 05:12:59 2005] [catalyst] [debug] Loaded Private actions:
    .----------------------+----------------------------------------+--------------.
    | Private              | Class                                  | Method       |
    +----------------------+----------------------------------------+--------------+
    | /default             | MyApp                                  | default      |
    '----------------------+----------------------------------------+--------------'
    [Fri Dec  2 05:12:59 2005] [catalyst] [info] MyApp powered by Catalyst 5.57
    You can connect to your server at http://localhost:3000
    
    # point your browser to http://localhost:3000/?name=Joe
    # output should render:
    Välkommen till mitt ställe Joe!
</pre>   <h2>CONTENT NEGOTIATION</h2> <h3>Server-driven</h3> <h3>Agent-driven</h3>    <h2>RESOURCES</h2> <h3>Documentation</h3>
<p><i>Definitions</i></p>
<dl> 
<dt>Internationalization and localization</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Internationalization_and_localization&gt;</dd> 
<dt>Locale</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Locale&gt;</dd> 
<dt>Byte Order Mark (BOM)</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Byte_Order_Mark&gt;</dd> 
<dt>Character encoding</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Character_encoding&gt;</dd> 
<dt>Collation</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Collation&gt;</dd> 
<dt>Content Negotiation</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Content_Negotiation&gt;</dd> 
<dt>Unicode</dt> 
<dd>&lt;http://en.wikipedia.org/wiki/Unicode&gt;</dd>
</dl>
<p><i>Guides</i></p>
<dl> 
<dt>Guidelines, Checklists, and Resources</dt> 
<dd>&lt;http://www.i18nguy.com/guidelines.html&gt;</dd> 
<dt>Localisation Guide</dt> 
<dd>&lt;http://translate.sourceforge.net/wiki/guide/start&gt;</dd>
</dl>
<p><i>Perl</i></p>
<dl> 
<dt>Perl Locale handling</dt> 
<dd>&lt;http://search.cpan.org/dist/perl/pod/perllocale.pod&gt;</dd> 
<dt>Perl Unicode introduction</dt> 
<dd>&lt;http://search.cpan.org/dist/perl/pod/perluniintro.pod&gt;</dd> 
<dt>Perl Unicode support</dt> 
<dd>&lt;http://search.cpan.org/dist/perl/pod/perlunicode.pod&gt;</dd> 
<dt>Unicode-processing issues in Perl and how to cope with it</dt> 
<dd>&lt;http://www.ahinea.com/en/tech/perl-unicode-struggle.html&gt;</dd> 
<dt>Web Localization in Perl</dt> 
<dd>&lt;http://search.cpan.org/dist/Locale-Maketext-Lexicon/docs/webl10n.html&gt;</dd> 
<dt>Localization and Perl: gettext breaks, Maketext fixes</dt> 
<dd>&lt;http://search.cpan.org/dist/Locale-Maketext/lib/Locale/Maketext/TPJ13.pod&gt;</dd> 
<dt>Lessons Learned with Perl and UTF-8</dt> 
<dd>&lt;http://www.justatheory.com/computers/programming/perl/utf8_trials.html&gt;</dd> 
<dt>UTF-8 and Perl (In Five Minutes)</dt> 
<dd>Slides from a talk given by Mark Fowler. <p>&lt;http://www.twoshortplanks.com/talks/utf8/perlandutf8.pdf&gt;</p> </dd> 
<dt>Perl Loves UTF-8</dt> 
<dd>Slides from a talk given by Tom Insam. <p>&lt;http://jerakeen.org/slush/talk-perl-loves-utf8&gt;</p> </dd> 
<dt>Perl I18N Mailing List</dt> 
<dd>&lt;http://lists.cpan.org/showlist.cgi?name=perl-i18n&gt;</dd> 
<dt>Perl Unicode Mailing List</dt> 
<dd>&lt;http://lists.cpan.org/showlist.cgi?name=perl-unicode&gt;</dd>
</dl>
<p><i>Portals</i></p>
<dl> 
<dt>Google Directory - Computers &gt; Software &gt; Globalization</dt> 
<dd>&lt;http://www.google.com/Top/Computers/Software/Globalization/&gt;</dd> 
<dt>Internationalization (I18N), Localization (L10N), Standards, and Amusements</dt> 
<dd>&lt;http://www.i18nguy.com/&gt;</dd>
</dl>
<p><i>Standards</i></p>
<dl> 
<dt>RFC 2616 Hypertext Transfer Protocol -- HTTP/1.1</dt> 
<dd>&lt;http://www.w3.org/Protocols/rfc2616/rfc2616.html&gt;</dd>
</dl> <dl> 
<dt>Section 12: Content Negotiation</dt> 
<dd>&lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec12.html#sec12&gt;</dd> 
<dt>Section 13: Caching in HTTP</dt> 
<dd>&lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html#sec13&gt;</dd> 
<dt>Section 13.6: Caching Negotiated Responses</dt> 
<dd>&lt;http://www.w3.org/Protocols/rfc2616/rfc2616-sec13.html#sec13.6&gt;</dd>
</dl> 
<dl> 
<dt>RFC 3066 Tags for the Identification of Languages</dt> 
<dd>&lt;http://www.faqs.org/rfcs/rfc3066.html&gt;</dd>
</dl>
<p><i>Web</i></p>
<dl> 
<dt>W3C Internationalization (I18N) Activity</dt> 
<dd>&lt;http://www.w3.org/International/&gt;</dd> 
<dt>Authoring Techniques for XHTML &amp; HTML Internationalization: Characters and Encodings 1.0</dt> 
<dd>&lt;http://www.w3.org/TR/i18n-html-tech-char/&gt;</dd> 
<dt>Authoring Techniques for XHTML &amp; HTML Internationalization: Specifying the language of content 1.0</dt> 
<dd>&lt;http://www.w3.org/TR/i18n-html-tech-lang/&gt;</dd>
</dl> <h3>Locale Repositories</h3>
<dl> 
<dt>Common Locale Data Repository (CLDR)</dt> 
<dd>&lt;http://www.unicode.org/cldr/&gt;</dd> 
<dt>International Components for Unicode (ICU)</dt> 
<dd>&lt;http://www-306.ibm.com/software/globalization/icu/index.jsp&gt;</dd>
</dl> <h3>Modules</h3>
<p><i>Character Encoding, Collation and Normalization</i></p>
<dl> 
<dt>Encode</dt> 
<dd>&lt;http://search.cpan.org/dist/Encode/&gt;</dd> 
<dt>Unicode::Collate</dt> 
<dd>&lt;http://search.cpan.org/dist/Unicode-Collate/&gt;</dd> 
<dt>Unicode::Normalize</dt> 
<dd>&lt;http://search.cpan.org/dist/Unicode-Normalize/&gt;</dd>
</dl>
<p><i>Currency</i></p>
<dl> 
<dt>Locale::Currency::Format</dt> 
<dd>&lt;http://search.cpan.org/dist/Locale-Currency-Format/&gt;</dd> 
<dt>Math::Currency</dt> 
<dd>&lt;http://search.cpan.org/dist/Math-Currency/&gt;</dd>
</dl>
<p><i>Dates</i></p>
<dl> 
<dt>DateTime</dt> 
<dd>&lt;http://search.cpan.org/dist/DateTime/&gt;</dd> 
<dt>DateTime::Locale</dt> 
<dd>&lt;http://search.cpan.org/dist/DateTime-Locale/&gt;</dd> 
<dt>DateTime::TimeZone</dt> 
<dd>&lt;http://search.cpan.org/dist/DateTime-TimeZone/&gt;</dd>
</dl>
<p><i>Language Tags, Identification and Negotiation</i></p>
<dl> 
<dt>HTTP::Negotiate</dt> 
<dd>&lt;http://search.cpan.org/dist/libwww-perl/lib/HTTP/Negotiate.pm&gt;</dd> 
<dt>I18N::AcceptLanguage</dt> 
<dd>&lt;http://search.cpan.org/dist/I18N-AcceptLanguage/&gt;</dd> 
<dt>I18N::LangTags</dt> 
<dd>&lt;http://search.cpan.org/dist/I18N-LangTags/&gt; <p>&lt;http://search.cpan.org/dist/I18N-LangTags/lib/I18N/LangTags/Detect.pm&gt;</p> </dd>
</dl>
<p><i>Message Catalogs</i></p>
<dl> 
<dt>Locale::Maketext</dt> 
<dd>&lt;http://search.cpan.org/dist/Locale-Maketext/&gt; <p>&lt;http://search.cpan.org/dist/Locale-Maketext/lib/Locale/Maketext/TPJ13.pod&gt;</p> </dd> 
<dt>Locale::Maketext::Lexicon</dt> 
<dd>&lt;http://search.cpan.org/dist/Locale-Maketext-Lexicon/&gt; <p>&lt;http://search.cpan.org/dist/Locale-Maketext-Lexicon/docs/webl10n.html&gt;</p> <p>&lt;http://search.cpan.org/dist/Locale-Maketext-Lexicon/script/xgettext.pl&gt;</p> </dd> 
<dt>Locale::Maketext::Simple</dt> 
<dd>Provides a simple interface to Locale::Maketext::Lexicon. <p>&lt;http://search.cpan.org/dist/Locale-Maketext-Simple/&gt;</p> </dd> 
<dt>libintl-perl</dt> 
<dd>&lt;http://search.cpan.org/dist/libintl-perl/lib/Locale/Messages.pm&gt; <p>&lt;http://search.cpan.org/dist/libintl-perl/lib/Locale/TextDomain.pm&gt;</p> </dd>
</dl>
<p><i>Numbers</i></p>
<dl> 
<dt>Number::Format</dt> 
<dd>&lt;http://search.cpan.org/dist/Number-Format/&gt;</dd>
</dl> <h3>Tools</h3>
<dl> 
<dt>GNU gettext utilities</dt> 
<dd>&lt;http://www.gnu.org/software/gettext/&gt; <p>&lt;http://www.gnu.org/software/gettext/manual/html_chapter/gettext.html&gt;</p> <p>&lt;http://gnuwin32.sourceforge.net/packages/gettext.htm&gt;</p> </dd> 
<dt>gtranslator</dt> 
<dd>Translation tool for Gnome. Supports gettext catalogs. <p>&lt;http://gtranslator.sourceforge.net/&gt;</p> </dd> 
<dt>Ini Translator</dt> 
<dd>Translation tool for Windows 98/Me/XP/2000. Supports several formats, including gettext catalogs. <p>&lt;http://initranslator.sourceforge.net/&gt;</p> </dd> 
<dt>KBabel</dt> 
<dd>Translation tool for KDE. Supports gettext catalogs. <p>&lt;http://i18n.kde.org/tools/kbabel/&gt;</p> </dd> 
<dt>LocFactory Editor</dt> 
<dd>Translation tool for Mac OS X. Supports sevral formats, including gettext catalogs. <p>&lt;http://www.triplespin.com/en/products/locfactoryeditor.html&gt;</p> </dd> 
<dt>poEdit</dt> 
<dd>A cross-platform gettext catalogs editor. <p>&lt;http://www.poedit.org/&gt;</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;ch@ngmedia.com&quot;</p> <h2>COPYRIGHT</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
