---
title: "Locale::Po4a::RubyDoc(3)"
name: "locale-po4a-rubydoc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-rubydoc/"
description: "Locale::Po4a::RubyDoc – Convert Ruby Document data from/to PO files"
---

<p>Locale::Po4a::RubyDoc -- Convert Ruby Document data from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::RubyDoc is a module to help the translation of documentation in the Ruby Document (RD) format (a language used to document Ruby) into other [human] languages.</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module has been successfully tested on simple Ruby Document files covering a good part of the format syntax.</p>
<p>A known limitation is that it fails to properly recognize the stacked structure of input Ruby Document: this implies that when, for instance, an EnumListItem consists of more than one Block, only the first Block is actually recognized as EnumListItem, while the subsequent ones are considered just as TextBlocks...</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>This module supports the following option:</p>
<dl> 
<dt><b>puredoc</b></dt> 
<dd>Handle files entirely made of Ruby Document formatted text (without any &quot;=begin&quot; line). <p>By default, this module only handles Ruby Document formatted text between &quot;=begin&quot; and &quot;=end&quot; lines (hence ignoring, among other things, everything that precedes the first &quot;=begin&quot; line).</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::TransTractor</b>(3pm)</p> <h2>AUTHORS</h2>
<p>Francesco Poli &lt;invernomuto@paranoici.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 2016-2017 Francesco Poli &lt;invernomuto@paranoici.org&gt;
</pre>
<p>This work is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This work is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this work; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
<p>Parts of the code (such as many regular expressions) were adapted from the source of rdtool, under the terms of the GNU General Public License, version 2 or later. These parts are originally:</p>

<pre> Copyright © 2004      MoonWolf &lt;moonwolf@moonwolf.com&gt;
 Copyright © 2011-2012 Youhei SASAKI &lt;uwabami@gfd-dennou.org&gt;
</pre>
<p>The initialize code was adapted from the source of Locale::Po4a::Text, under the terms of the GNU General Public License, version 2 or later. This code was originally:</p>

<pre> Copyright © 2005-2008 Nicolas FRANÇOIS &lt;nicolas.francois@centraliens.net&gt;
</pre>
