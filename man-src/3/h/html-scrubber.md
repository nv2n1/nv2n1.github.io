---
title: "HTML::Scrubber(3)"
name: "html-scrubber"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-scrubber/"
description: "HTML::Scrubber – Perl extension for scrubbing/sanitizing HTML"
---

<p>HTML::Scrubber – Perl extension for scrubbing/sanitizing HTML</p> <h2>VERSION</h2>
<p>version 0.19</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTML::Scrubber;
    my $scrubber = HTML::Scrubber-&gt;new( allow =&gt; [ qw[ p b i u hr br ] ] );
    print $scrubber-&gt;scrub('&lt;p&gt;&lt;b&gt;bold&lt;/b&gt; &lt;em&gt;missing&lt;/em&gt;&lt;/p&gt;');
    # output is: &lt;p&gt;&lt;b&gt;bold&lt;/b&gt; &lt;/p&gt;
    # more complex input
    my $html = q[
    &lt;style type="text/css"&gt; BAD { background: #666; color: #666;} &lt;/style&gt;
    &lt;script language="javascript"&gt; alert("Hello, I am EVIL!");    &lt;/script&gt;
    &lt;HR&gt;
        a   =&gt; &lt;a href=1&gt;link &lt;/a&gt;
        br  =&gt; &lt;br&gt;
        b   =&gt; &lt;B&gt; bold &lt;/B&gt;
        u   =&gt; &lt;U&gt; UNDERLINE &lt;/U&gt;
    ];
    print $scrubber-&gt;scrub($html);
    $scrubber-&gt;deny( qw[ p b i u hr br ] );
    print $scrubber-&gt;scrub($html);</code></pre><h2>DESCRIPTION</h2>
<p>If you want to &quot;scrub&quot; or &quot;sanitize&quot; html input in a reliable and flexible fashion, then this module is for you.</p>
<p>I wasn't satisfied with HTML::Sanitizer because it is based on HTML::TreeBuilder, so I thought I'd write something similar that works directly with HTML::Parser.</p> <h2>METHODS</h2>
<p>First a note on documentation: just study the EXAMPLE below. It's all the documentation you could need.</p>
<p>Also, be sure to read all the comments as well as How does it work?.</p>
<p>If you're new to perl, good luck to you.</p> <h3>new</h3>
<pre>    my $scrubber = HTML::Scrubber-&gt;new( allow =&gt; [ qw[ p b i u hr br ] ] );
</pre>
<p>Build a new HTML::Scrubber. The arguments are the initial values for the following directives:-</p>
<ul> <li>default</li> <li>allow</li> <li>deny</li> <li>rules</li> <li>process</li> <li>comment</li>
</ul> <h3>comment</h3>
<pre>    warn &quot;comments are  &quot;, $p-&gt;comment ? 'allowed' : 'not allowed';
    $p-&gt;comment(0);  # off by default
</pre> <h3>process</h3>
<pre>    warn &quot;process instructions are  &quot;, $p-&gt;process ? 'allowed' : 'not allowed';
    $p-&gt;process(0);  # off by default
</pre> <h3>script</h3>
<pre>    warn &quot;script tags (and everything in between) are supressed&quot;
        if $p-&gt;script;      # off by default
    $p-&gt;script( 0 || 1 );
</pre>
<p><b>**</b> Please note that this is implemented using HTML::Parser's &quot;ignore_elements&quot; function, so if &quot;script&quot; is set to true, all script tags encountered will be validated like all other tags.</p> <h3>style</h3>
<pre>    warn &quot;style tags (and everything in between) are supressed&quot;
        if $p-&gt;style;       # off by default
    $p-&gt;style( 0 || 1 );
</pre>
<p><b>**</b> Please note that this is implemented using HTML::Parser's &quot;ignore_elements&quot; function, so if &quot;style&quot; is set to true, all style tags encountered will be validated like all other tags.</p> <h3>allow</h3>
<pre>    $p-&gt;allow(qw[ t a g s ]);
</pre> <h3>deny</h3>
<pre>    $p-&gt;deny(qw[ t a g s ]);
</pre> <h3>rules</h3>
<pre>    $p-&gt;rules(
        img =&gt; {
            src =&gt; qr{^(?!http://)}i, # only relative image links allowed
            alt =&gt; 1,                 # alt attribute allowed
            '*' =&gt; 0,                 # deny all other attributes
        },
        a =&gt; {
            href =&gt; sub { ... },      # check or adjust with a callback
        },
        b =&gt; 1,
        ...
    );
</pre>
<p>Updates a set of attribute rules. Each rule can be 1/0, a regular expression or a callback. Values longer than 1 char are treated as regexps. The callback is called with the following arguments: the current object, tag name, attribute name, and attribute value; the callback should return an empty list to drop the attribute, &quot;undef&quot; to keep it without a value, or a new scalar value.</p> <h3>default</h3>
<pre>    print &quot;default is &quot;, $p-&gt;default();
    $p-&gt;default(1);      # allow tags by default
    $p-&gt;default(
        undef,           # don't change
        {                # default attribute rules
            '*' =&gt; 1,    # allow attributes by default
        }
    );
</pre> <h3>scrub_file</h3>
<pre>    $html = $scrubber-&gt;scrub_file('foo.html');   ## returns giant string
    die &quot;Eeek $!&quot; unless defined $html;  ## opening foo.html may have failed
    $scrubber-&gt;scrub_file('foo.html', 'new.html') or die &quot;Eeek $!&quot;;
    $scrubber-&gt;scrub_file('foo.html', *STDOUT)
        or die &quot;Eeek $!&quot;
            if fileno STDOUT;
</pre> <h3>scrub</h3>
<pre>    print $scrubber-&gt;scrub($html);  ## returns giant string
    $scrubber-&gt;scrub($html, 'new.html') or die &quot;Eeek $!&quot;;
    $scrubber-&gt;scrub($html', *STDOUT)
        or die &quot;Eeek $!&quot;
            if fileno STDOUT;
</pre>
<p><i>default</i> handler, used by both &quot;_scrub&quot; and &quot;_scrub_fh&quot;. Moved all the common code (basically all of it) into a single routine for ease of maintenance.</p>
<p><i>default</i> handler, does the scrubbing if we're scrubbing out to a file. Now calls &quot;_scrub_str&quot; and pushes that out to a file.</p>
<p><i>default</i> handler, does the scrubbing if we're returning a giant string. Now calls &quot;_scrub_str&quot; and appends that to the output string.</p> <h2>How does it work?</h2>
<p>When a tag is encountered, HTML::Scrubber allows/denies the tag using the explicit rule if one exists.</p>
<p>If no explicit rule exists, Scrubber applies the default rule.</p>
<p>If an explicit rule exists, but it's a simple <b>rule</b>(1), then the default attribute rule is applied.</p> <h3>EXAMPLE</h3>
<pre>    #!/usr/bin/perl -w
    use HTML::Scrubber;
    use strict;
    my @allow = qw[ br hr b a ];
    my @rules = (
        script =&gt; 0,
        img    =&gt; {
            src =&gt; qr{^(?!http://)}i,    # only relative image links allowed
            alt =&gt; 1,                    # alt attribute allowed
            '*' =&gt; 0,                    # deny all other attributes
        },
    );
    my @default = (
        0 =&gt;                             # default rule, deny all tags
            {
            '*'    =&gt; 1,                             # default rule, allow all attributes
            'href' =&gt; qr{^(?:http|https|ftp)://}i,
            'src'  =&gt; qr{^(?:http|https|ftp)://}i,
            #   If your perl doesn't have qr
            #   just use a string with length greater than 1
            'cite'        =&gt; '(?i-xsm:^(?:http|https|ftp):)',
            'language'    =&gt; 0,
            'name'        =&gt; 1,                                 # could be sneaky, but hey ;)
            'onblur'      =&gt; 0,
            'onchange'    =&gt; 0,
            'onclick'     =&gt; 0,
            'ondblclick'  =&gt; 0,
            'onerror'     =&gt; 0,
            'onfocus'     =&gt; 0,
            'onkeydown'   =&gt; 0,
            'onkeypress'  =&gt; 0,
            'onkeyup'     =&gt; 0,
            'onload'      =&gt; 0,
            'onmousedown' =&gt; 0,
            'onmousemove' =&gt; 0,
            'onmouseout'  =&gt; 0,
            'onmouseover' =&gt; 0,
            'onmouseup'   =&gt; 0,
            'onreset'     =&gt; 0,
            'onselect'    =&gt; 0,
            'onsubmit'    =&gt; 0,
            'onunload'    =&gt; 0,
            'src'         =&gt; 0,
            'type'        =&gt; 0,
            }
    );
    my $scrubber = HTML::Scrubber-&gt;new();
    $scrubber-&gt;allow(@allow);
    $scrubber-&gt;rules(@rules);    # key/value pairs
    $scrubber-&gt;default(@default);
    $scrubber-&gt;comment(1);       # 1 allow, 0 deny
    ## preferred way to create the same object
    $scrubber = HTML::Scrubber-&gt;new(
        allow   =&gt; \@allow,
        rules   =&gt; \@rules,
        default =&gt; \@default,
        comment =&gt; 1,
        process =&gt; 0,
    );
    require Data::Dumper, die Data::Dumper::Dumper($scrubber) if @ARGV;
    my $it = q[
        &lt;?php   echo(&quot; EVIL EVIL EVIL &quot;); ?&gt;    &lt;!-- asdf --&gt;
        &lt;hr&gt;
        &lt;I FAKE=&quot;attribute&quot; &gt; IN ITALICS WITH FAKE=&quot;attribute&quot; &lt;/I&gt;&lt;br&gt;
        &lt;B&gt; IN BOLD &lt;/B&gt;&lt;br&gt;
        &lt;A NAME=&quot;evil&quot;&gt;
            &lt;A HREF=&quot;javascript:alert('die die die');&quot;&gt;HREF=JAVA &amp;lt;!&amp;gt;&lt;/A&gt;
            &lt;br&gt;
            &lt;A HREF=&quot;image/bigone.jpg&quot; ONMOUSEOVER=&quot;alert('die die die');&quot;&gt;
                &lt;IMG SRC=&quot;image/smallone.jpg&quot; ALT=&quot;ONMOUSEOVER JAVASCRIPT&quot;&gt;
            &lt;/A&gt;
        &lt;/A&gt; &lt;br&gt;
    ];
    print &quot;#original text&quot;, $/, $it, $/;
    print
        &quot;#scrubbed text (default &quot;, $scrubber-&gt;default(),    # no arguments returns the current value
        &quot; comment &quot;, $scrubber-&gt;comment(), &quot; process &quot;, $scrubber-&gt;process(), &quot; )&quot;, $/, $scrubber-&gt;scrub($it), $/;
    $scrubber-&gt;default(1);                                   # allow all tags by default
    $scrubber-&gt;comment(0);                                   # deny comments
    print
        &quot;#scrubbed text (default &quot;,
        $scrubber-&gt;default(),
        &quot; comment &quot;,
        $scrubber-&gt;comment(),
        &quot; process &quot;,
        $scrubber-&gt;process(),
        &quot; )&quot;, $/,
        $scrubber-&gt;scrub($it),
        $/;
    $scrubber-&gt;process(1);    # allow process instructions (dangerous)
    $default[0] = 1;          # allow all tags by default
    $default[1]-&gt;{'*'} = 0;   # deny all attributes by default
    $scrubber-&gt;default(@default);    # set the default again
    print
        &quot;#scrubbed text (default &quot;,
        $scrubber-&gt;default(),
        &quot; comment &quot;,
        $scrubber-&gt;comment(),
        &quot; process &quot;,
        $scrubber-&gt;process(),
        &quot; )&quot;, $/,
        $scrubber-&gt;scrub($it),
        $/;
</pre> <h3>FUN</h3>
<p>If you have Test::Inline (and you've installed HTML::Scrubber), try</p>

<pre>    pod2test Scrubber.pm &gt;scrubber.t
    perl scrubber.t
</pre> <h2>SEE ALSO</h2>
<p>HTML::Parser, Test::Inline.</p>
<p>The HTML::Sanitizer module is no longer available on CPAN.</p> <h2>VERSION REQUIREMENTS</h2>
<p>As of version 0.14 I have added a perl minimum version requirement of 5.8. This is basically due to failures on the smokers perl 5.6 installations - which appears to be down to installation mechanisms and requirements.</p>
<p>Since I don't want to spend the time supporting a version that is so old (and may not work for reasons on UTF support etc), I have added a &quot;use 5.008;&quot; to the main module.</p>
<p>If this is problematic I am very willing to accept patches to fix this up, although I do not personally see a good reason to support a release that has been obsolete for 13 years.</p> <h2>CONTRIBUTING</h2>
<p>If you want to contribute to the development of this module, the code is on GitHub &lt;http://github.com/nigelm/html-scrubber&gt;. You'll need a perl environment with Dist::Zilla, and if you're just getting started, there's some documentation on using Vagrant and Perlbrew here &lt;http://mrcaron.github.io/2015/03/06/Perl-CPAN-Pull-Request.html&gt;.</p>
<p>There is now a &quot;.perltidyrc&quot; and a &quot;.tidyallrc&quot; file within the repository for the standard perltidy settings used - I will apply these before new releases. Please do not let formatting prevent you from sending in patches etc - this can be sorted out as part of the release process. Info on &quot;tidyall&quot; can be found at &lt;https://metacpan.org/pod/distribution/Code-TidyAll/bin/tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Ruslan Zakirov &lt;Ruslan.Zakirov@gmail.com&gt;</li> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>D. H. &lt;podmaster@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Ruslan Zakirov, Nigel Metheringham, 2003-2004 D. H.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc HTML::Scrubber
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/HTML-Scrubber&gt;</p> </li> <li>Search CPAN <p>The default CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://search.cpan.org/dist/HTML-Scrubber&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=HTML-Scrubber&gt;</p> </li> <li>AnnoCPAN <p>The AnnoCPAN is a website that allows community annotations of Perl module documentation.</p> <p>&lt;http://annocpan.org/dist/HTML-Scrubber&gt;</p> </li> <li>CPAN Ratings <p>The CPAN Ratings is a website that allows community ratings and reviews of Perl modules.</p> <p>&lt;http://cpanratings.perl.org/d/HTML-Scrubber&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/HTML-Scrubber&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/H/HTML-Scrubber&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=HTML-Scrubber&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=HTML::Scrubber&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-html-scrubber at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=HTML-Scrubber&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/nigelm/html-scrubber&gt;</p>

<pre>  git clone https://github.com/nigelm/html-scrubber.git
</pre> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrei Vereha &lt;avereha@gmail.com&gt;</li> <li>Lee Johnson &lt;lee@givengain.ch&gt;</li> <li>Michael Caron &lt;michael.r.caron@gmail.com&gt;</li> <li>Michael Caron &lt;mrcaron@users.noreply.github.com&gt;</li> <li>Nigel Metheringham &lt;nm9762github@muesli.org.uk&gt;</li> <li>Paul Cochrane &lt;paul@liekut.de&gt;</li> <li>Ruslan Zakirov &lt;ruz@bestpractical.com&gt;</li> <li>Sergey Romanov &lt;complefor@rambler.ru&gt;</li> <li>vagrant &lt;vagrant@precise64.(none)&gt;</li>
</ul>
