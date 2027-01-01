---

title: "mech-dump(1)"
name: "mech-dump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mech-dump/"
description: "mech-dump – Dumps information about a web page"
---

<p>mech-dump – Dumps information about a web page</p> <h2>VERSION</h2>
<p>version 2.22</p> <h2>SYNOPSIS</h2>
<p>mech-dump [options] [file|url]</p><p>Options:</p><pre><code>    --headers              Dump HTTP response headers
    --forms                Dump table of forms (default action)
    --links                Dump table of links
    --images               Dump table of images
    --all                  Dump all four of the above, in that order
    --text                 Dumps the textual part of the web page
    --user=user            Set the username
    --password=pass        Set the password
    --cookie-file=filename Set the filename to use for persistent cookies
    --agent=agent          Specify the UserAgent to pass
    --agent-alias=alias
                           Specify the alias for the UserAgent to pass.
                           Pick one of:
                               * Windows IE 6
                               * Windows Mozilla
                               * Mac Safari
                               * Mac Mozilla
                               * Linux Mozilla
                               * Linux Konqueror
    --absolute             Show URLs as absolute, even if relative in the page
    --help                 Show this message</code></pre><p>The order of the options specified is relevant. Repeated options get repeated dumps.</p><p>"mech-dump" will only work on HTML documents when used on remote URLs, but will assume any local file you pass it is HTML. If it is not, there won't be any usable results.</p><p>Proxy settings are specified through the environment (e.g. "http_proxy=http://proxy.my.place/"). See LWP::UserAgent for details.</p><h2>SEE ALSO</h2>
<p>WWW::Mechanize</p> <h2>AUTHOR</h2>
<p>Andy Lester &lt;andy at petdance.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Andy Lester.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
