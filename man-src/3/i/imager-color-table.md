---
title: "Imager::Color::Table(3)"
name: "imager-color-table"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-color-table/"
description: "Imager::Color::Table – built-in Imager color table"
---

<p>Imager::Color::Table – built-in Imager color table</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Color::Table;
  my @rgb = Imager::Color::Table-&gt;get($name)
    or die "Color $name not found";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a base color table for use in resolving color names.</p>
<p>The table contains the standard X11 &quot;rgb.txt&quot; colors.</p>
<p>This table is not included as part of Imager::Color itself since it's moderately large.</p>
<p>There is only one method:</p>
<dl> 
<dt>get</dt> 
<dd> <pre>  my @rgb = Imager::Color::Table-&gt;get('red')
    or die &quot;No red found&quot;;
    </pre> <p>Retrieves a color from Imager::Color::Tables built-in color table.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p>
