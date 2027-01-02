---
title: "Text::RecordParser::Tab(3)"
name: "text-recordparser-tab"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-recordparser-tab/"
description: "Text::RecordParser::Tab – read tab-delimited files"
---

<p>Text::RecordParser::Tab – read tab-delimited files</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::RecordParser::Tab;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a shortcut for getting a tab-delimited parser.</p> <h3>new</h3>
<p>Call &quot;new&quot; as normal but without worrying about &quot;field_separator&quot; or &quot;fs.&quot;</p>
<p>Because this:</p>

<pre>  my $p = Text::RecordParser::Tab-&gt;new($file);
</pre>
<p>Is easier to type than this</p>

<pre>  my $p = Text::RecordParser-&gt;new( 
      filename        =&gt; $file,
      field_separator =&gt; &quot;\t&quot;,
  );
</pre> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2006-10 Ken Youens-Clark. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
