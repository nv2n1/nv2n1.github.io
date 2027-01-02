---
title: "Catalyst::Manual::Deployment::SharedHosting(3)"
name: "catalyst-manual-deployment-sharedhosting"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-manual-deployment-sharedhosting/"
description: "Catalyst::Manual::Deployment::SharedHosting – Deploying Catalyst on Shared Hosting"
---

<p>Catalyst::Manual::Deployment::SharedHosting – Deploying Catalyst on Shared Hosting</p> <h2>Catalyst on shared hosting</h2>
<p>So, you want to put your Catalyst application out there for the whole world to see, but you don't want to break the bank. There is an answer - if you can get shared hosting with FastCGI and a shell, you can install your Catalyst app in a local directory on your shared host. First, run</p>

<pre>    perl -MCPAN -e shell
</pre>
<p>and go through the standard CPAN configuration process. Then exit without installing anything. Next, download the latest local::lib package and follow its 'bootstrap' instructions to get it installed and the local configuration added to your &quot;~/.bashrc&quot;.</p>
<p>Now log out, then back in again (or run &quot;. .bashrc&quot; if you prefer).</p>
<p>Now you can install the modules you need using CPAN as normal; they will be installed into your local directory, and Perl will pick them up. Finally, change into the root directory of your virtual host, and symlink your application's script directory:</p>

<pre>    cd path/to/mydomain.com
    ln -s ~/lib/MyApp/script script
</pre>
<p>And add the following lines to your .htaccess file (assuming the server is setup to handle .pl as fcgi - you may need to rename the script to myapp_fastcgi.fcgi and/or use a SetHandler directive):</p>

<pre>  RewriteEngine On
  RewriteCond %{REQUEST_URI} !^/?script/myapp_fastcgi.pl
  RewriteRule ^(.*)$ script/myapp_fastcgi.pl/$1 [PT,L]
</pre>
<p>Now &quot;http://mydomain.com/&quot; should now Just Work. Congratulations, now you can tell your friends about your new website.</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>COPYRIGHT</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
