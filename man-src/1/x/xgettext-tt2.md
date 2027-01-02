---
title: "xgettext-tt2(1)"
name: "xgettext-tt2"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgettext-tt2/"
description: "xgettext-tt2 – Extract translatable strings from Template Toolkit 2 templates"
---

<p>xgettext-tt2 – Extract translatable strings from Template Toolkit 2 templates</p> <h2>SYNOPSIS</h2>
<pre><code>    xgettext-tt2 [OPTIONS] INPUTFILES
    xgettext-tt2 [OPTIONS] --files-from=FILELIST</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>xgettext-tt2</b> extracts translatable strings from templates for the Template Toolkit version 2 (see &lt;http://www.template-toolkit.org&gt;).</p>
<p>For an overview of all command line options try the command &quot;perldoc Locale::XGettext&quot; or &quot;man Locale::XGettext&quot;. The online version of the manual page is available at &lt;https://github.com/gflohr/Locale-XGettext/blob/master/lib/Locale/XGettext.pod&gt;.</p> <h2>DEFAULT KEYWORDS</h2>
<p>The program uses the following built-in default keywords supported by Template::Plugin::Gettext:</p>
<ul> <li>gettext:1</li> <li>ngettext:1,2</li> <li>pgettext:1c,2</li> <li>gettextp:1,2c</li> <li>npgettext:1c,2,3</li> <li>ngettextp:1,2,3c</li> <li>xgettext:1</li> <li>nxgettext:1,2</li> <li>pxgettext:1c,2</li> <li>xgettextp:1,2c</li> <li>npxgettext:1c,2,3</li> <li>nxgettextp:1,2,3c</li>
</ul> <h2>DEFAULT KEYWORDS</h2>
<p>The program has the following built-in default flags supported by Template::Plugin::Gettext:</p>
<ul> <li>xgettext:1:perl-brace-format</li> <li>nxgettext:1:perl-brace-format</li> <li>nxgettext:2:perl-brace-format</li> <li>pxgettext:2:perl-brace-format</li> <li>xgettextp:1:perl-brace-format</li> <li>npxgettext:2:perl-brace-format</li> <li>npxgettext:3:perl-brace-format</li> <li>nxgettextp:1:perl-brace-format</li> <li>nxgettextp:2:perl-brace-format</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2018 Guido Flohr (http://www.guido-flohr.net/). License LGPLv3+: GNU General Public License version 3 or later &lt;http://gnu.org/licenses/lgpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. Copyright (C) 2016-2018 Guido Flohr &lt;guido.flohr@cantanea.com&gt;, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>Template, Locale::XGettext, Template::Plugin::Gettext, xgettext, perl</p>
