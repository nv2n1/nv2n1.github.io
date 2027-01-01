---
title: "Mail::AuthenticationResults(3)"
name: "mail-authenticationresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults/"
description: "Mail::AuthenticationResults – Object Oriented Authentication-Results Headers"
---

<p>Mail::AuthenticationResults – Object Oriented Authentication-Results Headers</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Object Oriented Authentication-Results email headers.</p>
<p>This parser copes with most styles of Authentication-Results header seen in the wild, but is not yet fully RFC7601 compliant</p>
<p>Differences from RFC7601</p>
<p>key/value pairs are parsed when present in the authserv-id section, this is against RFC but has been seen in headers added by Yahoo!.</p>
<p>Comments added between key/value pairs will be added after them in the data structures and when stringified.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Return a new Mail::AuthenticationResults object</p> <h3><b>parser()</b></h3>
<p>Returns a new Mail::AuthenticationResults::Parser object for the supplied $auth_results header</p> <h2>BUGS</h2>
<p>Please report bugs via the github tracker.</p>
<p>https://github.com/marcbradshaw/Mail-AuthenticationResults/issues</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
