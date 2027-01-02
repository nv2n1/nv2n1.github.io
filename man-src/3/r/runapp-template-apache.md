---
title: "RunApp::Template::Apache(3)"
name: "runapp-template-apache"
section: "3"
letter: "r"
url: "/docs/linux/man/3-runapp-template-apache/"
description: "RunApp::Apache – Apache control from RunApp"
---

<p>RunApp::Apache – Apache control from RunApp</p> <h2>SYNOPSIS</h2>
<pre><code> See RunApp::Apache</code></pre><h2>DESCRIPTION</h2>
<p>The class provides the default template for apache configuration. It uses Template Toolkit.</p> <h3>variables</h3>
<dl> 
<dt>timeout</dt> 
<dd>Default is 300.</dd> 
<dt>KeepAlive</dt> 
<dd>Default is Off.</dd> 
<dt>MaxKeepAliveRequests</dt> 
<dd>Default is 100.</dd> 
<dt>KeepAliveTimeout</dt> 
<dd>Default is 15.</dd> 
<dt>documentroot</dt> 
 
<dt>hostname</dt> 
 
<dt>port</dt> 
 
<dt>webmaster</dt> 
 
<dt>logformat</dt> 
<dd>Default is 'common'.</dd> 
<dt>AP_VERSION</dt> 
<dd>Shows the version of the apache used.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p>
<p>Refactored from works by Leon Brocard &lt;acme@astray.com&gt; and Tom Insam &lt;tinsam@fotango.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-5, Fotango Ltd.</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
