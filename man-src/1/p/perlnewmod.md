---

title: "perlnewmod(1)"
name: "perlnewmod"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlnewmod/"
description: "perlnewmod – preparing a new module for distribution"
---

<p>perlnewmod – preparing a new module for distribution</p> <h2>DESCRIPTION</h2>
<p>This document gives you some suggestions about how to go about writing Perl modules, preparing them for distribution, and making them available via CPAN.</p>
<p>One of the things that makes Perl really powerful is the fact that Perl hackers tend to want to share the solutions to problems they've faced, so you and I don't have to battle with the same problem again.</p>
<p>The main way they do this is by abstracting the solution into a Perl module. If you don't know what one of these is, the rest of this document isn't going to be much use to you. You're also missing out on an awful lot of useful code; consider having a look at perlmod, perlmodlib and perlmodinstall before coming back here.</p>
<p>When you've found that there isn't a module available for what you're trying to do, and you've had to write the code yourself, consider packaging up the solution into a module and uploading it to CPAN so that others can benefit.</p>
<p>You should also take a look at perlmodstyle for best practices in making a module.</p> <h3>Warning</h3>
<p>We're going to primarily concentrate on Perl-only modules here, rather than XS modules. XS modules serve a rather different purpose, and you should consider different things before distributing them - the popularity of the library you are gluing, the portability to other operating systems, and so on. However, the notes on preparing the Perl side of the module and packaging and distributing it will apply equally well to an XS module as a pure-Perl one.</p> <h3>What should I make into a module?</h3>
<p>You should make a module out of any code that you think is going to be useful to others. Anything that's likely to fill a hole in the communal library and which someone else can slot directly into their program. Any part of your code which you can isolate and extract and plug into something else is a likely candidate.</p>
<p>Let's take an example. Suppose you're reading in data from a local format into a hash-of-hashes in Perl, turning that into a tree, walking the tree and then piping each node to an Acme Transmogrifier Server.</p>
<p>Now, quite a few people have the Acme Transmogrifier, and you've had to write something to talk the protocol from scratch - you'd almost certainly want to make that into a module. The level at which you pitch it is up to you: you might want protocol-level modules analogous to Net::SMTP which then talk to higher level modules analogous to Mail::Send. The choice is yours, but you do want to get a module out for that server protocol.</p>
<p>Nobody else on the planet is going to talk your local data format, so we can ignore that. But what about the thing in the middle? Building tree structures from Perl variables and then traversing them is a nice, general problem, and if nobody's already written a module that does that, you might want to modularise that code too.</p>
<p>So hopefully you've now got a few ideas about what's good to modularise. Let's now see how it's done.</p> <h3>Step-by-step: Preparing the ground</h3>
<p>Before we even start scraping out the code, there are a few things we'll want to do in advance.</p>
<dl> 
<dt>Look around</dt> 
<dd>Dig into a bunch of modules to see how they're written. I'd suggest starting with Text::Tabs, since it's in the standard library and is nice and simple, and then looking at something a little more complex like File::Copy. For object oriented code, WWW::Mechanize or the &quot;Email::*&quot; modules provide some good examples. <p>These should give you an overall feel for how modules are laid out and written.</p> </dd> 
<dt>Check it's new</dt> 
<dd>There are a lot of modules on CPAN, and it's easy to miss one that's similar to what you're planning on contributing. Have a good plough through &lt;https://metacpan.org&gt; and make sure you're not the one reinventing the wheel!</dd> 
<dt>Discuss the need</dt> 
<dd>You might love it. You might feel that everyone else needs it. But there might not actually be any real demand for it out there. If you're unsure about the demand your module will have, consider asking the &quot;module-authors@perl.org&quot; mailing list (send an email to &quot;module-authors-subscribe@perl.org&quot; to subscribe; see &lt;https://lists.perl.org/list/module-authors.html&gt; for more information and a link to the archives).</dd> 
<dt>Choose a name</dt> 
<dd>Perl modules included on CPAN have a naming hierarchy you should try to fit in with. See perlmodlib for more details on how this works, and browse around CPAN and the modules list to get a feel of it. At the very least, remember this: modules should be title capitalised, (This::Thing) fit in with a category, and explain their purpose succinctly.</dd> 
<dt>Check again</dt> 
<dd>While you're doing that, make really sure you haven't missed a module similar to the one you're about to write. <p>When you've got your name sorted out and you're sure that your module is wanted and not currently available, it's time to start coding.</p> </dd>
</dl> <h3>Step-by-step: Making the module</h3>
<dl> 
<dt>Start with <i>module-starter</i> or <i>h2xs</i></dt> 
<dd>The <i>module-starter</i> utility is distributed as part of the Module::Starter CPAN package. It creates a directory with stubs of all the necessary files to start a new module, according to recent &quot;best practice&quot; for module development, and is invoked from the command line, thus:  <pre>    module-starter --module=Foo::Bar \
       --author=&quot;Your Name&quot; --email=yourname@cpan.org
    </pre> <p>If you do not wish to install the Module::Starter package from CPAN, <i>h2xs</i> is an older tool, originally intended for the development of XS modules, which comes packaged with the Perl distribution.</p> <p>A typical invocation of h2xs for a pure Perl module is:</p>  <pre>    h2xs -AX --skip-exporter --use-new-tests -n Foo::Bar
    </pre> <p>The &quot;-A&quot; omits the Autoloader code, &quot;-X&quot; omits XS elements, &quot;--skip-exporter&quot; omits the Exporter code, &quot;--use-new-tests&quot; sets up a modern testing environment, and &quot;-n&quot; specifies the name of the module.</p> </dd> 
<dt>Use strict and warnings</dt> 
<dd>A module's code has to be warning and strict-clean, since you can't guarantee the conditions that it'll be used under. Besides, you wouldn't want to distribute code that wasn't warning or strict-clean anyway, right?</dd> 
<dt>Use Carp</dt> 
<dd>The Carp module allows you to present your error messages from the caller's perspective; this gives you a way to signal a problem with the caller and not your module. For instance, if you say this:  <pre>    warn &quot;No hostname given&quot;;
    </pre> <p>the user will see something like this:</p>  <pre> No hostname given at
 /usr/local/lib/perl5/site_perl/5.6.0/Net/Acme.pm line 123.
    </pre> <p>which looks like your module is doing something wrong. Instead, you want to put the blame on the user, and say this:</p>  <pre>    No hostname given at bad_code, line 10.
    </pre> <p>You do this by using Carp and replacing your &quot;warn&quot;s with &quot;carp&quot;s. If you need to &quot;die&quot;, say &quot;croak&quot; instead. However, keep &quot;warn&quot; and &quot;die&quot; in place for your sanity checks - where it really is your module at fault.</p> </dd> 
<dt>Use Exporter - wisely!</dt> 
<dd>Exporter gives you a standard way of exporting symbols and subroutines from your module into the caller's namespace. For instance, saying &quot;use Net::Acme qw(&amp;frob)&quot; would import the &quot;frob&quot; subroutine. <p>The package variable @EXPORT will determine which symbols will get exported when the caller simply says &quot;use Net::Acme&quot; - you will hardly ever want to put anything in there. @EXPORT_OK, on the other hand, specifies which symbols you're willing to export. If you do want to export a bunch of symbols, use the %EXPORT_TAGS and define a standard export set - look at Exporter for more details.</p> </dd> 
<dt>Use plain old documentation</dt> 
<dd>The work isn't over until the paperwork is done, and you're going to need to put in some time writing some documentation for your module. &quot;module-starter&quot; or &quot;h2xs&quot; will provide a stub for you to fill in; if you're not sure about the format, look at perlpod for an introduction. Provide a good synopsis of how your module is used in code, a description, and then notes on the syntax and function of the individual subroutines or methods. Use Perl comments for developer notes and POD for end-user notes.</dd> 
<dt>Write tests</dt> 
<dd>You're encouraged to create self-tests for your module to ensure it's working as intended on the myriad platforms Perl supports; if you upload your module to CPAN, a host of testers will build your module and send you the results of the tests. Again, &quot;module-starter&quot; and &quot;h2xs&quot; provide a test framework which you can extend - you should do something more than just checking your module will compile. Test::Simple and Test::More are good places to start when writing a test suite.</dd> 
<dt>Write the <i>README</i></dt> 
<dd>If you're uploading to CPAN, the automated gremlins will extract the README file and place that in your CPAN directory. It'll also appear in the main <i>by-module</i> and <i>by-category</i> directories if you make it onto the modules list. It's a good idea to put here what the module actually does in detail.</dd> 
<dt>Write <i>Changes</i></dt> 
<dd>Add any user-visible changes since the last release to your <i>Changes</i> file.</dd>
</dl> <h3>Step-by-step: Distributing your module</h3>
<dl> 
<dt>Get a CPAN user ID</dt> 
<dd>Every developer publishing modules on CPAN needs a CPAN ID. Visit &quot;&lt;https://pause.perl.org/&gt;&quot;, select &quot;Request PAUSE Account&quot;, and wait for your request to be approved by the PAUSE administrators.</dd> 
<dt>Make the tarball</dt> 
<dd>Once again, &quot;module-starter&quot; or &quot;h2xs&quot; has done all the work for you. They produce the standard &quot;Makefile.PL&quot; you see when you download and install modules, and this produces a Makefile with a &quot;dist&quot; target.  <pre>    perl Makefile.PL &amp;&amp; make test &amp;&amp; make distcheck &amp;&amp; make dist
    </pre> <p>Once you've ensured that your module passes its own tests - always a good thing to make sure - you can &quot;make distcheck&quot; to make sure everything looks OK, followed by &quot;make dist&quot;, and the Makefile will hopefully produce you a nice tarball of your module, ready for upload.</p> </dd> 
<dt>Upload the tarball</dt> 
<dd>The email you got when you received your CPAN ID will tell you how to log in to PAUSE, the Perl Authors Upload SErver. From the menus there, you can upload your module to CPAN. <p>Alternatively you can use the <i>cpan-upload</i> script, part of the CPAN::Uploader distribution on CPAN.</p> </dd> 
<dt>Fix bugs!</dt> 
<dd>Once you start accumulating users, they'll send you bug reports. If you're lucky, they'll even send you patches. Welcome to the joys of maintaining a software project...</dd>
</dl> <h2>AUTHOR</h2>
<p>Simon Cozens, &quot;simon@cpan.org&quot;</p>
<p>Updated by Kirrily &quot;Skud&quot; Robert, &quot;skud@cpan.org&quot;</p> <h2>SEE ALSO</h2>
<p>perlmod, perlmodlib, perlmodinstall, h2xs, strict, Carp, Exporter, perlpod, Test::Simple, Test::More ExtUtils::MakeMaker, Module::Build, Module::Starter &lt;https://www.cpan.org/&gt;</p>
