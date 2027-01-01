---
title: "Mail::AuthenticationResults::Parser(3)"
name: "mail-authenticationresults-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-parser/"
description: "Mail::AuthenticationResults::Parser – Class for parsing Authentication Results Headers"
---

<p>Mail::AuthenticationResults::Parser – Class for parsing Authentication Results Headers</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Class for parsing Authentication Results headers into objects.</p>
<p>takes a string and returns a Mail::AuthenticationResults::Header object</p> <h2>METHODS</h2> <h3>new( $header )</h3>
<p>Return a new Parser instance.</p>
<p>If $header is supplied then parse it and return the parsed object.</p> <h3>parse( $header )</h3>
<p>Parse $header and return the parsed object.</p> <h3>from_authentication_results_json( $json )</h3>
<p>Parse $json as the json returned from an as_json method call and return the parsed object.</p> <h3>tokenise( $header )</h3>
<p>Tokenise the given $header string</p> <h3><b>parsed()</b></h3>
<p>Return the parsed object tree</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
