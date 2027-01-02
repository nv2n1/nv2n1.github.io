---
title: "NetSDS::Translate(3)"
name: "netsds-translate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-translate/"
description: "NetSDS::Translate – simple API to gettext"
---

<p>NetSDS::Translate – simple API to gettext</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Translate;
        my $trans = NetSDS::Translate-&gt;new(
                lang =&gt; 'ru',
                domain =&gt; 'NetSDS-IVR',
        );
        print $trans-&gt;translate("Detect CallerID");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Translate&quot; module provides API to gettext translation subsystem</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new(%params)</b> - class constructor</dt> 
<dd> <pre>    my $trans = NetSDS::Translate-&gt;new(
                lang =&gt; 'ru',
                domain =&gt; 'NetSDS-IVR',
        );
    </pre> </dd> 
<dt><b>translate($string)</b> - translate string</dt> 
<dd>Return translated string.  <pre>        print $trans-&gt;translate(&quot;All ok&quot;);
    </pre> </dd>
</dl> <h2>TODO</h2>
<p>1. Make configurable language to locale conversion in constructor.</p>
<p>2. Implement placeholders support provided by gettext.</p> <h2>SEE ALSO</h2>
<p>Locale::gettext</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
