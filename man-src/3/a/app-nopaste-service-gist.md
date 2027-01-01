---
title: "App::Nopaste::Service::Gist(3)"
name: "app-nopaste-service-gist"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-service-gist/"
description: "App::Nopaste::Service::Gist – Service provider for GitHub gist - http://gist.github.com/"
---

<p>App::Nopaste::Service::Gist – Service provider for GitHub gist - http://gist.github.com/</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>GitHub Authorization</h2>
<p>In order to create gists you have to get an oauth token. That could be easily obtained via curl:</p>

<pre>    curl -X POST 'https://USERNAME:PASSWORD@api.github.com/authorizations' \
        -d '{&quot;scopes&quot;:[&quot;gist&quot;],&quot;note&quot;:&quot;App::Nopaste&quot;}'
</pre>
<p>or you can use this module to do the same:</p>

<pre>    perl -MApp::Nopaste::Service::Gist -e 'App::Nopaste::Service::Gist-&gt;create_token'
</pre>
<p>You can also generate a token by navigating to &lt;https://github.com/settings/tokens&gt; and generate a new token with the 'Create gists' ability.</p>
<p>Then, export the resulting token as the the &quot;GITHUB_OAUTH_TOKEN&quot; environment variable. This will grant gist rights to App::Nopaste (or anything else that Don't worry, you can revoke access rights anytime from the GitHub profile settings.</p>
<p>Alternatively, you can export the &quot;GITHUB_USER&quot; and &quot;GITHUB_PASSWORD&quot; environment variables, just like for the gist &lt;https://github.com/defunkt/gist&gt; utility.</p>
<p>You can also simply store your credentials in plaintext in <i>~/.github</i> as in:</p>

<pre>    login bob
    password ilikeducks
</pre>
<p>That's it!</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES, &lt;rjbs@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
