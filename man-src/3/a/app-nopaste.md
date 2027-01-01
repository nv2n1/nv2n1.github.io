---
title: "App::Nopaste(3)"
name: "app-nopaste"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste/"
description: "App::Nopaste – Easy access to any pastebin"
---

<p>App::Nopaste – Easy access to any pastebin</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::Nopaste 'nopaste';
    my $url = nopaste(q{
        perl -wle 'print "Prime" if (1 x shift) !~ /^1?$|^(11+?)\1+$/' [number]
    });
    # or on the command line:
    nopaste test.pl
    =&gt; http://pastebin.com/fcba51f</code></pre><h2>DESCRIPTION</h2>
<p>Pastebins (also known as nopaste sites) let you post text, usually code, for public viewing. They're used a lot in IRC channels to show code that would normally be too long to give directly in the channel (hence the name nopaste).</p>
<p>Each pastebin is slightly different. When one pastebin goes down (I'm looking at you, &lt;http://paste.husk.org&gt;), then you have to find a new one. And if you usually use a script to publish text, then it's too much hassle.</p>
<p>This module aims to smooth out the differences between pastebins, and provides redundancy: if one site doesn't work, it just tries a different one.</p>
<p>It's also modular: you only need to put on CPAN a App::Nopaste::Service::Foo module and anyone can begin using it.</p> <h2>INTERFACE</h2> <h3>CLI</h3>
<p>See the documentation in App::Nopaste::Command.</p> <h3>&quot;nopaste&quot;</h3>
<pre>    use App::Nopaste 'nopaste';
    my $url = nopaste(
        text =&gt; &quot;Full text to paste (the only mandatory argument)&quot;,
        desc =&gt; &quot;A short description of the paste&quot;,
        nick =&gt; &quot;Your nickname&quot;,
        lang =&gt; &quot;perl&quot;,
        chan =&gt; &quot;#moose&quot;,
        private =&gt; 1, # default: 0
        # this is the default, but maybe you want to do something different
        error_handler =&gt; sub {
            my ($error, $service) = @_;
            warn &quot;$service: $error&quot;;
        },
        warn_handler =&gt; sub {
            my ($warning, $service) = @_;
            warn &quot;$service: $warning&quot;;
        },
        # you may specify the services to use - but you don't have to
        services =&gt; [&quot;Shadowcat&quot;, &quot;Gist&quot;],
    );
    print $url if $url;
</pre>
<p>The &quot;nopaste&quot; function will return the URL of the paste on success, or &quot;undef&quot; on failure.</p>
<p>For each failure, the &quot;error_handler&quot; argument is invoked with the error message and the service that issued it.</p>
<p>For each warning, the &quot;warn_handler&quot; argument is invoked with the warning message and the service that issued it.</p> <h2>SEE ALSO</h2>
<p>WebService::NoPaste, WWW::Pastebin::PastebinCom::Create, Devel::REPL::Plugin::Nopaste</p>
<p>&lt;http://perladvent.org/2011/2011-12-14.html&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008- Shawn M Moore.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &lt;sartak@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Shawn M Moore &lt;code@sartak.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Thomas Sibley &lt;tsibley@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>François Gannaz &lt;francois.gannaz@silecs.info&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Kevin Falcone &lt;kevin@jibsheet.com&gt;</li> <li>Zoffix Znet &lt;cpan@zoffix.com&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li> <li>Dean Hamstead &lt;dean@fragfest.com.au&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Rafael Kitover &lt;rkitover@cpan.org&gt;</li> <li>Sergey Romanov &lt;complefor@rambler.ru&gt;</li> <li>Zakariyya Mughal &lt;zaki.mughal@gmail.com&gt;</li> <li>gregor herrmann &lt;gregoa@debian.org&gt;</li> <li>vti &lt;viacheslav.t@gmail.com&gt;</li> <li>Ævar Arnfjörð Bjarmason &lt;avarab@gmail.com&gt;</li> <li>Сергей Романов &lt;sromanov@cpan.org&gt;</li> <li>Andrew Rodland &lt;andrew@cleverdomain.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</li> <li>Dan Book &lt;grinnz@gmail.com&gt;</li> <li>Darian Anthony Patrick &lt;dap@darianpatrick.com&gt;</li> <li>David Bremner &lt;bremner@unb.ca&gt;</li> <li>David J. Shultz &lt;djshultz@gmail.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jason Mills &lt;jmmills@cpan.org&gt;</li> <li>John Goulah &lt;jgoulah@gmail.com&gt;</li> <li>Maximilian Gass &lt;mxey@ghosthacking.net&gt;</li> <li>Sebastian Paaske Tørholm &lt;Eckankar+github@gmail.com&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
