---
title: "Apache::Singleton(3)"
name: "apache-singleton"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-singleton/"
description: "Apache::Singleton – Singleton class for mod_perl"
---

<p>Apache::Singleton – Singleton class for mod_perl</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  package Printer;
  # default:
  #   Request for mod_perl env
  #   Process for non-mod_perl env
  use base qw(Apache::Singleton);
  package Printer::PerRequest;
  use base qw(Apache::Singleton::Request);
  package Printer::PerProcess;
  use base qw(Apache::Singleton::Process);</code></pre><h2>DESCRIPTION</h2>
<p>Apache::Singleton works the same as Class::Singleton, but with various object lifetime (<b>scope</b>). See Class::Singleton first.</p> <h2>OBJECT LIFETIME</h2>
<p>By inheriting one of the following sublasses of Apache::Singleton, you can change the scope of your object.</p>
<dl> 
<dt>Request</dt> 
<dd> <pre>  use base qw(Apache::Singleton::Request);
    </pre> <p>One instance for one request. Apache::Singleton will remove instance on each request. Implemented using mod_perl &quot;pnotes&quot; API. In mod_perl environment (where $ENV{MOD_PERL} is defined), this is the default scope, so inheriting from Apache::Singleton would do the same effect.</p> <p><b>NOTE</b>: You need &quot;PerlOptions +GlobalRequest&quot; in your apache configuration in order to use the <i>Request</i> lifetime method.</p> </dd> 
<dt>Process</dt> 
<dd> <pre>  use base qw(Apache::Singleton::Process);
    </pre> <p>One instance for one httpd process. Implemented using package global. In non-mod_perl environment, this is the default scope, and you may notice this is the same beaviour with Class::Singleton ;)</p> <p>So you can use this module safely under non-mod_perl environment.</p> </dd>
</dl> <h2>CREDITS</h2>
<p>Original idea by Matt Sergeant &lt;matt@sergeant.org&gt; and Perrin Harkins &lt;perrin@elem.com&gt;.</p>
<p>Initial implementation and versions 0.01 to 0.07 by Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;.</p> <h2>SEE ALSO</h2>
<p>Apache::Singleton::Request, Apache::Singleton::Process, Class::Singleton</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://github.com/mschout/apache-singleton&gt; and may be cloned from &lt;git://github.com/mschout/apache-singleton.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to bug-apache-singleton@rt.cpan.org or through the web interface at: <br/> http://rt.cpan.org/Public/Dist/Display.html?Name=Apache-Singleton</p> <h2>AUTHOR</h2>
<p>Michael Schout &lt;mschout@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Michael Schout.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
