---
title: "DateTime::Format::Builder::Parser::generic(3)"
name: "datetime-format-builder-parser-generic"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser-generic/"
description: "DateTime::Format::Builder::Parser::generic – Useful routines"
---

<p>DateTime::Format::Builder::Parser::generic – Useful routines</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>METHODS</h2> <h3>Useful</h3>
<p><i>new</i></p>
<p>Standard constructor. Returns a blessed hash; any arguments are placed in the hash. This is useful for storing information between methods.</p>
<p><i>generic_parser</i></p>
<p>This is a method provided solely for the benefit of &quot;Parser&quot; implementations. It semi-neatly abstracts a lot of the work involved.</p>
<p>Basically, it takes parameters matching the assorted callbacks from the parser declarations and makes a coderef out of it all.</p>
<p>Currently recognized callbacks are:</p>
<ul> <li>on_match</li> <li>on_fail</li> <li>preprocess</li> <li>postprocess</li>
</ul> <h3>Methods for subclassing</h3>
<p>These are methods you should define when writing your own subclass.</p>
<p><b>Note</b>: these methods do not exist in this class. There is no point trying to call &quot;$self-&gt;SUPER::do_match( ... )&quot;.</p>
<p><i>do_match</i></p>
<p>&quot;do_match&quot; is the first phase. Arguments are the date and @args. &quot;self&quot;, &quot;label&quot;, &quot;args&quot;. Return value must be defined if you match successfully.</p>
<p><i>post_match</i></p>
<p>&quot;post_match&quot; is called after the appropriate callback out of &quot;on_match&quot;/&quot;on_fail&quot; is done. It's passed the date, the return value from &quot;do_match&quot; and the parsing hash.</p>
<p>Its return value is used as the &quot;post&quot; argument to the &quot;postprocess&quot; callback, and as the second argument to &quot;make&quot;.</p>
<p><i>make</i></p>
<p>&quot;make&quot; takes the original input, the return value from &quot;post_match&quot; and the parsing hash and should return a &quot;DateTime&quot; object or undefined.</p> <h3>Delegations</h3>
<p>For use of &quot;Parser&quot;, this module also delegates &quot;valid_params&quot; and &quot;params&quot;. This is just convenience to save typing the following:</p>

<pre>    DateTime::Format::Builder::Parser-&gt;valid_params(...)
</pre>
<p>Instead we get to type:</p>

<pre>    $self-&gt;valid_params(...);
    __PACKAGE__-&gt;valid_params(...);
</pre> <h2>WRITING A SUBCLASS</h2>
<p>Rather than attempt to explain how it all works, I think it's best if you take a look at <i>Regex.pm</i> and <i>Strptime.pm</i> as examples and work from there.</p> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, DateTime::Format::Builder, DateTime::Format::Builder::Parser.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/DateTime-Format-Builder/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for DateTime-Format-Builder can be found at &lt;https://github.com/houseabsolute/DateTime-Format-Builder&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Iain Truskett &lt;spoon@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
