---
title: "unicode(3)"
name: "unicode"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode/"
description: "unicode – Implementation of Unicode normalization"
---

<p>unicode – Implementation of Unicode normalization</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require unicode 1.1.1</p><p>::unicode::fromstring string</p><p>::unicode::tostring uclist</p><p>::unicode::normalize form uclist</p><p>::unicode::normalizeS form string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation in Tcl of the Unicode normalization forms.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::unicode::fromstring</b> <i>string</i></dt> 
<dd>Converts <i>string</i> to list of integer Unicode character codes which is used in <b>unicode</b> for internal string representation.</dd> 
<dt><b>::unicode::tostring</b> <i>uclist</i></dt> 
<dd>Converts list of integers <i>uclist</i> back to Tcl string.</dd> 
<dt><b>::unicode::normalize</b> <i>form</i> <i>uclist</i></dt> 
<dd>Normalizes Unicode characters list <i>ulist</i> according to <i>form</i> and returns the normalized list. Form <i>form</i> takes one of the following values: <i>D</i> (canonical decomposition), <i>C</i> (canonical decomposition, followed by canonical composition), <i>KD</i> (compatibility decomposition), or <i>KC</i> (compatibility decomposition, followed by canonical composition).</dd> 
<dt><b>::unicode::normalizeS</b> <i>form</i> <i>string</i></dt> 
<dd>A shortcut to ::unicode::tostring [unicode::normalize \$form [::unicode::fromstring \$string]]. Normalizes Tcl string and returns normalized string.</dd>
</dl> <h2>EXAMPLES</h2> <pre>% ::unicode::fromstring &quot;\u0410\u0411\u0412\u0413&quot;
1040 1041 1042 1043
% ::unicode::tostring {49 50 51 52 53}
12345
%
</pre> <pre>% ::unicode::normalize D {7692 775}
68 803 775
% ::unicode::normalizeS KD &quot;\u1d2c&quot;
A
%
</pre> <h2>REFERENCES</h2>
<dl> 
<dt>[1]</dt> 
<dd>&quot;Unicode Standard Annex #15: Unicode Normalization Forms&quot;, (<i>http://unicode.org/reports/tr15/</i>)</dd>
</dl> <h2>AUTHORS</h2>
<p>Sergei Golovan</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>stringprep</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>stringprep(3tcl)</p> <h2>KEYWORDS</h2>
<p>normalization, unicode</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007, Sergei Golovan &lt;sgolovan@nes.ru&gt;
</pre>
