---
title: "App::Nopaste::Command(3)"
name: "app-nopaste-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-nopaste-command/"
description: "App::Nopaste::Command – command-line utility for App::Nopaste"
---

<p>App::Nopaste::Command – command-line utility for App::Nopaste</p> <h2>VERSION</h2>
<p>version 1.013</p> <h2>DESCRIPTION</h2>
<p>This application will take some text on STDIN and give you a URL on STDOUT.</p>
<p>You may also specify files as arguments, they will be concatenated together into one large nopaste.</p> <h2>OPTIONS</h2> <h3>-d, --desc</h3>
<p>The one line description of your paste. The default is usually the first few characters of your text.</p> <h3>-n, --name</h3>
<p>Your nickname, usually displayed with the paste. Default: $NOPASTE_NICK then $USER.</p> <h3>-l, --lang</h3>
<p>The language of the nopaste. The values accepted depend on the nopaste service. There is no mapping done yet. Default: perl.</p> <h3>-c, --chan</h3>
<p>The channel for the nopaste, not always relevant. Usually tied to a pastebot in that channel which will announce your paste.</p> <h3>-s, --services</h3>
<p>The nopaste services to try, in order. You may also specify this in $NOPASTE_SERVICES (space-separated list of service names, e.g. &quot;Shadowcat Gist&quot;).</p> <h3>-L, --list</h3>
<p>List available nopaste services.</p> <h3>-x, --copy</h3>
<p>If specified, automatically copy the URL to your clipboard, using the Clipboard module.</p> <h3>-p, --paste</h3>
<p>If specified, use only the clipboard as input, using the Clipboard module.</p> <h3>-o, --open</h3>
<p>If specified, automatically open the URL using Browser::Open. Browser::Open tries a number of different browser commands depending on your OS.</p> <h3>--private</h3>
<p>If specified, the paste access will be restricted to those that know the URL.</p> <h3>-q, --quiet</h3>
<p>If specified, do not warn or complain about broken services.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=App-Nopaste&gt; (or bug-App-Nopaste@rt.cpan.org &lt;mailto:bug-App-Nopaste@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &lt;sartak@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
