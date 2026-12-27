---
title: "SelfLoader(3)"
name: "selfloader"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selfloader/"
description: "SelfLoader – load functions only on demand"
---

<p>SelfLoader – load functions only on demand</p> <h2>SYNOPSIS</h2>
<pre><code>    package FOOBAR;
    use SelfLoader;
    ... (initializing code)
    __DATA__
    sub {....</code></pre><h2>DESCRIPTION</h2>
<p>This module tells its users that functions in the FOOBAR package are to be autoloaded from after the &quot;__DATA__&quot; token. See also &quot;Autoloading&quot; in perlsub.</p> <h3>The __DATA__ token</h3>
<p>The &quot;__DATA__&quot; token tells the perl compiler that the perl code for compilation is finished. Everything after the &quot;__DATA__&quot; token is available for reading via the filehandle FOOBAR::DATA, where FOOBAR is the name of the current package when the &quot;__DATA__&quot; token is reached. This works just the same as &quot;__END__&quot; does in package 'main', but for other modules data after &quot;__END__&quot; is not automatically retrievable, whereas data after &quot;__DATA__&quot; is. The &quot;__DATA__&quot; token is not recognized in versions of perl prior to 5.001m.</p>
<p>Note that it is possible to have &quot;__DATA__&quot; tokens in the same package in multiple files, and that the last &quot;__DATA__&quot; token in a given package that is encountered by the compiler is the one accessible by the filehandle. This also applies to &quot;__END__&quot; and main, i.e. if the 'main' program has an &quot;__END__&quot;, but a module 'require'd (_not_ 'use'd) by that program has a 'package main;' declaration followed by an '&quot;__DATA__&quot;', then the &quot;DATA&quot; filehandle is set to access the data after the &quot;__DATA__&quot; in the module, _not_ the data after the &quot;__END__&quot; token in the 'main' program, since the compiler encounters the 'require'd file later.</p> <h3>SelfLoader autoloading</h3>
<p>The <b>SelfLoader</b> works by the user placing the &quot;__DATA__&quot; token <i>after</i> perl code which needs to be compiled and run at 'require' time, but <i>before</i> subroutine declarations that can be loaded in later - usually because they may never be called.</p>
<p>The <b>SelfLoader</b> will read from the FOOBAR::DATA filehandle to load in the data after &quot;__DATA__&quot;, and load in any subroutine when it is called. The costs are the one-time parsing of the data after &quot;__DATA__&quot;, and a load delay for the _first_ call of any autoloaded function. The benefits (hopefully) are a speeded up compilation phase, with no need to load functions which are never used.</p>
<p>The <b>SelfLoader</b> will stop reading from &quot;__DATA__&quot; if it encounters the &quot;__END__&quot; token - just as you would expect. If the &quot;__END__&quot; token is present, and is followed by the token DATA, then the <b>SelfLoader</b> leaves the FOOBAR::DATA filehandle open on the line after that token.</p>
<p>The <b>SelfLoader</b> exports the &quot;AUTOLOAD&quot; subroutine to the package using the <b>SelfLoader</b>, and this loads the called subroutine when it is first called.</p>
<p>There is no advantage to putting subroutines which will _always_ be called after the &quot;__DATA__&quot; token.</p> <h3>Autoloading and package lexicals</h3>
<p>A 'my $pack_lexical' statement makes the variable $pack_lexical local _only_ to the file up to the &quot;__DATA__&quot; token. Subroutines declared elsewhere _cannot_ see these types of variables, just as if you declared subroutines in the package but in another file, they cannot see these variables.</p>
<p>So specifically, autoloaded functions cannot see package lexicals (this applies to both the <b>SelfLoader</b> and the Autoloader). The &quot;vars&quot; pragma provides an alternative to defining package-level globals that will be visible to autoloaded routines. See the documentation on <b>vars</b> in the pragma section of perlmod.</p> <h3>SelfLoader and AutoLoader</h3>
<p>The <b>SelfLoader</b> can replace the AutoLoader - just change 'use AutoLoader' to 'use SelfLoader' (though note that the <b>SelfLoader</b> exports the AUTOLOAD function - but if you have your own AUTOLOAD and are using the AutoLoader too, you probably know what you're doing), and the &quot;__END__&quot; token to &quot;__DATA__&quot;. You will need perl version 5.001m or later to use this (version 5.001 with all patches up to patch m).</p>
<p>There is no need to inherit from the <b>SelfLoader</b>.</p>
<p>The <b>SelfLoader</b> works similarly to the AutoLoader, but picks up the subs from after the &quot;__DATA__&quot; instead of in the 'lib/auto' directory. There is a maintenance gain in not needing to run AutoSplit on the module at installation, and a runtime gain in not needing to keep opening and closing files to load subs. There is a runtime loss in needing to parse the code after the &quot;__DATA__&quot;. Details of the <b>AutoLoader</b> and another view of these distinctions can be found in that module's documentation.</p> <h3>__DATA__, __END__, and the FOOBAR::DATA filehandle</h3>
<p>This section is only relevant if you want to use the &quot;FOOBAR::DATA&quot; together with the <b>SelfLoader</b>.</p>
<p>Data after the &quot;__DATA__&quot; token in a module is read using the FOOBAR::DATA filehandle. &quot;__END__&quot; can still be used to denote the end of the &quot;__DATA__&quot; section if followed by the token DATA - this is supported by the <b>SelfLoader</b>. The &quot;FOOBAR::DATA&quot; filehandle is left open if an &quot;__END__&quot; followed by a DATA is found, with the filehandle positioned at the start of the line after the &quot;__END__&quot; token. If no &quot;__END__&quot; token is present, or an &quot;__END__&quot; token with no DATA token on the same line, then the filehandle is closed.</p>
<p>The <b>SelfLoader</b> reads from wherever the current position of the &quot;FOOBAR::DATA&quot; filehandle is, until the EOF or &quot;__END__&quot;. This means that if you want to use that filehandle (and ONLY if you want to), you should either</p>
<p>1. Put all your subroutine declarations immediately after the &quot;__DATA__&quot; token and put your own data after those declarations, using the &quot;__END__&quot; token to mark the end of subroutine declarations. You must also ensure that the <b>SelfLoader</b> reads first by calling 'SelfLoader-&gt;<b>load_stubs()</b>;', or by using a function which is selfloaded;</p>
<p>or</p>
<p>2. You should read the &quot;FOOBAR::DATA&quot; filehandle first, leaving the handle open and positioned at the first line of subroutine declarations.</p>
<p>You could conceivably do both.</p> <h3>Classes and inherited methods</h3>
<p>For modules which are not classes, this section is not relevant. This section is only relevant if you have methods which could be inherited.</p>
<p>A subroutine stub (or forward declaration) looks like</p>

<pre>  sub stub;
</pre>
<p>i.e. it is a subroutine declaration without the body of the subroutine. For modules which are not classes, there is no real need for stubs as far as autoloading is concerned.</p>
<p>For modules which ARE classes, and need to handle inherited methods, stubs are needed to ensure that the method inheritance mechanism works properly. You can load the stubs into the module at 'require' time, by adding the statement 'SelfLoader-&gt;<b>load_stubs()</b>;' to the module to do this.</p>
<p>The alternative is to put the stubs in before the &quot;__DATA__&quot; token BEFORE releasing the module, and for this purpose the &quot;Devel::SelfStubber&quot; module is available. However this does require the extra step of ensuring that the stubs are in the module. If this is done I strongly recommend that this is done BEFORE releasing the module - it should NOT be done at install time in general.</p> <h2>Multiple packages and fully qualified subroutine names</h2>
<p>Subroutines in multiple packages within the same file are supported - but you should note that this requires exporting the &quot;SelfLoader::AUTOLOAD&quot; to every package which requires it. This is done automatically by the <b>SelfLoader</b> when it first loads the subs into the cache, but you should really specify it in the initialization before the &quot;__DATA__&quot; by putting a 'use SelfLoader' statement in each package.</p>
<p>Fully qualified subroutine names are also supported. For example,</p>

<pre>   __DATA__
   sub foo::bar {23}
   package baz;
   sub dob {32}
</pre>
<p>will all be loaded correctly by the <b>SelfLoader</b>, and the <b>SelfLoader</b> will ensure that the packages 'foo' and 'baz' correctly have the <b>SelfLoader</b> &quot;AUTOLOAD&quot; method when the data after &quot;__DATA__&quot; is first parsed.</p> <h2>AUTHOR</h2>
<p>&quot;SelfLoader&quot; is maintained by the perl5-porters. Please direct any questions to the canonical mailing list. Anything that is applicable to the CPAN release can be sent to its maintainer, though.</p>
<p>Author and Maintainer: The Perl5-Porters &lt;perl5-porters@perl.org&gt;</p>
<p>Maintainer of the CPAN release: Steffen Mueller &lt;smueller@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This package has been part of the perl core since the first release of perl5. It has been released separately to CPAN so older installations can benefit from bug fixes.</p>
<p>This package has the same copyright and license as the perl core:</p>
<p>Copyright (C) 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006 by Larry Wall and others</p>
<p>All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<dl> 
<dt>a)</dt> 
<dd>the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or</dd> 
<dt>b)</dt> 
<dd>the &quot;Artistic License&quot; which comes with this Kit.</dd>
</dl>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
<p>You should have received a copy of the Artistic License with this Kit, in the file named &quot;Artistic&quot;. If not, I'll be glad to provide one.</p>
<p>You should also have received a copy of the GNU General Public License along with this program in the file named &quot;Copying&quot;. If not, see &lt;https://www.gnu.org/licenses/&gt;.</p>
<p>For those of you that choose to use the GNU General Public License, my interpretation of the GNU General Public License is that no Perl script falls under the terms of the GPL unless you explicitly put said script under the terms of the GPL yourself. Furthermore, any object code linked with perl does not automatically fall under the terms of the GPL, provided such object code only adds definitions of subroutines and variables, and does not otherwise impair the resulting interpreter from executing any standard Perl script. I consider linking in C subroutines in this manner to be the moral equivalent of defining subroutines in the Perl language itself. You may sell such an object file as proprietary provided that you provide or offer to provide the Perl source, as specified by the GNU General Public License. (This is merely an alternate way of specifying input to the program.) You may also sell a binary produced by the dumping of a running Perl script that belongs to you, provided that you provide or offer to provide the Perl source as specified by the GPL. (The fact that a Perl interpreter and your code are in the same binary file is, in this case, a form of mere aggregation.) This is my interpretation of the GPL. If you still have concerns or difficulties understanding my intent, feel free to contact me. Of course, the Artistic License spells all this out for your protection, so you may prefer to use that.</p>
