---
title: "Perl::Critic::Policy::Compatibility::PerlMinimumVersionAndWhy(3)"
name: "perl-critic-policy-compatibility-perlminimumversionandwhy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-compatibility-perlminimumversionandwhy/"
description: "Perl::Critic::Policy::Compatibility::PerlMinimumVersionAndWhy – explicit Perl version for features used"
---

<p>Perl::Critic::Policy::Compatibility::PerlMinimumVersionAndWhy – explicit Perl version for features used</p> <h2>DESCRIPTION</h2>
<p>This policy is part of the &quot;Perl::Critic::Pulp&quot; add-on. It requires that you have an explicit &quot;use 5.XXX&quot; etc for the Perl syntax features you use, as determined by &quot;Perl::MinimumVersion&quot;.</p>

<pre>    use 5.010;       # the // operator is new in perl 5.010
    print $x // $y;  # ok
</pre>
<p>If you don't have the &quot;Perl::MinimumVersion&quot; module then nothing is reported. Certain nasty hacks are used to extract reasons and locations from &quot;Perl::MinimumVersion&quot;.</p>
<p>This policy is under the &quot;compatibility&quot; theme (see &quot;POLICY THEMES&quot; in Perl::Critic). Its best use is when it picks up things like &quot;//&quot; or &quot;qr&quot; which are only available in a newer Perl than you meant to target.</p>
<p>An explicit &quot;use 5.xxx&quot; can be a little tedious, but has the advantage of making it clear what's needed (or supposed to be needed) and it gives a good error message if run on an older Perl.</p> <h3>Disabling</h3>
<p>The config options below let you limit how far back to go. Or if you don't care at all about this sort of thing you can always disable the policy completely from your <i>~/.perlcriticrc</i> file in the usual way (see &quot;CONFIGURATION&quot; in Perl::Critic),</p>

<pre>    [-Compatibility::PerlMinimumVersionAndWhy]
</pre> <h3>MinimumVersion Mangling</h3>
<p>Some mangling is applied to what &quot;Perl::MinimumVersion&quot; normally reports (as of its version 1.28).</p>
<ul> <li>A multi-constant hash with the &quot;constant&quot; module is not reported, since that's covered better by Compatibility::ConstantPragmaHash.</li> <li>Module requirements for things like &quot;use Errno&quot; are dropped, since you might get a back-port from CPAN etc and the need for a module is better expressed in a distribution &quot;prereq&quot;. <p>But pragma modules like &quot;use warnings&quot; are still reported. They're normally an interface to a feature new in the Perl version it comes with and can't be back-ported. (See &quot;OTHER NOTES&quot; below too.)</p> </li>
</ul> <h3>MinimumVersion Extras</h3>
<p>The following extra checks are added to &quot;Perl::MinimumVersion&quot;.</p>
<dl> 
<dt>5.12 for</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>new &quot;keys @array&quot;, &quot;values @array&quot; and &quot;each @array&quot;</dd>
</dl> 
<dl> 
<dt>5.10 for</dt> 

</dl> <ul> <li>&quot;qr//m&quot;, since &quot;m&quot; modifier doesn't propagate correctly on a &quot;qr&quot; until 5.10</li> <li>&quot;-e -f -x&quot; stacked filetest operators.</li> <li>pack() new &quot;&lt;&quot; and &quot;&gt;&quot; endianness.</li> <li>new &quot;UNIVERSAL.pm&quot; method DOES()</li>
</ul> 
<dl> 
<dt>5.8 for</dt> 

</dl> <ul> <li>new &quot;word [newline] =&gt;&quot; fat comma quoting across a newline <p>For earlier Perl &quot;word&quot; ended up a function call. It's presumed such code is meant to quote in the 5.8 style, and thus requires 5.8 or higher.</p> </li> <li>&quot;eval '#line ...'&quot; with &quot;#line&quot; the very first thing <p>In earlier Perl a &quot;#line&quot; as the very first thing in an &quot;eval&quot; doesn't take effect. Adding a blank line so it's not first is enough.</p> </li> <li>pack() new &quot;F&quot; native NV, &quot;D&quot; long double, &quot;i&quot; IV, &quot;j&quot; UV, &quot;()&quot; group, &quot;[]&quot; repeat count</li>
</ul> 
<dl> 
<dt>5.6 for</dt> 

</dl> <ul> <li>new &quot;exists &amp;subr&quot;, &quot;exists $array[0]&quot; and &quot;delete $array[0]&quot;</li> <li>new &quot;0b110011&quot; binary number literals</li> <li>new &quot;open(my $fh,...)&quot; etc auto-creation of filehandle</li> <li>syswrite() length parameter optional</li> <li>&quot;Foo-&gt;$method&quot; no-args call without parens <p>For earlier Perl a no-args call to a method named in a variable must be &quot;Foo-&gt;$method()&quot;. The parens are optional in 5.6 up.</p> </li> <li>pack() new &quot;Z&quot; asciz, &quot;q&quot;,&quot;Q&quot; quads, &quot;!&quot; native size, &quot;/&quot; counted string, &quot;#&quot; comment</li>
</ul> 
<dl> 
<dt>5.005 for</dt> 

</dl> <ul> <li>new &quot;Foo::Bar::&quot; double-colon package name quoting</li> <li>new &quot;my ($x, undef, $y) = @values&quot;, using &quot;undef&quot; as a dummy in a &quot;my&quot; list</li>
</ul> 
<dl> 
<dt>5.004 for</dt> 

</dl> <ul> <li>new &quot;use 5.xxx&quot; Perl version check through &quot;use&quot;. For earlier Perl it can be &quot;BEGIN { require 5.000 }&quot; etc</li> <li>new &quot;__PACKAGE__&quot; special literal</li> <li>new &quot;foreach my $foo&quot; lexical loop variable</li> <li>new $coderef-&gt;() call with &quot;-&gt;&quot;</li> <li>new sysseek() builtin function</li> <li>pack() new &quot;w&quot; BER integer</li> <li>new &quot;UNIVERSAL.pm&quot; with VERSION(), isa() and can() methods</li>
</ul> 
<p>pack() and unpack() format strings are only checked if they're literal strings or here-documents without interpolations, or &quot;.&quot; operator concats of those.</p>
<p>The &quot;qr//m&quot; report concerns a misfeature fixed in perl 5.10.0 (see perl5101delta). In earlier versions a regexp like &quot;$re = qr/^x/m&quot; within another regexp like &quot;/zz|$re/&quot; loses the &quot;/m&quot; attribute from $re, changing the interpretation of the &quot;^&quot; (and &quot;$&quot; similarly). Forms like &quot;(\A|\n)&quot; are a possible workaround, though are uncommon so may be a little obscure. &quot;RegularExpressions::RequireLineBoundaryMatching&quot; asks for &quot;/m&quot; in all cases so if think you want that then you probably want Perl 5.10 or up for the fix too.</p> <h3>&quot;Modern::Perl&quot;</h3>
<p>&quot;use Modern::Perl&quot; is taken to mean Perl 5.10. This is slightly experimental and in principle the actual minimum it implies is forever rising, and even now could be more, or depends on it date argument scheme. Maybe if could say its actual current desire then an installed version could be queried.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>&quot;above_version&quot; (version string, default none)</dt> 
<dd>Set a minimum version of Perl you always use, so that reports are only about things higher than this and higher than what the document declares. The value is anything the &quot;version.pm&quot; module can parse.  <pre>    [Compatibility::PerlMinimumVersionAndWhy]
    above_version = 5.006
    </pre> <p>For example if you always use Perl 5.6 and set 5.006 like this then you can have &quot;our&quot; package variables without an explicit &quot;use 5.006&quot;.</p> </dd> 
<dt>&quot;skip_checks&quot; (list of check names, default none)</dt> 
<dd>Skip the given MinimumVersion checks (a space separated list). The check names are shown in the violation message and come from &quot;Perl::MinimumVersion::CHECKS&quot;. For example,  <pre>    [Compatibility::PerlMinimumVersionAndWhy]
    skip_checks = _some_thing _another_thing
    </pre> <p>This can be used for checks you believe are wrong, or where the compatibility matter only affects limited circumstances which you understand.</p> <p>The check names are likely to be a moving target, especially the Pulp additions. Unknown checks in the list are quietly ignored.</p> </dd>
</dl> <h2>OTHER NOTES</h2>
<p>&quot;use warnings&quot; is reported as a Perl 5.6 feature since the lexically-scoped fine grain warnings control it gives is new in that version. If targeting earlier versions then it's often enough to drop &quot;use warnings&quot;, ensure your code runs cleanly under &quot;perl -w&quot;, and leave it to applications to use &quot;-w&quot; (or set $^W) if they desire.</p>
<p>&quot;warnings::compat&quot; offers a &quot;use warnings&quot; for earlier Perl, but it's not lexical, instead setting $^W globally. In a script this might be an alternative to &quot;#!/usr/bin/perl -w&quot; (per perlrun), but in a module it's probably not a good idea to change global settings.</p>
<p>The &quot;UNIVERSAL.pm&quot; methods VERSION(), isa(), can() or DOES() might in principle be implemented explicitly by a particular class, but it's assumed that's not so and that any call to those requires the respective minimum Perl version.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Pulp, Perl::Critic</p>
<p>Perl::Critic::Policy::Modules::PerlMinimumVersion, which is similar, but compares against a Perl version configured in your <i>~/.perlcriticrc</i> rather than a version in the document.</p>
<p>Perl::Critic::Policy::Modules::RequirePerlVersion</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/perl-critic-pulp/index.html&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2019, 2021 Kevin Ryde</p>
<p>Perl-Critic-Pulp is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>Perl-Critic-Pulp is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Perl-Critic-Pulp. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
