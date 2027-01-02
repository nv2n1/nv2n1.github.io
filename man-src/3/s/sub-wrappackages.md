---
title: "Sub::WrapPackages(3)"
name: "sub-wrappackages"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-wrappackages/"
description: "Sub::WrapPackages – add pre- and post-execution wrappers around all the subroutines in packages or around individual subs"
---

<p>Sub::WrapPackages – add pre- and post-execution wrappers around all the subroutines in packages or around individual subs</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::WrapPackages
        packages =&gt; [qw(Foo Bar Baz::*)],   # wrap all subs in Foo and Bar
                                            #   and any Baz::* packages
        subs     =&gt; [qw(Barf::a, Barf::b)], # wrap these two subs as well
        wrap_inherited =&gt; 1,                # and wrap any methods
                                            #   inherited by Foo, Bar, or
                                            #   Baz::*
        except   =&gt; qr/::w[oi]bble$/,       # but don't wrap any sub called
                                            #   wibble or wobble
        pre      =&gt; sub {
            print "called $_[0] with params ".
              join(', ', @_[1..$#_])."\n";
        },
        post     =&gt; sub {
            print "$_[0] returned $_[1]\n";
        };</code></pre><h2>COMPATIBILITY</h2>
<p>While this module does broadly the same job as the 1.x versions did, the interface may have changed incompatibly. Sorry. Hopefully it'll be more maintainable and slightly less crazily magical. Also, <b>caller()</b> should now work properly, ignoring wrappings.</p> <h2>DESCRIPTION</h2>
<p>This module installs pre- and post- execution subroutines for the subroutines or packages you specify. The pre-execution subroutine is passed the wrapped subroutine's name and all its arguments. The post-execution subroutine is passed the wrapped sub's name and its results.</p>
<p>The return values from the pre- and post- subs are ignored, and they are called in the same context (void, scalar or list) as the calling code asked for.</p>
<p>Normal usage is to pass a bunch of parameters when the module is used. However, you can also call Sub::WrapPackages::wrapsubs with the same parameters.</p> <h2>PARAMETERS</h2>
<p>Either pass parameters on loading the module, as above, or pass them to ...</p> <h3>the wrapsubs subroutine</h3>
<dl> 
<dt>the subs arrayref</dt> 
<dd>In the synopsis above, you will see two named parameters, &quot;subs&quot; and &quot;packages&quot;. Any subroutine mentioned in &quot;subs&quot; will be wrapped. Any subroutines mentioned in 'subs' must already exist - ie their modules must be loaded - at the time you try to wrap them.</dd> 
<dt>the packages arrayref</dt> 
<dd>Any package mentioned here will have all its subroutines wrapped, including any that it imports at load-time. Packages can be loaded in any order - they don't have to already be loaded for Sub::WrapPackages to work its magic. <p>You can specify wildcard packages. Anything ending in ::* is assumed to be such. For example, if you specify Orchard::Tree::*, then that matches Orchard::Tree, Orchard::Tree::Pear, Orchard::Apple::KingstonBlack etc, but not - of course - Pine::Tree or My::Orchard::Tree.</p> <p>Note, however, that if a module exports a subroutine at load-time using &quot;import&quot; then that sub will be wrapped in the exporting module but not in the importing module. This is because <b>import()</b> runs before we get a chance to fiddle with things. Sorry.</p> <p>Deferred wrapping of subs in packages that aren't yet loaded works via a subroutine inserted in @INC. This means that if you mess around with @INC, eg by inserting a directoy at the beginning of the path, the magic might not get a chance to run. If you &quot;use lib&quot; to mess with @INC though, it should work, as I've over-ridden lib's <b>import()</b> method. That said, code this funky has no right to work. Use with caution!</p> </dd> 
<dt>wrap_inherited</dt> 
<dd>In conjunction with the &quot;packages&quot; arrayref, this wraps all calls to inherited methods made through those packages. If you call those methods directly in the superclass then they are not affected - unless they're wrapped in the superclass of course.</dd> 
<dt>pre and post</dt> 
<dd>References to the subroutines you want to use as wrappers.</dd> 
<dt>except</dt> 
<dd>A regex, any subroutine whose fully-qualified name (ie including the package name) matches this will not be wrapped.</dd> 
<dt>debug</dt> 
<dd>This exists, but probably isn't of much use unless you want to hack on Sub::WrapPackage's guts.</dd>
</dl> <h2>BUGS</h2>
<p>AUTOLOAD and DESTROY are not treated as being special. I'm not sure whether they should be or not.</p>
<p>If you use wrap_inherited but classes change their inheritance tree at run-time, then very bad things will happen. VERY BAD THINGS. So don't do that. You shouldn't be doing that anyway. Mind you, you shouldn't be doing the things that this module does either. BAD PROGRAMMER, NO BIKKIT!</p>
<p>Bug reports should be made on Github or by email.</p> <h2>FEEDBACK</h2>
<p>I like to know who's using my code. All comments, including constructive criticism, are welcome. Please email me.</p> <h2>SOURCE CODE REPOSITORY</h2>
<p>&lt;git://github.com/DrHyde/perl-modules-Sub-WrapPackages.git&gt;</p> <h2>COPYRIGHT and LICENCE</h2>
<p>Copyright 2003-2009 David Cantrell &lt;<i>david@cantrell.org.uk</i>&gt;</p>
<p>This software is free-as-in-speech software, and may be used, distributed, and modified under the terms of either the GNU General Public Licence version 2 or the Artistic Licence. It's up to you which one you use. The full text of the licences can be found in the files GPL2.txt and ARTISTIC.txt, respectively.</p> <h2>THANKS TO</h2>
<p>Thanks to Tom Hukins for sending in a test case for the situation when a class and a subclass are both defined in the same file, and for prompting me to support inherited methods;</p>
<p>to Dagfinn Ilmari Mannsaker for help with the craziness for fiddling with modules that haven't yet been loaded;</p>
<p>to Lee Johnson for reporting a bug caused by perl 5.10's constant.pm being Far Too Clever, and providing a patch and test;</p>
<p>to Adam Trickett who thought this was a jolly good idea;</p>
<p>to Ed Summers, whose code for figgering out what functions a package contains I borrowed out of Acme::Voodoo;</p>
<p>and to Yanick Champoux for numerous readability improvements.</p>
