---
title: "Parse::HTTP::UserAgent::Base::Dumper(3)"
name: "parse-http-useragent-base-dumper"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-http-useragent-base-dumper/"
description: "Parse::HTTP::UserAgent::Base::Dumper – Base class to dump parsed structure"
---

<p>Parse::HTTP::UserAgent::Base::Dumper – Base class to dump parsed structure</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>DESCRIPTION</h2>
<p>The parsed structure can be dumped to a text table for debugging.</p> <h2>DEPRECATION NOTICE</h2>
<p>This module is <b>DEPRECATED</b>. Please use HTTP::BrowserDetect instead.</p> <h2>METHODS</h2> <h3>dumper</h3>
<pre>    my $ua = Parse::HTTP::UserAgent::Dumper-&gt;new( $string );
    print $ua-&gt;dumper;
</pre> <h2>SEE ALSO</h2>
<p>Parse::HTTP::UserAgent.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
