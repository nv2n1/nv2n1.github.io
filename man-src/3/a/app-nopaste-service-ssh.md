---
title: "App::Nopaste::Service::ssh(3)"
name: "app-nopaste-service-ssh"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-service-ssh/"
description: "App::Nopaste::Service::ssh – Copies files to your server using scp"
---

<p>App::Nopaste::Service::ssh – Copies files to your server using scp</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>NOPASTE_SSH_SERVER</dt> 
<dd>The hostname to which you ssh. The left-hand side of the colon in the scp. For example: &quot;sartak.org&quot;.</dd> 
<dt>NOPASTE_SSH_DOCROOT</dt> 
<dd>The path on disk for your pastes. For example: &quot;public_html/paste&quot;.</dd> 
<dt>NOPASTE_SSH_WEBPATH</dt> 
<dd>The path for URLs. For example: &quot;http://sartak.org/paste&quot;.</dd> 
<dt>NOPASTE_SSH_MODE</dt> 
<dd>Octal permissions mode to set for the temporary file before uploading. For example: 0644.</dd> 
<dt>NOPASTE_SSH_USE_DESCRIPTION</dt> 
<dd>Use the supplied description in the paste filename for easier identification of pastes. Defaults to the source filename, if any, but is overridden by an explicit &quot;-d&quot; or &quot;--description&quot; command line argument.</dd>
</dl> <h2>APACHE CONFIGURATION RECOMMENDATIONS</h2>
<p>The following is a recommended Apache configuration you can drop into &quot;.htaccess&quot; in your paste dir.</p>

<pre>    RemoveHandler .cgi
    RemoveHandler .pl
    AddDefaultCharset utf-8
    Options -ExecCGI -FollowSymLinks -Includes -MultiViews
</pre>
<p>It prevents common means of script execution so that &quot;.pl&quot; and &quot;.cgi&quot; files won't run and defaults the character set to UTF-8 so browsers don't have to guess wrong.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Kevin Falcone &lt;falcone@cpan.org</p>
<p>Thomas Sibley &lt;trs@bestpractical.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
