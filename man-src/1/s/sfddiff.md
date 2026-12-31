---

title: "sfddiff(1)"
name: "sfddiff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfddiff/"
description: "sfddiff – compare two font files"
---

<p>sfddiff – compare two font files</p> <h2>SYNOPSIS</h2>
<pre><code>sfddiff [--help] [--ignorehints] [--ignorenames] [--ignoregpos] [--ignoregsub] [--ignorebitmaps] [--exact] [--warn] [--merge outfile] [--usage] [--version] fontfile1 fontfile2</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>sfddiff</b> compares two font files, which may be in any format that <b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1) can read. It will notice the following differences:</p>
<dl> 
<dt>1)</dt> 
<dd>Characters are present in one font but not in the other.</dd> 
<dt>2)</dt> 
<dd>Characters are present in both fonts but have different sets of outlines or references. The outlines may be compared so that only exact matches are accepted, or so that a fuzzier match is used. Similarly references may need to match exactly, or may be matched after an unlink. This fuzzy comparison is useful when comparing truetype and postscript fonts, or when comparing a font with references to one without.</dd> 
<dt>3)</dt> 
<dd>The PostScript hints or TrueType instructions are different.</dd> 
<dt>4)</dt> 
<dd>The font names (the TrueType 'name' tables) differ.</dd> 
<dt>5)</dt> 
<dd>The kerning (and other 'gpos' information) differs.</dd> 
<dt>6)</dt> 
<dd>The ligatures (and other 'gsub' information) differ.</dd> 
<dt>7)</dt> 
<dd>Any bitmap strikes present in one font but not in the other.</dd> 
<dt>8)</dt> 
<dd>Any bitmap characters present in one strike of one font but not in the equivalent strike of the other.</dd> 
<dt>9)</dt> 
<dd>Any bitmap characters which differ.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Provide a description with a list of the available options.</dd> 
<dt><b>--ignorehints</b></dt> 
<dd>Suppress the reporting of hint/instruction differences.</dd> 
<dt><b>--ignoregpos</b></dt> 
<dd>Suppress the reporting of kerning (and other 'gpos') differences.</dd> 
<dt><b>--ignoregsub</b></dt> 
<dd>Suppress the reporting of ligature (and other 'gsub') differences.</dd> 
<dt><b>--ignorenames</b></dt> 
<dd>Suppress the reporting of name string differences.</dd> 
<dt><b>--ignorebitmaps</b></dt> 
<dd>Suppress the reporting of bitmap differences.</dd> 
<dt><b>--exact</b></dt> 
<dd>Require outlines to match exactly.</dd> 
<dt><b>--warn</b></dt> 
<dd>Warn if the outlines/references are slightly different.</dd> 
<dt><b>--merge</b> <i>outfile</i></dt> 
<dd>Store a merged version of the two fonts into the specified output file. The merged data will be based on <i>sfdfile1</i>, any characters present in <i>sfdfile2</i> but not in <i>sfdfile1</i> will be added, and the outlines of <i>sfdfile2</i> will be placed in the background. Finally, for any characters with different outlines or references the background of the character will contain the outlines from <i>sfdfile2</i> (references will be unlinked into outlines and those outlines also will be added).</dd> 
<dt><b>--usage</b></dt> 
<dd>Display the usage description.</dd> 
<dt><b>--version</b></dt> 
<dd>Display the current version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fontforge/">fontforge</a></b>(1)</p>
<p>The HTML version of the <b>FontForge</b> manual, available online at: http://fontforge.sourceforge.net/.</p> <h2>NOTE</h2>
<p><b>FontForge</b> used to be called <b>PfaEdit</b>.</p> <h2>AUTHORS</h2>
<p><b>FontForge</b> is Copyright © 2000–2014 by George Williams, and is currently maintained by the FontForge development team. See /usr/share/doc/fontforge/AUTHORS for a comprehensive list of contributors.</p> <h2>LICENSE</h2>
<p>The <b>sfddiff</b> program is licensed under GPLv3+: GNU GPL version 3 or later (http://gnu.org/licenses/gpl.html) with many parts covered by a BSD license (http://fontforge.org/license.html). Please read the LICENSE file included in the FontForge distribution for details, or see https://github.com/fontforge/fontforge/blob/master/LICENSE.</p>
<p>FontForge is available as a whole under the terms of the GNU GPL (http://www.gnu.org/copyleft/gpl.html), version 3 or any later version. However, almost all of its parts are available under the &quot;revised BSD license&quot; (http://www.law.yi.org/~sfllaw/talks/bsd.pdf) because FontForge was mostly written by George Williams, using that license.</p>
<p>The Revised BSD License is very permissive, and allows for code to be combined with other code under other licenses.</p>
<p>There are many useful libraries available under copyleft libre licenses, such as the LGPL and GPL, which FontForge started to use in 2012.</p>
<p>For example, Pango and Cairo are available under the LGPL.</p>
<p>Some features added since 2012 are licensed by their individual developers under the GPLv3.</p> <h2>BUGS</h2>
<p>See the FontForge Github Issue Tracker, at https://github.com/fontforge/fontforge/issues/.</p>
