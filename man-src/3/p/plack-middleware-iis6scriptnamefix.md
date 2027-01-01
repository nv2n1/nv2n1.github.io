---
title: "Plack::Middleware::IIS6ScriptNameFix(3)"
name: "plack-middleware-iis6scriptnamefix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-iis6scriptnamefix/"
description: "Plack::Middleware::IIS6ScriptNameFix – fixes wrong SCRIPT_NAME and PATH_INFO that IIS6 sets"
---

<p>Plack::Middleware::IIS6ScriptNameFix – fixes wrong SCRIPT_NAME and PATH_INFO that IIS6 sets</p> <h2>SYNOPSIS</h2>
<pre><code>  # in your app.psgi
  use Plack::Builder;
  builder {
    enable "IIS6ScriptNameFix";
    $app;
  };
  # Or from the command line
  plackup -s FCGI -e 'enable "IIS6ScriptNameFix"' /path/to/app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>This middleware fixes wrong &quot;SCRIPT_NAME&quot; and &quot;PATH_INFO&quot; set by IIS6.</p> <h2>OPTIONS</h2>
<dl> 
<dt>force</dt> 
<dd>By default, this middleware checks if &quot;SERVER_SOFTWARE&quot; PSGI environment matches what Microsoft IIS server 6-9 would set for FastCGI. By setting &quot;force&quot; to true (1), this middleware always applies the fix, regardless of the &quot;SERVER_SOFTWARE&quot; string. <p>Use this option if the environment is broken similar to IIS, or if the IIS is updated and the regular expression in this module doesn't match any more e.g. you're running IIS 10.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Florian Ragwitz</p>
