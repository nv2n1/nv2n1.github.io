---
title: "ModPerl::RegistryPrefork(3)"
name: "modperl-registryprefork"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-registryprefork/"
description: "ModPerl::RegistryPrefork – Run unaltered CGI scripts under mod_perl"
---

<p>ModPerl::RegistryPrefork – Run unaltered CGI scripts under mod_perl</p> <h2>Synopsis</h2>
<pre><code>  # httpd.conf
  PerlModule ModPerl::RegistryPrefork
  Alias /perl-run/ /home/httpd/perl/
  &lt;Location /perl-run&gt;
      SetHandler perl-script
      PerlResponseHandler ModPerl::RegistryPrefork
      PerlOptions +ParseHeaders
      Options +ExecCGI
  &lt;/Location&gt;</code></pre> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p> <h2>See Also</h2>
<p>&quot;ModPerl::RegistryCooker&quot; and &quot;ModPerl::Registry&quot;.</p>
