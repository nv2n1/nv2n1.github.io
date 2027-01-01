---
title: "Mail::AuthenticationResults::Header::AuthServID(3)"
name: "mail-authenticationresults-header-authservid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-authenticationresults-header-authservid/"
description: "Mail::AuthenticationResults::Header::AuthServID – Class modelling the AuthServID part of the Authentication Results Headerr"
---

<p>Mail::AuthenticationResults::Header::AuthServID – Class modelling the AuthServID part of the Authentication Results Headerr</p> <h2>VERSION</h2>
<p>version 2.20260216</p> <h2>DESCRIPTION</h2>
<p>The AuthServID is typically the first section of an Authentication Results Header, it records the server responsible for performing the Authentication Results checks, and can additionally hold a version number (assumed to be 1 if not present).</p>
<p>Some providers also add additional sub entries to the field, hence this class is capable of being a parent to version, comment, and sub entry types.</p>
<p>This class is set as the value for a Mail::AuthenticationResults::Header class.</p>
<p>Please see Mail::AuthenticationResults::Header::Base</p> <h2>AUTHOR</h2>
<p>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Marc Bradshaw.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
