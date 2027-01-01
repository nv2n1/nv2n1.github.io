---
title: "Getopt::Long::Descriptive::Opts(3)"
name: "getopt-long-descriptive-opts"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-long-descriptive-opts/"
description: "Getopt::Long::Descriptive::Opts – object representing command line switches"
---

<p>Getopt::Long::Descriptive::Opts – object representing command line switches</p> <h2>VERSION</h2>
<p>version 0.117</p> <h2>DESCRIPTION</h2>
<p>This class is the base class of all $opt objects returned by Getopt::Long::Descriptive. In general, you do not want to think about this class, look at it, or alter it. Seriously, it's pretty dumb.</p>
<p>Every call to &quot;describe_options&quot; will return a object of a new subclass of this class. It will have a method for the canonical name of each option possible given the option specifications.</p>
<p>Method names beginning with an single underscore are public, and are named that way to avoid conflict with automatically generated methods. Methods with multiple underscores (in case you're reading the source) are private.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2>
<p><b>Achtung!</b> All methods beginning with an underscore are experimental as of today, 2009-12-12. They are likely to be formally made permanent soon.</p> <h3>_specified</h3>
<p>This method returns true if the given name was specified on the command line.</p>
<p>For example, if @ARGS was &quot;&quot;--foo --bar 10&quot;&quot; and &quot;baz&quot; is defined by a default, &quot;_specified&quot; will return true for foo and bar, and false for baz.</p> <h3>_specified_opts</h3>
<p>This method returns an opt object in which only explicitly specified values are defined. Values which were set by defaults will appear undef.</p> <h3>_complete_opts</h3>
<p>This method returns the opts object with all values, including those set by defaults. It is probably not going to be very often-used.</p> <h2>AUTHORS</h2>
<ul> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Ricardo Signes &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2005 by Hans Dieter Pearcey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
