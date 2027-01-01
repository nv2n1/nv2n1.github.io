---
title: "XMLTV::GUI(3)"
name: "xmltv-gui"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmltv-gui/"
description: "XMLTV::GUI"
---

<pre>    XMLTV::GUI - Handles the choice of UI for XMLTV
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use XMLTV::GUI;
    my $gui_type = get_gui_type($opt_gui);
    where $opt_gui is the commandline option given for --gui and $gui_type is
    one of 'term+progressbar', 'term' and 'tk'.</code></pre><p>Determines the type of output the user has requested for XMLTV to communicate through.</p><h2>AUTHOR</h2>
<p>Andy Balaam, axis3x3@users.sourceforge.net. Distributed as part of the xmltv package.</p> <h2>SEE ALSO</h2>
<p>XMLTV</p>
