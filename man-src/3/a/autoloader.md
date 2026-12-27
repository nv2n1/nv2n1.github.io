---
title: "AutoLoader(3)"
name: "autoloader"
section: "3"
letter: "a"
url: "/docs/linux/man/3-autoloader/"
description: "AutoLoader – load subroutines only on demand"
---

<p>AutoLoader – load subroutines only on demand</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use AutoLoader 'AUTOLOAD';   # import the default AUTOLOAD subroutine
    package Bar;
    use AutoLoader;              # don't import AUTOLOAD, define our own
    sub AUTOLOAD {
        ...
        $AutoLoader::AUTOLOAD = "...";
        goto &amp;AutoLoader::AUTOLOAD;
    }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>AutoLoader</b> module works with the <b>AutoSplit</b> module and the &quot;__END__&quot; token to defer the loading of some subroutines until they are used rather than loading them all at once.</p>
<p>To use <b>AutoLoader</b>, the author of a module has to place the definitions of subroutines to be autoloaded after an &quot;__END__&quot; token. (See perldata.) The <b>AutoSplit</b> module can then be run manually to extract the definitions into individual files <i>auto/funcname.al</i>.</p>
<p><b>AutoLoader</b> implements an AUTOLOAD subroutine. When an undefined subroutine in is called in a client module of <b>AutoLoader</b>, <b>AutoLoader</b>'s AUTOLOAD subroutine attempts to locate the subroutine in a file with a name related to the location of the file from which the client module was read. As an example, if <i>POSIX.pm</i> is located in <i>/usr/local/lib/perl5/POSIX.pm</i>, <b>AutoLoader</b> will look for perl subroutines <b>POSIX</b> in <i>/usr/local/lib/perl5/auto/POSIX/*.al</i>, where the &quot;.al&quot; file has the same name as the subroutine, sans package. If such a file exists, AUTOLOAD will read and evaluate it, thus (presumably) defining the needed subroutine. AUTOLOAD will then &quot;goto&quot; the newly defined subroutine.</p>
<p>Once this process completes for a given function, it is defined, so future calls to the subroutine will bypass the AUTOLOAD mechanism.</p> <h3>Subroutine Stubs</h3>
<p>In order for object method lookup and/or prototype checking to operate correctly even when methods have not yet been defined it is necessary to &quot;forward declare&quot; each subroutine (as in &quot;sub NAME;&quot;). See &quot;SYNOPSIS&quot; in perlsub. Such forward declaration creates &quot;subroutine stubs&quot;, which are place holders with no code.</p>
<p>The AutoSplit and <b>AutoLoader</b> modules automate the creation of forward declarations. The AutoSplit module creates an 'index' file containing forward declarations of all the AutoSplit subroutines. When the AutoLoader module is 'use'd it loads these declarations into its callers package.</p>
<p>Because of this mechanism it is important that <b>AutoLoader</b> is always &quot;use&quot;d and not &quot;require&quot;d.</p> <h3>Using <b>AutoLoader</b>'s AUTOLOAD Subroutine</h3>
<p>In order to use <b>AutoLoader</b>'s AUTOLOAD subroutine you <i>must</i> explicitly import it:</p>

<pre>    use AutoLoader 'AUTOLOAD';
</pre> <h3>Overriding <b>AutoLoader</b>'s AUTOLOAD Subroutine</h3>
<p>Some modules, mainly extensions, provide their own AUTOLOAD subroutines. They typically need to check for some special cases (such as constants) and then fallback to <b>AutoLoader</b>'s AUTOLOAD for the rest.</p>
<p>Such modules should <i>not</i> import <b>AutoLoader</b>'s AUTOLOAD subroutine. Instead, they should define their own AUTOLOAD subroutines along these lines:</p>

<pre>    use AutoLoader;
    use Carp;
    sub AUTOLOAD {
        my $sub = $AUTOLOAD;
        (my $constname = $sub) =~ s/.*:://;
        my $val = constant($constname, @_ ? $_[0] : 0);
        if ($! != 0) {
            if ($! =~ /Invalid/ || $!{EINVAL}) {
                $AutoLoader::AUTOLOAD = $sub;
                goto &amp;AutoLoader::AUTOLOAD;
            }
            else {
                croak &quot;Your vendor has not defined constant $constname&quot;;
            }
        }
        *$sub = sub { $val }; # same as: eval &quot;sub $sub { $val }&quot;;
        goto &amp;$sub;
    }
</pre>
<p>If any module's own AUTOLOAD subroutine has no need to fallback to the AutoLoader's AUTOLOAD subroutine (because it doesn't have any AutoSplit subroutines), then that module should not use <b>AutoLoader</b> at all.</p> <h3>Package Lexicals</h3>
<p>Package lexicals declared with &quot;my&quot; in the main block of a package using <b>AutoLoader</b> will not be visible to auto-loaded subroutines, due to the fact that the given scope ends at the &quot;__END__&quot; marker. A module using such variables as package globals will not work properly under the <b>AutoLoader</b>.</p>
<p>The &quot;vars&quot; pragma (see &quot;vars&quot; in perlmod) may be used in such situations as an alternative to explicitly qualifying all globals with the package namespace. Variables pre-declared with this pragma will be visible to any autoloaded routines (but will not be invisible outside the package, unfortunately).</p> <h3>Not Using AutoLoader</h3>
<p>You can stop using AutoLoader by simply</p>

<pre>        no AutoLoader;
</pre> <h3><b>AutoLoader</b> vs. <b>SelfLoader</b></h3>
<p>The <b>AutoLoader</b> is similar in purpose to <b>SelfLoader</b>: both delay the loading of subroutines.</p>
<p><b>SelfLoader</b> uses the &quot;__DATA__&quot; marker rather than &quot;__END__&quot;. While this avoids the use of a hierarchy of disk files and the associated open/close for each routine loaded, <b>SelfLoader</b> suffers a startup speed disadvantage in the one-time parsing of the lines after &quot;__DATA__&quot;, after which routines are cached. <b>SelfLoader</b> can also handle multiple packages in a file.</p>
<p><b>AutoLoader</b> only reads code as it is requested, and in many cases should be faster, but requires a mechanism like <b>AutoSplit</b> be used to create the individual files. ExtUtils::MakeMaker will invoke <b>AutoSplit</b> automatically if <b>AutoLoader</b> is used in a module source file.</p> <h3>Forcing AutoLoader to Load a Function</h3>
<p>Sometimes, it can be necessary or useful to make sure that a certain function is fully loaded by AutoLoader. This is the case, for example, when you need to wrap a function to inject debugging code. It is also helpful to force early loading of code before forking to make use of copy-on-write as much as possible.</p>
<p>Starting with AutoLoader 5.73, you can call the &quot;AutoLoader::autoload_sub&quot; function with the fully-qualified name of the function to load from its <i>.al</i> file. The behaviour is exactly the same as if you called the function, triggering the regular &quot;AUTOLOAD&quot; mechanism, but it does not actually execute the autoloaded function.</p> <h2>CAVEATS</h2>
<p>AutoLoaders prior to Perl 5.002 had a slightly different interface. Any old modules which use <b>AutoLoader</b> should be changed to the new calling style. Typically this just means changing a require to a use, adding the explicit 'AUTOLOAD' import if needed, and removing <b>AutoLoader</b> from @ISA.</p>
<p>On systems with restrictions on file name length, the file corresponding to a subroutine may have a shorter name that the routine itself. This can lead to conflicting file names. The <i>AutoSplit</i> package warns of these potential conflicts when used to split a module.</p>
<p>AutoLoader may fail to find the autosplit files (or even find the wrong ones) in cases where @INC contains relative paths, <b>and</b> the program does &quot;chdir&quot;.</p> <h2>SEE ALSO</h2>
<p>SelfLoader - an autoloader that doesn't use external files.</p> <h2>AUTHOR</h2>
<p>&quot;AutoLoader&quot; is maintained by the perl5-porters. Please direct any questions to the canonical mailing list. Anything that is applicable to the CPAN release can be sent to its maintainer, though.</p>
<p>Author and Maintainer: The Perl5-Porters &lt;perl5-porters@perl.org&gt;</p>
<p>Maintainer of the CPAN release: Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This package has been part of the perl core since the first release of perl5. It has been released separately to CPAN so older installations can benefit from bug fixes.</p>
<p>This package has the same copyright and license as the perl core:</p>

<pre>             Copyright (C) 1993, 1994, 1995, 1996, 1997, 1998, 1999,
        2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009,
        2011, 2012, 2013
        by Larry Wall and others
    
                            All rights reserved.
    
    This program is free software; you can redistribute it and/or modify
    it under the terms of either:
    
        a) the GNU General Public License as published by the Free
        Software Foundation; either version 1, or (at your option) any
        later version, or
    
        b) the &quot;Artistic License&quot; which comes with this Kit.
    
    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See either
    the GNU General Public License or the Artistic License for more details.
    
    You should have received a copy of the Artistic License with this
    Kit, in the file named &quot;Artistic&quot;.  If not, I'll be glad to provide one.
    
    You should also have received a copy of the GNU General Public License
    along with this program in the file named &quot;Copying&quot;. If not, write to the 
    Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston,
    MA 02110-1301, USA or visit their web page on the internet at
    http://www.gnu.org/copyleft/gpl.html.
    
    For those of you that choose to use the GNU General Public License,
    my interpretation of the GNU General Public License is that no Perl
    script falls under the terms of the GPL unless you explicitly put
    said script under the terms of the GPL yourself.  Furthermore, any
    object code linked with perl does not automatically fall under the
    terms of the GPL, provided such object code only adds definitions
    of subroutines and variables, and does not otherwise impair the
    resulting interpreter from executing any standard Perl script.  I
    consider linking in C subroutines in this manner to be the moral
    equivalent of defining subroutines in the Perl language itself.  You
    may sell such an object file as proprietary provided that you provide
    or offer to provide the Perl source, as specified by the GNU General
    Public License.  (This is merely an alternate way of specifying input
    to the program.)  You may also sell a binary produced by the dumping of
    a running Perl script that belongs to you, provided that you provide or
    offer to provide the Perl source as specified by the GPL.  (The
    fact that a Perl interpreter and your code are in the same binary file
    is, in this case, a form of mere aggregation.)  This is my interpretation
    of the GPL.  If you still have concerns or difficulties understanding
    my intent, feel free to contact me.  Of course, the Artistic License
    spells all this out for your protection, so you may prefer to use that.
</pre>
