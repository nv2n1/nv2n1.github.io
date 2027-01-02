---
title: "WWW::Noss(3)"
name: "www-noss"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss/"
description: "WWW::Noss – RSS/Atom feed reader and aggregator"
---

<p>WWW::Noss – RSS/Atom feed reader and aggregator</p> <h2>USAGE</h2>
<pre>  use WWW::Noss;
  my $noss = WWW::Noss-&gt;init(@ARGV);
  $noss-&gt;run;
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss</b> is the backend module providing noss's functionality. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<dl> 
<dt>$noss = WWW::Noss-&gt;init(@argv)</dt> 
<dd>Reads command-line arguments from @argv and returns a blessed <b>WWW::Noss</b> object. You would usually pass @ARGV to it. <p>Consult the noss manual for documentation on what options/arguments are available.</p> </dd> 
<dt>$noss-&gt;<b>run()</b></dt> 
<dd>Runs noss based on the parameters processed during init().</dd> 
<dt>$noss-&gt;<b>update()</b></dt> 
<dd>Method implementing the &quot;update&quot; command.</dd> 
<dt>$noss-&gt;<b>reload()</b></dt> 
<dd>Method implementing the &quot;reload&quot; command.</dd> 
<dt>$noss-&gt;<b>read_post()</b></dt> 
<dd>Method implementing the &quot;read&quot; command.</dd> 
<dt>$noss-&gt;<b>open_post()</b></dt> 
<dd>Method implementing the &quot;open&quot; command.</dd> 
<dt>$noss-&gt;<b>cat()</b></dt> 
<dd>Method implementing the &quot;cat&quot; command.</dd> 
<dt>$noss-&gt;<b>look()</b></dt> 
<dd>Method implementing the &quot;list&quot; command.</dd> 
<dt>$noss-&gt;<b>unread()</b></dt> 
<dd>Method implementing the &quot;unread&quot; command.</dd> 
<dt>$noss-&gt;<b>mark()</b></dt> 
<dd>Method implementing the &quot;mark&quot; command.</dd> 
<dt>$noss-&gt;<b>post()</b></dt> 
<dd>Method implementing the &quot;post&quot; command.</dd> 
<dt>$noss-&gt;<b>feeds()</b></dt> 
<dd>Method implementing the &quot;feeds&quot; command.</dd> 
<dt>$noss-&gt;<b>groups()</b></dt> 
<dd>Method implementing the &quot;groups&quot; command.</dd> 
<dt>$noss-&gt;<b>clean()</b></dt> 
<dd>Method implementing the &quot;clean&quot; command.</dd> 
<dt>$noss-&gt;<b>export_opml()</b></dt> 
<dd>Method implementing the &quot;export&quot; command.</dd> 
<dt>$noss-&gt;<b>import_opml()</b></dt> 
<dd>Method implementing the &quot;import&quot; command.</dd> 
<dt>$noss-&gt;<b>help()</b></dt> 
<dd>Method implementing the &quot;help&quot; command.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>noss</p>
