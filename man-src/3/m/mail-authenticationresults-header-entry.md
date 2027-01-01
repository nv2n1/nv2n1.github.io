---
title: "Mail::AuthenticationResults::Header::Entry(3)"
name: "mail-authenticationresults-header-entry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-header-entry/"
description: "Mail::AuthenticationResults::Header::Entry – Class modelling Main Entry parts of the Authentication Results Header"
---

<p>Mail::AuthenticationResults::Header::Entry – Class modelling Main Entry parts of the Authentication Results Header</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>Entries are the main result of an Authentication Resutls check, an example of this would be &quot;dkim=pass&quot; or &quot;dmarc=fail&quot;, there may be additional comments of sub entries associated with this entry, these are represented as children of this class.</p>
<p>Please see Mail::AuthenticationResults::Header::Base</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
