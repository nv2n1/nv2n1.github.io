---
title: "App::Nopaste::Service::Mojopaste(3)"
name: "app-nopaste-service-mojopaste"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-service-mojopaste/"
description: "App::Nopaste::Service::Mojopaste – Service provider for mojopaste"
---

<p>App::Nopaste::Service::Mojopaste – Service provider for mojopaste</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>USAGE</h2>
<p>By default the mojopaste installed at http://p.thorsen.pm/ is used.</p>
<p>Point to your local App::mojopaste instance by setting the NOPASTE_MOJOPASTE_WEBPATH environment variable</p>
<p>For example:</p>

<pre>  # export NOPASTE_MOJOPASTE_WEBPATH=http://paste.local
  # cat /proc/cpuinfo | nopaste -s Mojopaste
</pre> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Dean Hamstead, &lt;dean@bytefoundry.com.au&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
