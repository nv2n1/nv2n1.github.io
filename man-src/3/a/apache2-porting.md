---
title: "Apache2::porting(3)"
name: "apache2-porting"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-porting/"
description: "Apache2::porting – a helper module for mod_perl 1.0 to mod_perl 2.0 porting"
---

<p>Apache2::porting -- a helper module for mod_perl 1.0 to mod_perl 2.0 porting</p> <h2>Synopsis</h2>
<pre><code>  # either add at the very beginning of startup.pl
  use Apache2::porting;
  # or httpd.conf
  PerlModule Apache2::porting
  # now issue requests and look at the error_log file for hints</code></pre><h2>Description</h2>
<p>&quot;Apache2::porting&quot; helps to port mod_perl 1.0 code to run under mod_perl 2.0. It doesn't provide any back-compatibility functionality, however it knows to trap methods calls that are no longer in the mod_perl 2.0 API and tell what should be used instead if at all. If you attempts to use mod_perl 2.0 methods without first loading the modules that contain them, it will tell you which modules you need to load. Finally if your code tries to load modules that no longer exist in mod_perl 2.0 it'll also tell you what are the modules that should be used instead.</p>
<p>&quot;Apache2::porting&quot; communicates with users via the <i>error_log</i> file. Every time it traps a problem, it logs the solution (if it finds one) to the error log file. If you use this module coupled with &quot;Apache2::Reload&quot; you will be able to port your applications quickly without needing to restart the server on every modification.</p>
<p>It starts to work only when child process start and doesn't work for the code that gets loaded at the server startup. This limitation is explained in the Culprits section.</p>
<p>It relies heavily on &quot;ModPerl::MethodLookup&quot;. which can also be used manually to lookup things.</p> <h2>Culprits</h2>
<p>&quot;Apache2::porting&quot; uses the &quot;UNIVERSAL::AUTOLOAD&quot; function to provide its functionality. However it seems to be impossible to create &quot;UNIVERSAL::AUTOLOAD&quot; at the server startup, Apache segfaults on restart. Therefore it performs the setting of &quot;UNIVERSAL::AUTOLOAD&quot; only during the <i>child_init</i> phase, when child processes start. As a result it can't help you with things that get preloaded at the server startup.</p>
<p>If you know how to resolve this problem, please let us know. To reproduce the problem try to use an earlier phase, e.g. &quot;PerlPostConfigHandler&quot;:</p>

<pre>  Apache2::ServerUtil-&gt;server-&gt;push_handlers(PerlPostConfigHandler =&gt; \&amp;porting_autoload);
</pre>
<p>META: Though there is a better solution at work, which assigns AUTOLOAD for each class separately, instead of using UNIVERSAL. See the discussion on the dev list (hint: search the archive for EazyLife)</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
