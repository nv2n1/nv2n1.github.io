---
title: "Apache::Session::Generate::ModUsertrack(3)"
name: "apache-session-generate-modusertrack"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-session-generate-modusertrack/"
description: "Apache::Session::Generate::ModUsertrack – mod_usertrack for session ID generation"
---

<p>Apache::Session::Generate::ModUsertrack – mod_usertrack for session ID generation</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache::Session::Flex;
  tie %session, 'Apache::Session::Flex', $id, {
      Store     =&gt; 'MySQL',
      Lock      =&gt; 'Null',
      Generate  =&gt; 'ModUsertrack',
      Serialize =&gt; 'Storable',
      ModUsertrackCookieName =&gt; 'usertrack', # optional
  };</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Session::Generate::ModUsertrack enables you to use cookie tracked by mod_usertrack as session id for Apache::Session framework. This module fits well with long-term sessions, so better using RDBMS like MySQL for its storage.</p> <h2>CONFIGURATION</h2>
<p>This module accepts one extra configuration option.</p>
<dl> 
<dt>ModUsertrackCookieName</dt> 
<dd>Specifies cookie name used in mod_usertrack. &quot;Apache&quot; for default, so change this if you change it via &quot;CookieName&quot; directive in mod_usertrack.</dd>
</dl> <h2>LIMITATION WITHOUT MOD_PERL</h2>
<p>This module first tries to fetch named cookie, but will in vain <b>ONLY</b> <b>WHEN</b> the HTTP request is the first one from specific client to the mod_usertrack enabled Apache web server. It is because if the request is for the first time, cookies are not yet baked on clients.</p>
<p>If you run scripts under mod_perl, this module tries to steal (not yet baked) cookie from Apache request notes.</p>
<p>See Apache for details.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Apache::Session, Apache::Session::Flex, mod_usertrack</p>
