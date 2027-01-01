---
title: "DateTime::Format::Builder::Parser::Dispatch(3)"
name: "datetime-format-builder-parser-dispatch"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser-dispatch/"
description: "DateTime::Format::Builder::Parser::Dispatch – Dispatch parsers by group"
---

<p>DateTime::Format::Builder::Parser::Dispatch – Dispatch parsers by group</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    package SampleDispatch;
    use DateTime::Format::Builder (
        parsers =&gt; {
            parse_datetime =&gt; [
                {
                    Dispatch =&gt; sub {
                        return 'fnerk';
                    }
                }
            ]
        },
        groups =&gt; {
            fnerk =&gt; [
                {
                    regex  =&gt; qr/^(\d{4})(\d\d)(\d\d)$/,
                    params =&gt; [qw( year month day )],
                },
            ]
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Dispatch&quot; adds another parser type to &quot;Builder&quot; permitting dispatch of parsing according to group names.</p> <h2>SPECIFICATION</h2>
<p>&quot;Dispatch&quot; has just one key: &quot;Dispatch&quot;. The value should be a reference to a subroutine that returns one of:</p>
<ul> <li>&quot;undef&quot;, meaning no groups could be found.</li> <li>An empty list, meaning no groups could be found.</li> <li>A single string, meaning: use this group</li> <li>A list of strings, meaning: use these groups in this order.</li>
</ul>
<p>Groups are specified much like the example in the SYNOPSIS. They follow the same format as when you specify them for methods.</p> <h2>SIDE EFFECTS</h2>
<p>Your group parser can also be a Dispatch parser. Thus you could potentially end up with an infinitely recursive parser.</p> <h2>SEE ALSO</h2>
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
