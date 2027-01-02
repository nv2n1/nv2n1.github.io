---
title: "RunApp::Apache(3)"
name: "runapp-apache"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runapp-apache/"
description: "RunApp::Apache – Apache control for RunApp"
---

<p>RunApp::Apache – Apache control for RunApp</p> <h2>SYNOPSIS</h2>
<pre><code> use RunApp::Apache;
 $apache = RunApp::Apache-&gt;new
            (root =&gt; "/tmp/apache_run",
             report =&gt; 1,
             apxs =&gt; '/usr/local/sbin/apxs',
             # httpd =&gt; '/usr/local/sbin/httpd',
             required_modules =&gt; ["log_config", "alias", "perl", "mime"],
             config_block =&gt; q{
 [% IF AP_VERSION == 2 %]
  eval { use Apache2 };
  eval { use Apache::compat };
 [% END %]
 &lt;Location /myapp&gt;
  AllowOverride None
  SetHandler perl-script
  PerlSetVar approot [% cwd %]
  PerlHandler MyApp
  Options +ExecCGI
 &lt;/Location&gt;
 });</code></pre><h2>DESCRIPTION</h2>
<p>This is the class for defining a apache web server to be used in RunApp.</p> <h2>CONSTRUCTOR</h2> <h3>new (%arg)</h3>
<p>Required arg:</p>
<dl> 
<dt>root</dt> 
<dd>The root for the apache instance.</dd> 
<dt>apxs</dt> 
 
<dt>httpd</dt> 
<dd>If &quot;apxs&quot; is specified, &quot;httpd&quot; will be derived from it.</dd> 
<dt>required_modules</dt> 
<dd>A arrayref to the apache modules required.</dd> 
<dt>config_block</dt> 
<dd>The config block that will be the <i>extra</i> block in the template used by RunApp::Template::Apache.</dd> 
<dt>CTL</dt> 
<dd>The class for handling apachectl. The default is RunApp::Control::AppControl. You can also use RunApp::Control::ApacheCtl.</dd> 
<dt>CONF</dt> 
<dd>The class for handling apache config. The default is RunApp::Template::Apache. It is used in the &quot;build&quot; phase of RunApp</dd>
</dl> <h2>SEE ALSO</h2>
<p>RunApp, RunApp::Control::Apache, RunApp::Template::Apache, App::Control</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p>
<p>Refactored from works by Leon Brocard &lt;acme@astray.com&gt; and Tom Insam &lt;tinsam@fotango.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-5, Fotango Ltd.</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
