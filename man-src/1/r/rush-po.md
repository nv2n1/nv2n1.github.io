---
title: "rush-po(1)"
name: "rush-po"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rush-po/"
description: "rush-po – extracts translatable strings from rush.rc file"
---

<p>rush-po – extracts translatable strings from <b>rush.rc</b> file</p> <h2>SYNOPSIS</h2>
<p>rush-po [-o POFILE] [--output=POFILE] FILE</p><p>rush-po -h | --help</p><h2>DESCRIPTION</h2>
<p>Extracts translatable strings from <b>rush</b> configuration file <i>FILE</i>.</p>
<p>Produces on output a valid portable object (PO) file that can be compiled into localization file using <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, </b><b>--help</b></dt> 
<dd>Print a short help summary and exit.</dd> 
<dt><b>-o, </b><b>--output=</b><i>FILE</i></dt> 
<dd>Write output to <i>FILE</i>, instead of the standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>rush.rc</b>(5), <b>rush</b>(8), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>BUG REPORTS</h2>
<p>Report bugs to &lt;bug-rush@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019 Sergey Poznyakoff <br/> License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
