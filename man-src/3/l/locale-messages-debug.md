---
title: "Locale::Messages::Debug(3)"
name: "locale-messages-debug"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-messages-debug/"
description: "Locale::Messages::Debug – Debug libint-perl Features"
---

<p>Locale::Messages::Debug – Debug libint-perl Features</p> <h2>SYNOPSIS</h2>
<pre><code> use Locale::Messages::Debug;</code></pre><h2>DESCRIPTION</h2>
<p>Message translation with libintl-perl relies on a correct setup and to a certain extent on features of the operating system. There are many things that can go wrong. This module aims to help you, when problems occur. It is not meant to be used in production code!</p>
<p>The module was introduced with libintl-perl version 1.30.</p> <h2>FUNCTIONS</h2>
<p>The module exports by default nothing. Every function has to be imported explicitely.</p>
<dl> 
<dt><b>debug_gettext MSGID</b></dt> 
<dd>Tries to retrieve a translation for <b>MSGID</b>. <p>The function returns a list of hints in string form or the same list as one new-line separated string in scalar context;</p> <p>Example:</p>  <pre>    my @hints = debug_gettext &quot;Hello, world!&quot;;
    foreach my $hint (@hints) {
        print &quot;hint\n&quot;;
    }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (C) 2002-2026 Guido Flohr &lt;http://www.guido-flohr.net/&gt; (&lt;mailto:guido.flohr@cantanea.com&gt;), all rights reserved. See the source code for details!code for details!</p> <h2>SEE ALSO</h2>
<p><b>Locale::Messages</b>(3pm), <b>Locale::TextDomain</b>(3pm), <b>Locale::gettext_pp</b>(3pm), <b>Encode</b>(3pm), <b>perllocale</b>(3pm), <b>POSIX</b>(3pm), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b><a href="/docs/linux/man/1-gettext/">gettext</a></b>(1), <b><a href="/docs/linux/man/3-gettext/">gettext</a></b>(3)</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 187:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
