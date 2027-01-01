---
title: "IkiWiki::Plugin::h1title(3)"
name: "ikiwiki-plugin-h1title"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ikiwiki-plugin-h1title/"
description: "ikiwiki Plug-in: h1title"
---

<p>ikiwiki Plug-in: h1title</p> <h2>SYNOPSIS</h2>
<p>If there is a level 1 Markdown atx-style (hash mark) header on the first line, this plugin uses it to set the page title and removes it from the page body so that it won't be rendered twice. Level 1 headers in the remainder of the page will be ignored.</p><p>For example, the following page will have title "My Title" and the rendered page body will begin with the level two header "Introduction."</p><pre><code>    # My Title
    ## Introduction
    
    Introductory text with a list:
    
     * Item 1
     * Item 2
    ## Second header
    Second section</code></pre><p>This plugin can be used with page templates that use &lt;h1&gt; tags for the page title to produce a consistent header hierarchy in rendered pages while keeping the Markdown source clean and free of meta directives.</p><h2>AUTHOR</h2>
<p>Jason Blevins &lt;jrblevin@sdf.lonestar.org&gt;,</p> <h2>SEE ALSO</h2>
<p>ikiwiki Homepage: http://ikiwiki.info/</p>
<p>ikiwiki Plugin Documentation: http://ikiwiki.info/plugins/write/</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008 Jason Blevins</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p>
