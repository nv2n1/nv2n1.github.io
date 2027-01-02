---
title: "DhMakePerl::PodParser(3)"
name: "dhmakeperl-podparser"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dhmakeperl-podparser/"
description: "DhMakePerl::PodParser – internal helper module for DhMakePerl"
---

<p>DhMakePerl::PodParser – internal helper module for DhMakePerl</p> <h2>SYNOPSIS</h2>
<p>DhMakePerl::PodParser is used by DhMakePerl to extract some information from the module-to-be-packaged. It sub-classes from Pod::Parser - Please refer to it for further documentation.</p><h2>METHODS</h2>
<dl> 
<dt>set_names</dt> 
<dd>Defines the names of the sections that should be fetched from the POD</dd> 
<dt>get</dt> 
<dd>Gets the contents for the specified POD section. The single argument should be one of the values given to &quot;set_names&quot;.</dd> 
<dt>cleanup</dt> 
<dd>Empties the information held by the parser object</dd> 
<dt>command</dt> 
<dd>Overrides base class' Pod::Parser command method. <p>Gets each of the POD's commands (sections), and defines how it should react to each of them. In this particular implementation, it basically filters out anything except for the &quot;=head&quot; sections defined in &quot;set_names&quot;.</p> </dd> 
<dt>add_text</dt> 
<dd>Hands back the text it received as it occurred in the input stream (see the Pod::Parser's documentation for verbatim, textblock and interior_sequence). <p>Content is ignored if more than 15 lines away from the section start.</p> </dd> 
<dt>verbatim</dt> 
<dd>Called by Pod::Parser for verbatim paragraphs. Redirected to &quot;add_text&quot;.</dd> 
<dt>textblock</dt> 
<dd>Called by Pod::Parser for ordinary text paragraphs. Redirected to &quot;add_text&quot;.</dd> 
<dt>interior_sequence</dt> 
<dd><b>interior_sequence()</b> is called by Pod::Parser when, eh, an interior sequence occurs in the text. Interior sequences are things like I&lt;...&gt;. <p>This implementation decodes &quot;gt&quot;, &quot;lt&quot;, &quot;sol&quot;, &quot;verbar&quot; and numeric character codes, all used by &quot;E&quot; escape.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Pod::Parser</p> <h2>AUTHOR</h2>
<dl> 
<dt>Paolo Molaro</dt> 
 
<dt>Documentation added by Gunnar Wolf and Damyan Ivanov</dt> 

</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<dl> 
<dt>Copyright (C) 2001, Paolo Molaro &lt;lupus@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2008, Gunnar Wolf &lt;gwolf@debian.org&gt;</dt> 
 
<dt>Copyright (C) 2008, Damyan Ivanov &lt;dmn@debian.org&gt;</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
