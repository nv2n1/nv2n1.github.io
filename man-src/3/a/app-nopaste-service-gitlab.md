---
title: "App::Nopaste::Service::GitLab(3)"
name: "app-nopaste-service-gitlab"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-service-gitlab/"
description: "App::Nopaste::Service::GitLab – Service provider for GitLab snippets"
---

<p>App::Nopaste::Service::GitLab – Service provider for GitLab snippets</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>NAME</h2>
<p>App::Nopaste::Service::GitLab - Service provider for GitLab snippets</p> <h2>VERSION</h2>
<p>version 1.012</p> <h2>GitLab Authorization</h2>
<p>In order to create snippets you have to get a token. You can get this from the Profile section of your GitLab install, under &quot;personal access tokens.&quot;</p>
<p>In your ~/.gitconfig file, add a section like this:</p>

<pre>    [gitlab]
    token = YOUR-TOKEN
    host  = your.gitlab-hostname.example.com
</pre>
<p>That's it!</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES, &lt;rjbs@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
