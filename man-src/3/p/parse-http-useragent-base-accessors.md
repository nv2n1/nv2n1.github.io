---
title: "Parse::HTTP::UserAgent::Base::Accessors(3)"
name: "parse-http-useragent-base-accessors"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-http-useragent-base-accessors/"
description: "Parse::HTTP::UserAgent::Base::Accessors – Available accessors"
---

<p>Parse::HTTP::UserAgent::Base::Accessors – Available accessors</p> <h2>VERSION</h2>
<p>version 0.43</p> <h2>SYNOPSIS</h2>
<pre><code>   use Parse::HTTP::UserAgent;
   my $ua = Parse::HTTP::UserAgent-&gt;new( $str );
   die "Unable to parse!" if $ua-&gt;unknown;
   print $ua-&gt;name;
   print $ua-&gt;version;
   print $ua-&gt;os;</code></pre><h2>DESCRIPTION</h2>
<p>Ther methods can be used to access the various parts of the parsed structure.</p> <h2>DEPRECATION NOTICE</h2>
<p>This module is <b>DEPRECATED</b>. Please use HTTP::BrowserDetect instead.</p> <h2>ACCESSORS</h2>
<p>The parts of the parsed structure can be accessed using these methods:</p> <h3>device</h3> <h3>dotnet</h3> <h3>extras</h3> <h3>generic</h3> <h3>lang</h3> <h3>mobile</h3> <h3>mozilla</h3> <h3>name</h3> <h3>original_name</h3> <h3>original_version</h3> <h3>os</h3> <h3>parser</h3> <h3>robot</h3> <h3>strength</h3> <h3>tablet</h3> <h3>touch</h3> <h3>toolkit</h3> <h3>unknown</h3> <h3>version</h3> <h3>wap</h3> <h2>SEE ALSO</h2>
<p>Parse::HTTP::UserAgent.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
