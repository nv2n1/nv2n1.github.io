---
title: "Term::UI::History(3)"
name: "term-ui-history"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-ui-history/"
description: "Term::UI::History – history function"
---

<p>Term::UI::History – history function</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::UI::History qw[history];
    history("Some message");
    ### retrieve the history in printable form
    $hist  = Term::UI::History-&gt;history_as_string;
    ### redirect output
    local $Term::UI::History::HISTORY_FH = \*STDERR;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides the &quot;history&quot; function for &quot;Term::UI&quot;, printing and saving all the &quot;UI&quot; interaction.</p>
<p>Refer to the &quot;Term::UI&quot; manpage for details on usage from &quot;Term::UI&quot;.</p>
<p>This module subclasses &quot;Log::Message::Simple&quot;. Refer to its manpage for additional functionality available via this package.</p> <h2>FUNCTIONS</h2> <h3>history(&quot;message string&quot; [,VERBOSE])</h3>
<p>Records a message on the stack, and prints it to &quot;STDOUT&quot; (or actually $HISTORY_FH, see the &quot;GLOBAL VARIABLES&quot; section below), if the &quot;VERBOSE&quot; option is true.</p>
<p>The &quot;VERBOSE&quot; option defaults to true.</p> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt>$HISTORY_FH</dt> 
<dd>This is the filehandle all the messages sent to &quot;history()&quot; are being printed. This defaults to *STDOUT.</dd>
</dl> <h2>See Also</h2>
<p>&quot;Log::Message::Simple&quot;, &quot;Term::UI&quot;</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This module is copyright (c) 2005 Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
