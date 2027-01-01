---
title: "Mail::AuthenticationResults::Header::SubEntry(3)"
name: "mail-authenticationresults-header-subentry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-header-subentry/"
description: "Mail::AuthenticationResults::Header::SubEntry – Class modelling Sub Entry parts of the Authentication Results Header"
---

<p>Mail::AuthenticationResults::Header::SubEntry – Class modelling Sub Entry parts of the Authentication Results Header</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>A sub entry is a result which relates to a main entry class, for example if the main entry is &quot;dkim=pass&quot; then the sub entry may be &quot;domain.d=example.com&quot;</p>
<p>There may be comments associated with the subentry as children.</p>
<p>Please see Mail::AuthenticationResults::Header::Base</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
