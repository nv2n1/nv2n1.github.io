---
title: "ModPerl::PerlRun(3)"
name: "modperl-perlrun"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-perlrun/"
description: "ModPerl::PerlRun – Run unaltered CGI scripts under mod_perl"
---

<p>ModPerl::PerlRun – Run unaltered CGI scripts under mod_perl</p> <h2>Synopsis</h2>
<pre><code>  # httpd.conf
  PerlModule ModPerl::PerlRun
  Alias /perl-run/ /home/httpd/perl/
  &lt;Location /perl-run&gt;
      SetHandler perl-script
      PerlResponseHandler ModPerl::PerlRun
      PerlOptions +ParseHeaders
      Options +ExecCGI
  &lt;/Location&gt;</code></pre><h2>Description</h2>
<p>META: document that for now we don't <b>chdir()</b> into the script's dir, because it affects the whole process under threads. &quot;ModPerl::PerlRunPrefork&quot; should be used by those who run only under prefork MPM.</p> <h2>Special Blocks</h2> <h3>&quot;BEGIN&quot; Blocks</h3>
<p>When running under the &quot;ModPerl::PerlRun&quot; handler &quot;BEGIN&quot; blocks behave as follows:</p>
<ul> <li>&quot;BEGIN&quot; blocks defined in scripts running under the &quot;ModPerl::PerlRun&quot; handler are executed on each and every request.</li> <li>&quot;BEGIN&quot; blocks defined in modules loaded from scripts running under &quot;ModPerl::PerlRun&quot; (and which weren't already loaded prior to the request) are executed on each and every request only if those modules declare no package. If a package is declared &quot;BEGIN&quot; blocks will be run only the first time each module is loaded, since those modules don't get reloaded on subsequent requests.</li>
</ul>
<p>See also &quot;BEGIN&quot; blocks in mod_perl handlers.</p> <h3>&quot;CHECK&quot; and &quot;INIT&quot; Blocks</h3>
<p>Same as normal mod_perl handlers.</p> <h3>&quot;END&quot; Blocks</h3>
<p>Same as &quot;ModPerl::Registry&quot;.</p> <h2>Authors</h2>
<p>Doug MacEachern</p>
<p>Stas Bekman</p> <h2>See Also</h2>
<p>&quot;ModPerl::RegistryCooker&quot; and &quot;ModPerl::Registry&quot;.</p>
