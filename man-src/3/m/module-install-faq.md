---
title: "Module::Install::FAQ(3)"
name: "module-install-faq"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-faq/"
description: "Module::Install::FAQ – Frequently Asked Questions for Module::Install"
---

<p>Module::Install::FAQ – Frequently Asked Questions for Module::Install</p> <h2>DESCRIPTION</h2>
<p>Though Module::Install itself has a general FAQ section in the pod, it's more for advocacy. Here's an incomplete and growing list of the actual questions I have been frequently asked (or found on the net) about Module::Install.</p> <h3>Do I also have to update my CPAN modules every time Module::Install is updated?</h3>
<p>The point of Module::Install is let module authors take care of everything related to updating toolchains for the sake of module users. So, if you choose to use Module::Install, it's you who should update toolchains, i.e. Module::Install and other bundled modules. You should check if there's any significant change/fix in your toolchains. You should check if your toolchains go along with other tools users use to install your distributions, or with the systems users are in, or whatever that matters. In the end, you are expected to have much more knowledge and willingness than average users.</p>
<p>That being said, practically, you don't have to update your distributions if they are working well. But if you do find issues, please update your distributions, even when you have nothing to change in your own modules. Module::Install is not only a tool to write better, but also a tool to encourage you to help others.</p> <h3>Do I really have to avoid <b>auto_install()</b>?</h3>
<p>Not at all, <b>using </b><b>auto_install()</b><b> is just fine</b>. While it indeed behaved erratically in older Module::Install versions, there have been no reported issues since mid-2009. As far as compatibility with various CPAN clients: several rather large projects on CPAN (including Catalyst and DBIx::Class), are using &quot;auto_install&quot; without any issues reported by their substantial userbases.</p>
<p>That said, if all you want to do is make it easy for a contributor to checkout your code and quickly install necessary dependencies, there are alternatives to &quot;auto_install&quot;.</p>
<p>If your CPAN module is new enough, you can pass a dot to the <b>cpan</b> command it provides, and it will install all the required distributions from the CPAN:</p>

<pre>  $ cpan .
</pre>
<p>The same is true for the <b>cpanm</b> command from App::cpanminus, with which you even can write like &quot;cpanm --installdeps .&quot;</p> <h3>Should I put an &quot;inc&quot; directory Module::Install automatically creates into a repository for my projects?</h3>
<p>Depends. If the repository is private and only for you, you usually don't want to put it in your repository to let you always use the latest Module::Install you have (the &quot;inc&quot; directory is recreated each time you run &quot;perl Makefile.PL&quot;).</p>
<p>If not, but you alone are the release manager and know what you have to do when you release, putting the &quot;inc&quot; directory into your repository may help other casual contributors, especially if you use minor (or private) non-core extensions in your Makefile.PL.</p>
<p>However, if you generously allow other people to release, or you're not so familiar with how Module::Install works and don't know what you have to do in the above situation, <b>don't</b> put it in the repository. It may be the cause of troubles including a wrong version in the &quot;META.yml&quot;.</p>
<p>If you feel sorry about the inconvenience for your fellow contributors, you may want to add explicitly &quot;use Module::Install::&lt;ExtensionYouWantToUse&gt;;&quot; after &quot;use inc::Module::Install;&quot; in your Makefile.PL. It doesn't do any harm, and it makes clear which extensions they need to install.</p> <h3>What're there in the &quot;inc&quot; directory?</h3>
<p>Module::Install puts its components (sometimes with extra modules) under the &quot;inc&quot; directory to be released with a distribution. Those modules will not be installed into your system, unless explicitly copied into somewhere. They are only used to help configuration, tests, and/or installation.</p>
<p>If there's no &quot;inc&quot; directory, Module::Install will automatically create it when you run &quot;perl Makefile.PL&quot;. And if that happens, a directory (as of this writing, &quot;.author&quot;) will also be created under the &quot;inc&quot; directory. If the &quot;.author&quot; directory exists, the &quot;inc&quot; directory will be recreated each time you run &quot;perl Makefile.PL&quot; to make sure everything you need is included and up-to-date. This &quot;.author&quot; directory will not be included in a distribution.</p> <h3>&quot;perl Makefile.PL&quot; doesn't work or does a strange behavior for me. Why?</h3>
<p>Module::Install uses an Autoloader magic to delegate command handling to the extensions in the &quot;inc&quot; directory. This works while everything is in order, but when it finds something it can't understands, it dies with a compile error, or does what you don't expect.</p>
<p>To prevent the latter strange behavior, Module::Install 0.96 and above dies when it tries to process unknown commands. In most cases (other than typos), these unknown commands are from non-core extensions on the CPAN, and they should hopefully have predictable names that you can easily tell from which extension they come, though some may be a bit hard to find.</p>
<p>If you are trying to contribute to some project, and having a trouble to run &quot;Makefile.PL&quot;, please contact the author of the project to learn what you have to install. If the distribution is already on the CPAN, you may also want to look into the MANIFEST file to see which extensions are included in the &quot;inc&quot; directory before you ask.</p>
<p>This usually does not happen in the user land as distributions that use Module::Install should have all the necessary extensions under the &quot;inc&quot; directory. If this should happen, that's most probably because the release manager shipped the distribution under a non-author mode. Please contact the author to fix the issue.</p> <h3>Why can't I do &lt;anything&gt; with Module::Install that I can do with ExtUtils::MakeMaker?</h3>
<p>Module::Install is just a wrapper of ExtUtils::MakeMaker. You can do almost everything you can do with ExtUtils::MakeMaker by passing arbitrary attributes to ExtUtils::MakeMaker in the backend via &quot;makemaker_args&quot; like this:</p>

<pre>  use inc::Module::Install;
  
  all_from 'lib/Foo/Bar.pm';
  
  makemaker_args(
    dist =&gt; { PREOP =&gt; '...' },
    PL_FILES =&gt; {'bin/foobar.PL' =&gt; 'bin/foobar'},
  );
  WriteAll;
</pre>
<p>However, by the singleton nature of Module::Install, it may fail to process Makefile.PLs in subdirectories correctly now, and you may need to override attributes explicitly in some cases where Module::Install provides other default values than ExtUtils::MakeMaker does. Please see also the ExtUtils::MakeMaker's pod for further instructions.</p> <h3>I added MyMakefile.PL to my distribution, but it doesn't work as I expected. Why?</h3>
<p>ExtUtils::MakeMaker (and Module::Build also) treats &quot;*.PL&quot; files in the top level directory as something special to generate other files. So, if you add something that has &quot;.PL&quot; extension like &quot;MyMakefile.PL&quot; in the top level directory, it also runs automatically when you run Makefile.PL.</p>
<p>If you don't like this behavior, use &quot;makemaker_args&quot; to pass an anonymous hash to &quot;PL_FILES&quot;.</p>

<pre>  makemaker_args(PL_FILES =&gt; {});
</pre> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Kenichi Ishigaki.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
