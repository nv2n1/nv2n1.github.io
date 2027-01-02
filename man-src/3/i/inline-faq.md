---
title: "Inline::FAQ(3)"
name: "inline-faq"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inline-faq/"
description: "Inline-FAQ – The Inline FAQ"
---

<p>Inline-FAQ – The Inline FAQ</p> <h2>DESCRIPTION</h2>
<p>Welcome to the official Inline FAQ. In this case, <b>FAQ</b> means: <b>Formerly</b> <b>Answered Questions</b></p>
<p>This is a collection of old, long-winded emails that myself and others have sent to the Inline mailing list. (inline@perl.org) They have been reviewed and edited for general Inline edification. Some of them may be related to a specific language. They are presented here in a traditional FAQ layout.</p> <h2>GENERAL INLINE</h2>
<p>Since there is only a handful of content so far, all FAQs are currently under this heading.</p> <h3>How disposable is a &quot;.Inline&quot; or &quot;_Inline&quot; directory?</h3>
<p>I probably need to be more emphatic about the role of &quot;_Inline/&quot; cache directories. Since they are created automatically, they are completely disposable. I delete them all the time. And it is fine to have a different one for each project. In fact as long as you don't have &quot;~/.Inline/&quot; defined, Inline will create a new &quot;./_Inline&quot; directory (unless, you've done something to override this automatic process - such as using the DIRECTORY config option, or using the &quot;PERL_INLINE_DIRECTORY&quot; environment variable). You can move that to &quot;./.Inline&quot; and it will continue to work if you want togive it more longevity and hide it from view. There is a long complicated list of rules about how &quot;[_.]Inline/&quot; directories are used/created. But it was designed to give you the most flexibility/ease-of-use. Never be afraid to nuke 'em. They'll just pop right back next time they're needed. :)</p> <h3>What is the best way to package Inline code for CPAN?</h3>
<p>This distribution includes Inline::MakeMaker, described below, which takes special steps during the installation of your module to make sure the code gets compiled and installed, rather than compiled by users at runtime. But, users of your module need to install Inline and the language support module like Inline::CPP as prerequisites for your module.</p>
<p>A better way to distribute your module is with Inline::Module, which takes special steps to remove dependencies on Inline::* and convert it to a plain XS module during the construction of your distribution before you upload it to CPAN. It also integrates easily with Dist::Zilla and other modern authoring tools for a more streamlined authoring experience.</p> <h3>Whatever happened to the &quot;SITE_INSTALL&quot; option?</h3>
<p>&quot;SITE_INSTALL&quot; is gone. I was going to leave it in and change the semantics, but thought it better to remove it, so people wouldn't try to use it the old way. There is now &quot;_INSTALL_&quot; (but you're not supposed to know that :). It works magically through the use of Inline::MakeMaker. I explained this earlier but it's worth going through again because it's the biggest change for 0.40. Here's how to 'permanently' install an Inline extension (Inline based module) with 0.40:</p>
<dl> 
<dt>1.</dt> 
<dd>Create a module with Inline.</dd> 
<dt>2.</dt> 
<dd>Test it using the normal / local &quot;_Inline/&quot; cache.</dd> 
<dt>3.</dt> 
<dd>Create a Makefile.PL (like the one produced by h2xs)</dd> 
<dt>4.</dt> 
<dd>Change 'use ExtUtils::MakeMaker' to 'use Inline::MakeMaker'</dd> 
<dt>5.</dt> 
<dd>In the Makefile.PL's <b>WriteMakefile()</b> insert:  <pre>    CONFIGURE_REQUIRES  =&gt;  {
        'Inline::MakeMaker'     =&gt; 0.45,
        'ExtUtils::MakeMaker'   =&gt; 6.52,
    },
    </pre> <p>(See the &quot;Writing Modules with Inline&quot; section of Inline.pod for an explanation / elaboration.)</p> </dd> 
<dt>6.</dt> 
<dd>Change your 'use Inline C =&gt; DATA' to 'use Inline C =&gt; DATA =&gt; NAME =&gt; Foo</dd>
</dl>
<p>=&gt; VERSION =&gt; 1.23' + Make sure NAME matches your package name ('Foo'), or =&gt; begins with 'Foo::'. + If you want to quiet a harmless warning that will =&gt; appear when the module is loaded via &quot;require&quot;, do &quot;Inline-&gt;<b>init()</b>;&quot;. See =&gt; &quot;Writing Modules with Inline&quot; in the Inline pod for details. + Make sure =&gt; VERSION matches $Foo::VERSION. This must be a string (not a number) =&gt; matching &quot;/^\d\.\d\d$/&quot; + Do the perl / make / test / install dance =&gt; (thanks binkley :)</p>
<p>With Inline 0.41 (or thereabouts) you can skip steps 3 &amp; 4, and just say &quot;perl -MInline=INSTALL ./Foo.pm&quot;. This will work for non-Inline modules too. It will become the defacto standard (since there is no easy standard) way of installing a Perl module. It will allow Makefile.PL parameters &quot;perl -MInline=INSTALL ./Foo.pm - PREFIX=/home/ingy/perl&quot; and things like that. It will also make use of a MANIFEST if you provide one.</p> <h3>How do I create a binary distribution using Inline?</h3>
<p>I've figured out how to create and install a PPM binary distribution; with or without distributing the C code! And I've decided to share it with all of you :)</p>
<p>NOTE: Future versions of Inline will make this process a one line command. But <br/> for now just use this simple recipe.</p>
<p>The Inline 0.40 distribution comes with a sample extension module called Math::Simple. Theoretically you could distribute this module on CPAN. It has all the necessary support for installation. You can find it in &quot;Inline-0.40/modules/Math/Simple/&quot;. Here are the steps for converting this into a binary distribution <b>without</b> C source code.</p>
<p>NOTE: The recipient of this binary distribution will need to have the <br/> PPM.pm module installed. This module requires a lot of other CPAN <br/> modules. ActivePerl (available for Win32, Linux, and Solaris) has all <br/> of these bundled. While ActivePerl isn't required, it makes things (a <br/> lot) easier.</p>
<dl> 
<dt>1.</dt> 
<dd>cd &quot;Inline-0.40/Math/Simple/&quot;</dd> 
<dt>2.</dt> 
<dd>Divide Simple.pm into two files:  <pre>    ---8&lt;--- (Simple.pm)
    package Math::Simple;
    use strict;
    require Exporter;
    @Math::Simple::ISA = qw(Exporter);
    @Math::Simple::EXPORT = qw(add subtract);
    $Math::Simple::VERSION = '1.23';
    use Inline (C =&gt; 'src/Simple.c' =&gt;
                NAME =&gt; 'Math::Simple',
                VERSION =&gt; '1.23',
               );
    1;
    ---8&lt;---
    ---8&lt;--- (src/Simple.c)
    int add (int x, int y) {
        return x + y;
    }
    int subtract (int x, int y) {
        return x - y;
    }
    ---8&lt;---
    </pre> </dd> 
<dt>3.</dt> 
<dd>now you have the Perl in one file and the C in the other. The C code must be</dd>
</dl>
<p>in a subdirectory. + Note that I also changed the term 'DATA' to the name of the C file. This will work just as if the C were still inline. + Run 'perl Makefile.PL' + Run 'make test' + Get the MD5 key from &quot;blib/arch/auto/Math/Simple/Simple.inl&quot; + Edit &quot;blib/lib/Math/Simple.pm&quot;. Change &quot;src/Simple.c&quot; to &quot;02c61710cab5b659efc343a9a830aa73&quot; (the MD5 key)</p>
<dl> 
<dt>1.</dt> 
<dd>Run 'make ppd'</dd> 
<dt>2.</dt> 
<dd>Edit 'Math-Simple.ppd'. Fill in AUTHOR and ABSTRACT if you wish. Then</dd>
</dl>
<p>change:</p>

<pre>      &lt;CODEBASE HREF=&quot;&quot; /&gt;
    to
      &lt;CODEBASE HREF=&quot;Math-Simple.tar.gz&quot; /&gt;
</pre>
<dl> 
<dt>1.</dt> 
<dd>Run:  <pre>    tar cvf Math-Simple.tar blib
    gzip --best Math-Simple.tar
    </pre> </dd> 
<dt>2.</dt> 
<dd>Run:  <pre>    tar cvf Math-Simple-1.23.tar Math-Simple.ppd Math-Simple.tar.gz
    gzip --best Math-Simple-1.23.tar
    </pre> </dd> 
<dt>3.</dt> 
<dd>Distribute Math-Simple-1.23.tar.gz with the following instructions:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Run: <p>gzip -d Math-Simple-1.23.tar.gz tar xvzf Math-Simple-1.23.tar</p> </dd> 
<dt>2.</dt> 
<dd>Run 'ppm install Math-Simple.ppd'</dd> 
<dt>3.</dt> 
<dd>Delete Math-Simple.tar and Math-Simple.ppd.</dd> 
<dt>4.</dt> 
<dd>Test with: <p>perl -MMath::Simple -le 'print add(37, 42)'</p> </dd>
</dl> 
<p>That's it. The process should also work with zip instead of tar, but I haven't tried it.</p>
<p>The recipient of the binary must have Perl built with a matching architecture. Luckily, ppm will catch this.</p>
<p>For a binary dist <b>with</b> C source code, simply omit steps 2, 3, 6, and 7.</p>
<p>If this seems too hard, then in a future version you should be able to just type:</p>

<pre>    make ppm
</pre> <h3>Why does &quot;C/t/09parser.t&quot; fail on Cygwin ?</h3>
<p>It doesn't always fail on Cygwin, but if you find that it produces &quot;unable to remap .... to same address as parent&quot; errors during the build phase, then it's time for you to run rebaseall.</p>
<p>See &lt;http://cygwin.com/faq/faq-nochunks.html#faq.using.fixing-fork-failures&gt; and, if needed, seek further help from the Cygwin mailing list.</p>
