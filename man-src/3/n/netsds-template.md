---
title: "NetSDS::Template(3)"
name: "netsds-template"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-template/"
description: "NetSDS::Template – NetSDS template engine"
---

<p>NetSDS::Template – NetSDS template engine</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Template;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::Template&quot; class provides developers with ability to create template based web applications.</p> <h2>CLASS API</h2>
<dl> 
<dt><b>new([%params])</b> - class constructor</dt> 
<dd>This concstructor loads template files and parse them.  <pre>    my $tpl = NetSDS::Template-&gt;new(
                dir =&gt; '/etc/NetSDS/templates',
                esc =&gt; 'URL', 
                include_path =&gt; '/mnt/floppy/templates',
        );
    </pre> </dd> 
<dt><b>render($tmpl_name, </b><b>%params</b><b>)</b> - render document by template and paramters</dt> 
<dd>This method prepares set of parameters and applies them to given template. Return is a ready for output document after processing. <p>Example:</p>  <pre>        # Simple template rendering with scalar parameters
        my $str = $tmp-&gt;render('main', title =&gt; 'Main Page');
        # Rendering template with array parameters
        my $str2 = $tmp-&gt;render('list', title =&gt; 'Statistics', users =&gt; \@users_list);
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>None</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>SEE ALSO</h2>
<p>HTML::Template::Pro, HTML::Template</p> <h2>TODO</h2>
<p>1. Add i18n support to process multilingual templates.</p> <h2>AUTHOR</h2>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>THANKS</h2>
<p>Igor Vlasenko (http://search.cpan.org/~viy/) for HTML::Template::Pro</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
