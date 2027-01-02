---
title: "ModPerl::RegistryBB(3)"
name: "modperl-registrybb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-registrybb/"
description: "ModPerl::RegistryBB – Run unaltered CGI scripts persistently under mod_perl"
---

<p>ModPerl::RegistryBB – Run unaltered CGI scripts persistently under mod_perl</p> <h2>Synopsis</h2>
<pre><code>  # httpd.conf
  PerlModule ModPerl::RegistryBB
  Alias /perl/ /home/httpd/perl/
  &lt;Location /perl&gt;
      SetHandler perl-script
      PerlResponseHandler ModPerl::RegistryBB
      #PerlOptions +ParseHeaders
      #PerlOptions -GlobalRequest
      Options +ExecCGI
  &lt;/Location&gt;</code></pre><h2>Description</h2>
<p>&quot;ModPerl::RegistryBB&quot; is similar to &quot;ModPerl::Registry&quot;, but does the bare minimum (mnemonic: BB = Bare Bones) to compile a script file once and run it many times, in order to get the maximum performance. Whereas &quot;ModPerl::Registry&quot; does various checks, which add a slight overhead to response times.</p> <h2>Authors</h2>
<p>Doug MacEachern</p>
<p>Stas Bekman</p> <h2>See Also</h2>
<p>&quot;ModPerl::RegistryCooker&quot;, &quot;ModPerl::Registry&quot; and &quot;ModPerl::PerlRun&quot;.</p>
