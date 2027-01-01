---
title: "DateTime::Format::Builder::Parser::Regex(3)"
name: "datetime-format-builder-parser-regex"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser-regex/"
description: "DateTime::Format::Builder::Parser::Regex – Regex based date parsing"
---

<p>DateTime::Format::Builder::Parser::Regex – Regex based date parsing</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = DateTime::Format::Builder-&gt;create_parser(
        regex  =&gt; qr/^(\d\d\d\d)(\d\d)(\d\d)T(\d\d)(\d\d)(\d\d)$/,
        params =&gt; [qw( year month day hour minute second )],
    );</code></pre><h2>SPECIFICATION</h2>
<p>In addition to the common keys, &quot;Regex&quot; supports:</p>
<ul> <li>regex <p><b>regex</b> is a regular expression that should capture elements of the datetime string. This is a required element. This is the key whose presence indicates it's a specification that belongs to this class.</p> </li> <li>params <p><b>params</b> is an arrayref of key names. The captures from the regex are mapped to these ($1 to the first element, $2 to the second, and so on) and handed to &quot;DateTime-&gt;new&quot;. This is a required element.</p> </li> <li>extra <p><b>extra</b> is a hashref of extra arguments you wish to give to &quot;DateTime-&gt;new&quot;. For example, you could set the &quot;year&quot; or &quot;time_zone&quot; to defaults:</p>  <pre>    extra =&gt; { year =&gt; 2004, time_zone =&gt; &quot;Australia/Sydney&quot; },
    </pre> </li> <li><b>constructor</b> is either an arrayref or a coderef. If an arrayref then the first element is a class name or object, and the second element is a method name (or coderef since Perl allows that sort of thing). The arguments to the call are anything in $p and anything given in the &quot;extra&quot; option above. <p>If only a coderef is supplied, then it is called with arguments of $self, $p and &quot;extra&quot;.</p> <p>In short:</p>  <pre>    $self-&gt;$coderef( %{$p}, %{ $self-&gt;{extra} } );
    </pre> <p>The method is expected to return a valid DateTime object, or &quot;undef&quot; in event of failure, but can conceivably return anything it likes. So long as it's 'true'.</p> </li>
</ul> <h2>SEE ALSO</h2>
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
