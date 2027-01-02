---
title: "Alt(3)"
name: "alt"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alt/"
description: "Alt – Alternate Module Implementations"
---

<p>Alt – Alternate Module Implementations</p> <h2>SYNOPSIS</h2>
<pre><code>    PERL_ALT_INSTALL=OVERWRITE cpanm Alt::IO::All::Redux</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Alt::&quot; is the namespace for alternate implementations of CPAN modules.</p>
<p>The purpose of the Alt module is to provide documentation explaining the Alt concept, how it works, and guidelines for using it well.</p> <h2>THE PROBLEM</h2>
<p>For a given piece of software, CPAN only allows for one implementation of a given module/distribution name.</p>
<p>GitHub on the other hand, is not limited this way. Any author can make a fork, since GitHub repos are namespaced by author id.</p>
<p>On CPAN, even the author(s) of the module in question is limited by this, as they cannot release newer or older forks of their code, without introducing a new name.</p> <h2>THE SOLUTION</h2>
<p>A module &quot;Foo::Bar&quot; is distributed on CPAN as &quot;Foo-Bar&quot;. It may have submodules like &quot;Foo::Bar::Baz&quot;.</p>
<p>To make an alternate CPAN version, leave everything exactly the same, except distribute the new version as &quot;Alt-Foo-Bar-AltIdentifier&quot;.</p>
<p>When a user installs your module like so:</p>

<pre>    PERL_ALT_INSTALL=OVERWRITE cpanm Alt::Foo::Bar::better
</pre>
<p>they will get your version of the Foo::Bar framework (Foo::Bar, Foo::Bar::Baz).</p>
<p>Obviously, this completely overlays the old Foo::Bar install, but that's the whole idea. The user isn't surprised by this because they just asked for an <b>Alt</b>ernate implementation. If they don't like it, they can simply reinstall the original Foo-Bar, or try some other alternate.</p> <h2>ALT BEST PRACTICES</h2>
<p>This idea is new, and the details should be sorted out through proper discussions. Pull requests welcome.</p>
<p>Here are the basic guidelines for best using the Alt namespace:</p>
<dl> 
<dt>Name Creation</dt> 
<dd>Names for alternate modules should be minted like this:  <pre>    &quot;Alt-$Original_Dist_Name-$phrase&quot;
    </pre> <p>For instance, if MSTROUT wants to make an alternate IO-All distribution to have it be Moo-based, he might call it:</p>  <pre>    Alt-IO-All-Moo
    </pre> <p>He might also just call it:</p>  <pre>    Alt-IO-All-MSTROUT
    </pre> <p>By having 'Alt' at the start, it guarantees that it does not mess with future IO::All development. The &quot;phrase&quot; at the end can be anything unique to CPAN, but should describe the spirit of the alternate. If the alternate is meant to be short-lived, it can just be the author's CPAN id.</p> </dd> 
<dt>Makefile.PL Changes</dt> 
<dd>Due to experience with &lt;http://cpantesters.org/&gt; problems, it is important to make your Alt module <b>not</b> install without explicit direction. You can accomplish this easily in a Makefile.PL, with something like this:  <pre>    my $alt = $ENV{PERL_ALT_INSTALL} || '';
    $WriteMakefileArgs{DESTDIR} =
      $alt ? $alt eq 'OVERWRITE' ? '' : $alt : 'no-install-alt';
    </pre> <p>Similar techniques should be available for other module release frameworks.</p> </dd> 
<dt>Module for CPAN Indexing</dt> 
<dd>You will need to provide a module like &quot;Alt::IO::All::MSTROUT&quot; so that CPAN will index something that can cause your distribution to get installed by people:  <pre>    PERL_ALT_INSTALL=OVERWRITE cpanm Alt::IO::All::MSTROUT
    </pre> <p>Since you are adding this module, you should add some doc to it explaining your alternate version's improvements.</p> <p>The Alt:: module can be as simple as this:</p>  <pre>    package Alt::IO::All::MSTROUT;
    our $VERSION = '0.01';
    </pre> </dd> 
<dt>no_index</dt> 
<dd>It is important to use the &quot;no_index&quot; directive on the modules you are providing an alternates for. This is especially important if you are the author of the original, as PAUSE will reindex CPAN to your Alt- version which defeats the purpose. Even if you are not the same author, it will make your index reports not show failures.</dd> 
<dt>Versioning</dt> 
<dd>It is important to not declare a $VERSION in any of the modules that you are providing alternates for. This will help ensure that your alternate module does not satisfy the version requirements for something that wants the real module. <p>If you want to depend on the alternate versions, then set the dependency on the &quot;Alt::&quot; module.</p> <p>NOTE: If you provide an alternate Foo::Bar (with no VERSION) it <b>will</b> <br/> satisfy the version requirements for someone who requires &quot;Foo::Bar =&gt; 0&quot;. In a sense, depending on version 0 means that <br/> alternates are OK.</p> </dd> 
<dt>&quot;use&quot; the Alt</dt> 
<dd>You should add this line to your alternate modules:  <pre>    use Alt::IO::All::MSTROUT;
    </pre> <p>That way the Alt:: module gets loaded any time you &quot;use IO::All&quot; (with the alternate version installed). This gives debugging clues since the Alt:: module is now in %INC.</p> </dd> 
<dt>Other Concerns</dt> 
<dd>If you have em, I(ngy) would like to know them. Discuss on #toolchain on irc.perl.org for now.</dd>
</dl> <h2>WHENCE ALT?</h2>
<p>The Alt- concept was thought up by Ingy as he tried to figure out how to revamp the somewhat popular IO::All and YAML.pm modules. Alternates can now be released and alpha/beta tested, while the originals remain stable.</p>
<p>When Alt-IO-All-new is &quot;community approved&quot; it can replace IO-All. If people want the old code, they can can install Alt-IO-All-old.</p> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2012-2014. Ingy döt Net.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
