---
title: "DateTime::Format::Builder::Parser::Quick(3)"
name: "datetime-format-builder-parser-quick"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser-quick/"
description: "DateTime::Format::Builder::Parser::Quick – Use another formatter, simply"
---

<p>DateTime::Format::Builder::Parser::Quick – Use another formatter, simply</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    use DateTime::Format::Builder (
        parsers =&gt; {
            parse_datetime =&gt; [
                { Quick =&gt; 'DateTime::Format::HTTP' },
                { Quick =&gt; 'DateTime::Format::Mail' },
                { Quick =&gt; 'DateTime::Format::IBeat' },
            ]
        }
    );
    # is the same as
    use DateTime::Format::HTTP;
    use DateTime::Format::Mail;
    use DateTime::Format::IBeat;
    use DateTime::Format::Builder (
        parsers =&gt; {
            parse_datetime =&gt; [
                sub {
                    eval { DateTime::Format::HTTP-&gt;parse_datetime( $_[1] ) }
                },
                sub {
                    eval { DateTime::Format::Mail-&gt;parse_datetime( $_[1] ) }
                },
                sub {
                    eval { DateTime::Format::IBeat-&gt;parse_datetime( $_[1] ) }
                },
            ]
        }
    );
(These two pieces of code can both be found in the test suite; one as quick.t, the other as fall.t.)</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Quick&quot; adds a parser that allows some shortcuts when writing fairly standard and mundane calls to other formatting modules.</p> <h2>SPECIFICATION</h2>
<p>&quot;Quick&quot; has two keys, one optional.</p>
<p>The &quot;Quick&quot; keyword should have an argument of either an object or a class name. If it's a class name then the class is &quot;use&quot;d.</p>
<p>The &quot;method&quot; keyword is optional with a default of &quot;parse_datetime&quot;. It's either name of the method to invoke on the object, or a reference to a piece of code.</p>
<p>In any case, the resultant code ends up looking like:</p>

<pre>    my $rv = $Quick-&gt;$method($date);
</pre> <h2>SEE ALSO</h2>
<p>&quot;datetime@perl.org&quot; mailing list.</p>
<p>http://datetime.perl.org/</p>
<p>perl, DateTime, DateTime::Format::Builder</p> <h2>SUPPORT</h2>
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
