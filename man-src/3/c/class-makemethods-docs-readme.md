---
title: "Class::MakeMethods::Docs::ReadMe(3)"
name: "class-makemethods-docs-readme"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-docs-readme/"
description: "Class::MakeMethods::Docs::ReadMe – About Class::MakeMethods"
---

<p>Class::MakeMethods::Docs::ReadMe – About Class::MakeMethods</p> <h2>DESCRIPTION</h2>
<p>This is an updated release of Class::MakeMethods, for distribution through CPAN.</p>
<p>This distribution includes the Class::MakeMethods::Template and Class::MakeMethods::Emulator modules which were packaged separately in some previous releases.</p> <h2>MOTIVATION</h2>
<p>By passing arguments to &quot;use Class::MakeMethods ...&quot; statements, you can select from a library of hundreds of common types of methods, which are dynamically installed as subroutines in your module, simplifying the code for your class.</p> <h2>DISTRIBUTION AND INSTALLATION</h2> <h3>Version</h3>
<p>This is Class::MakeMethods v1.010, intended for general use.</p>
<p>This module's CPAN registration should read:</p>

<pre>  Name            DSLIP  Description
  --------------  -----  ---------------------------------------------
  Class::
  ::MakeMethods   RdpOp  Generate common types of methods
</pre> <h3>Prerequisites</h3>
<p>In general, this module should work with Perl 5.003 or later, without requring any modules beyond the core Perl distribution.</p>
<p>The following optional feature may not be available on some platforms:</p>
<ul> <li>Class::MakeMethods::Attribute: The &quot;:MakeMethod&quot; subroutine attribute requires Perl version 5.6 and the Attribute::Handlers module (from CPAN).</li> <li>Class::MakeMethods::Template &quot;--lvalue&quot;: The lvalue modifier provided by the Template generator subclasses will only work on Perl version 5.6 or later.</li> <li>Some third-party tests used to check the compliance of Emulator modules require Test::More and will be automatically skipped on machines which do not have this installed.</li>
</ul> <h3>Installation</h3>
<p>You should be able to install this module using the CPAN shell interface:</p>

<pre>  perl -MCPAN -e 'install Class::MakeMethods'
</pre>
<p>Alternately, you may retrieve this package from CPAN or from the author's site:</p>
<ul> <li>http://search.cpan.org/~evo/</li> <li>http://www.cpan.org/modules/by-authors/id/E/EV/EVO</li> <li>http://www.evoscript.org/Class-MakeMethods/dist/</li>
</ul>
<p>After downloading the distribution, follow the normal procedure to unpack and install it, using the commands shown below or their local equivalents on your system:</p>

<pre>  tar xzf Class-MakeMethods-*.tar.gz
  cd Class-MakeMethods-*
  perl Makefile.PL
  make test &amp;&amp; sudo make install
</pre>
<p>Thanks to the kind generosity of other members of the Perl community, this distribution is also available repackaged in the FreeBSD &quot;ports&quot; and Linux RPM formats. This may simplify installation for some users, but be aware that these alternate distributions may lag a few versions behind the latest release on CPAN.</p>
<ul> <li>http://www.freebsd.org/cgi/ports.cgi?query=Class-MakeMethods</li> <li>http://www.rpmfind.net/linux/rpm2html/search.php?query=perl-Class-MakeMethods</li>
</ul> <h3>Tested Platforms</h3>
<p>This release has been tested successfully on the following platforms:</p>

<pre>  5.6.1 on darwin
</pre>
<p>Earlier releases have also tested OK on the following platforms:</p>

<pre>  IP30-R12000-irix
  OpenBSD.i386-openbsd
  i386-freebsd / i386-freebsd-thread-multi
  i386-linux
  i386-netbsd / i386-netbsd-thread-multi
  i586-linux / i586-linux-thread-multi-ld
  i686-linux / i686-pld-linux-thread-multi
  ia64-linux
  ppc-linux
  sparc-linux
  sparc-netbsd
  sun4-solaris
</pre>
<p>Some earlier versions failed to &quot;make test&quot; on MSWin32, although a forced installation would still work; that problem should be fixed in the most recent releases.</p>
<p>You may also review the current test results from CPAN-Testers:</p>
<dl> 
<dt>•</dt> 
<dd>http://testers.cpan.org/show/Class-MakeMethods.html</dd>
</dl> <h2>SUPPORT</h2> <h3>Release Status</h3>
<p>This module has been used in a variety of production systems and has been available on CPAN for over two years, with several other distributions dependent on it, so it would be fair to say that it is fully released.</p>
<p>However, while the commonly-used portions are well tested, some of the more obscure combinations of options are less so, and new bug reports do trickle in occasionally. If you do encounter any problems, please inform the author and I'll endeavor to patch them promptly.</p>
<p>Additional features have been outlined for future development, but the intent is support these by adding more options to the declaration interface, while maintaining backward compatibility.</p>
<p>See Class::MakeMethods::Docs::ToDo for other outstanding issues and development plans.</p> <h3>Support</h3>
<p>If you have questions or feedback about this module, please feel free to contact the author at the below address. Although there is no formal support program, I do attempt to answer email promptly.</p>
<p>I would be particularly interested in any suggestions towards improving the documentation and correcting any Perl-version or platform dependencies, as well as general feedback and suggested additions.</p>
<p>Bug reports that contain a failing test case are greatly appreciated, and suggested patches will be promptly considered for inclusion in future releases.</p>
<p>To report bugs via the CPAN web tracking system, go to &quot;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Class-MakeMethods&quot; or send mail to &quot;Dist=Class-MakeMethods#rt.cpan.org&quot;, replacing &quot;#&quot; with &quot;@&quot;.</p> <h3>Community</h3>
<p>If you've found this module useful or have feedback about your experience with it, consider sharing your opinion with other Perl users by posting your comment to CPAN's ratings system:</p>
<dl> 
<dt>•</dt> 
<dd>http://cpanratings.perl.org/rate/?distribution=Class-MakeMethods</dd>
</dl>
<p>For more general discussion, you may wish to post a message on PerlMonks or the comp.lang.perl.misc newsgroup:</p>
<ul> <li>http://www.perlmonks.org/index.pl?node=Seekers%20of%20Perl%20Wisdom</li> <li>http://groups.google.com/groups?group=comp.lang.perl.misc</li>
</ul> <h2>CREDITS AND COPYRIGHT</h2> <h3>Author</h3>
<p>Developed by Matthew Simon Cavalletto at Evolution Softworks. More free Perl software is available at &quot;www.evoscript.org&quot;.</p>
<p>You may contact the author directly at &quot;evo@cpan.org&quot; or &quot;simonm@cavalletto.org&quot;.</p> <h3>Feedback and Suggestions</h3>
<p>Thanks to the following people for bug reports, suggestions, and other feedback:</p>

<pre>  Martyn J. Pearce
  Scott R. Godin
  Ron Savage
  Jay Lawrence
  Adam Spiers
  Malcolm Cook
  Terrence Brannon
  Jared Rhine
  Peter Chen
  Mike Castle
</pre> <h3>Source Material</h3>
<p>This package was inspired by the ground-breaking original closure-generating method maker module:</p>

<pre>  Class::MethodMaker, by Peter Seibel.
</pre>
<p>Additional inspiration, cool tricks, and blocks of useful code for this module were extracted from the following CPAN modules:</p>

<pre>  Class::Accessor, by Michael G Schwern 
  Class::Contract, by Damian Conway
  Class::SelfMethods, by Toby Everett
</pre> <h3>Copyright</h3>
<p>Copyright 2002, 2003 Matthew Simon Cavalletto.</p>
<p>Portions copyright 1998, 1999, 2000, 2001 Evolution Online Systems, Inc.</p>
<p>Based on Class::MethodMaker, originally developed by Peter Seibel. Portions Copyright 1996 Organic Online. Portions Copyright 2000 Martyn J. Pearce.</p>
<p>Class::MakeMethods::Emulator::accessors is based on accessors. Portions by Steve Purkis.</p>
<p>Class::MakeMethods::Emulator::AccessorFast is based on Class::Accessor::Fast. Portions Copyright 2000 Michael G Schwern.</p>
<p>Class::MakeMethods::Emulator::Inheritable is based on Class::Data::Inheritable. Portions Copyright 2000 Damian Conway and Michael G Schwern.</p>
<p>Class::MakeMethods::Emulator::mcoder is based on mcoder. Portions Copyright 2003 by Salvador Fandiño.</p>
<p>Class::MakeMethods::Emulator::Singleton is based on Class::Singleton, by Andy Wardley. Portions Copyright 1998 Canon Research Centre Europe Ltd.</p>
<p>Class::MakeMethods::Utility::Ref is based on Ref.pm. Portions Copyright 1994 David Muir Sharnoff.</p> <h3>License</h3>
<p>You may use, modify, and distribute this software under the same terms as Perl.</p>
