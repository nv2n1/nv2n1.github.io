---
title: "DateTime::Format::Builder::Parser::Strptime(3)"
name: "datetime-format-builder-parser-strptime"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-builder-parser-strptime/"
description: "DateTime::Format::Builder::Parser::Strptime – strptime based date parsing"
---

<p>DateTime::Format::Builder::Parser::Strptime – strptime based date parsing</p> <h2>VERSION</h2>
<p>version 0.83</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = DateTime::Format::Builder-&gt;create_parser(
        strptime =&gt; '%e/%b/%Y:%H:%M:%S %z',
    );</code></pre><h2>SPECIFICATION</h2>
<dl> 
<dt>•</dt> 
<dd>strptime <p><b>strptime</b> takes as its argument a strptime string. See DateTime::Format::Strptime for more information on valid patterns.</p> </dd>
</dl> <h2>SEE ALSO</h2>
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
