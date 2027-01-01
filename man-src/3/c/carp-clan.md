---
title: "Carp::Clan(3)"
name: "carp-clan"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carp-clan/"
description: "Carp::Clan – Report errors from perspective of caller of a \"clan\" of modules"
---

<p>Carp::Clan – Report errors from perspective of caller of a &quot;clan&quot; of modules</p> <h2>VERSION</h2>
<p>version 6.08</p> <h2>SYNOPSIS</h2>
<pre><code> carp    - warn of errors (from perspective of caller)
 cluck   - warn of errors with stack backtrace
 croak   - die of errors (from perspective of caller)
 confess - die of errors with stack backtrace
    use Carp::Clan qw(^MyClan::);
    croak "We're outta here!";
    use Carp::Clan;
    confess "This is how we got here!";</code></pre><h2>DESCRIPTION</h2>
<p>This module is based on &quot;&quot;Carp.pm&quot;&quot; from Perl 5.005_03. It has been modified to skip all package names matching the pattern given in the &quot;use&quot; statement inside the &quot;&quot;qw()&quot;&quot; term (or argument list).</p>
<p>Suppose you have a family of modules or classes named &quot;Pack::A&quot;, &quot;Pack::B&quot; and so on, and each of them uses &quot;&quot;Carp::Clan qw(^Pack::);&quot;&quot; (or at least the one in which the error or warning gets raised).</p>
<p>Thus when for example your script &quot;tool.pl&quot; calls module &quot;Pack::A&quot;, and module &quot;Pack::A&quot; calls module &quot;Pack::B&quot;, an exception raised in module &quot;Pack::B&quot; will appear to have originated in &quot;tool.pl&quot; where &quot;Pack::A&quot; was called, and not in &quot;Pack::A&quot; where &quot;Pack::B&quot; was called, as the unmodified &quot;&quot;Carp.pm&quot;&quot; would try to make you believe &quot;:-)&quot;.</p>
<p>This works similarly if &quot;Pack::B&quot; calls &quot;Pack::C&quot; where the exception is raised, et cetera.</p>
<p>In other words, this blames all errors in the &quot;&quot;Pack::*&quot;&quot; modules on the user of these modules, i.e., on you. &quot;;-)&quot;</p>
<p>The skipping of a clan (or family) of packages according to a pattern describing its members is necessary in cases where these modules are not classes derived from each other (and thus when examining @ISA - as in the original &quot;&quot;Carp.pm&quot;&quot; module - doesn't help).</p>
<p>The purpose and advantage of this is that a &quot;clan&quot; of modules can work together (and call each other) and throw exceptions at various depths down the calling hierarchy and still appear as a monolithic block (as though they were a single module) from the perspective of the caller.</p>
<p>In case you just want to ward off all error messages from the module in which you &quot;&quot;use Carp::Clan&quot;&quot;, i.e., if you want to make all error messages or warnings to appear to originate from where your module was called (this is what you usually used to &quot;&quot;use Carp;&quot;&quot; for &quot;;-)&quot;), instead of in your module itself (which is what you can do with a &quot;die&quot; or &quot;warn&quot; anyway), you do not need to provide a pattern, the module will automatically provide the correct one for you.</p>
<p>I.e., just &quot;&quot;use Carp::Clan;&quot;&quot; without any arguments and call &quot;carp&quot; or &quot;croak&quot; as appropriate, and they will automatically defend your module against all blames!</p>
<p>In other words, a pattern is only necessary if you want to make several modules (more than one) work together and appear as though they were only one.</p> <h3>Forcing a Stack Trace</h3>
<p>As a debugging aid, you can force &quot;&quot;Carp::Clan&quot;&quot; to treat a &quot;croak&quot; as a &quot;confess&quot; and a &quot;carp&quot; as a &quot;cluck&quot;. In other words, force a detailed stack trace to be given. This can be very helpful when trying to understand why, or from where, a warning or error is being generated.</p>
<p>This feature is enabled either by &quot;importing&quot; the non-existent symbol 'verbose', or by setting the global variable &quot;$Carp::Clan::Verbose&quot; to a true value.</p>
<p>You would typically enable it by saying</p>

<pre>    use Carp::Clan qw(verbose);
</pre>
<p>Note that you can both specify a &quot;family pattern&quot; and the string &quot;verbose&quot; inside the &quot;&quot;qw()&quot;&quot; term (or argument list) of the &quot;use&quot; statement, but consider that a pattern of packages to skip is pointless when &quot;verbose&quot; causes a full stack trace anyway.</p> <h2>BUGS</h2>
<p>The &quot;&quot;Carp::Clan&quot;&quot; routines don't handle exception objects currently. If called with a first argument that is a reference, they simply call &quot;&quot;die()&quot;&quot; or &quot;&quot;warn()&quot;&quot;, as appropriate.</p>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Carp-Clan&gt; (or bug-Carp-Clan@rt.cpan.org &lt;mailto:bug-Carp-Clan@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Steffen Beyer &lt;STBEY@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Joshua ben Jore &lt;jjore@cpan.org&gt;</li> <li>Kent Fredric &lt;kentnl@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2001 by Steffen Beyer, Joshua ben Jore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
