---
title: "Bundle::Apache::ASP::Extra(3)"
name: "bundle-apache-asp-extra"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bundle-apache-asp-extra/"
description: "Bundle::Apache::ASP::Extra – This bundle contains extra modules used by Apache::ASP."
---

<pre>  Bundle::Apache::ASP::Extra - Install modules that provide additional functionality to Apache::ASP
</pre> <h2>SYNOPSIS</h2>
<pre><code> perl -MCPAN -e 'install Bundle::Apache::ASP::Extra'</code></pre><h2>CONTENTS</h2>
<p>Bundle::Apache::ASP - Base for Apache::ASP installation</p>
<p>CGI		 - Required for file upload, make test, and command line ./cgi/asp script</p>
<p>HTML::Parser - Required for HTML::FillInForm</p>
<p>HTML::Clean	 - Compress text/html with Clean config or $Response-&gt;{Clean} set to 1-9</p>
<p>Net::SMTP	 - Runtime errors can be mailed to the webmaster with MailErrorTo config</p>
<p>Devel::Symdump	 - Used for StatINC setting, which reloads modules dynamically</p>
<p>Apache::DBI	 - Cache database connections per process</p>
<p>Compress::Zlib - Gzip compress HTML output on the fly</p>
<p>Time::HiRes - Sub second timing of execution with Debug 3 or -3 enabled</p>
<p>HTML::FillInForm - FormFill functionality which autofills HTML forms from form data</p>
<p>HTML::SimpleParse - Required for SSI filtering with Apache::SSI</p>
<p>XML::XSLT - Required for XSLT support. May also use XML::Sablotron and XML::LibXSLT for this, which are not part of this bundle.</p> <h2>DESCRIPTION</h2>
<p>This bundle contains extra modules used by Apache::ASP.</p> <h2>AUTHOR</h2>
<p>Joshua Chamas</p>
