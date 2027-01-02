---
title: "WWW::Noss::BaseConfig(3)"
name: "www-noss-baseconfig"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-baseconfig/"
description: "WWW::Noss::BaseConfig – Base class for feed configuration classes"
---

<p>WWW::Noss::BaseConfig – Base class for feed configuration classes</p> <h2>USAGE</h2>
<pre>  use parent 'WWW::Noss::BaseConfig';
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::BaseConfig</b> is a class that implements the base functionality for the WWW::Noss::FeedConfig and WWW::Noss::GroupConfig modules. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<dl> 
<dt>$conf = WWW::Noss::BaseConfig-&gt;new(%param)</dt> 
<dd>Default constructor for <b>WWW::Noss::BaseConfig</b>. Parameters are supplied via the %param hash. <p>The following are valid fields for %param:</p> </dd>
</dl> <dl> 
<dt>limit</dt> 
<dd>Post limit. Should be an integar that is greater than 0, or &quot;undef&quot; for no limit.</dd> 
<dt>respect_skip</dt> 
<dd>Boolean determining whether the <b>skipHours</b> and <b>skipDays</b> fields in RSS feeds should be respected.</dd> 
<dt>include_title</dt> 
<dd>Array ref of regexes that post titles must match in order to not be filtered out.</dd> 
<dt>exclude_title</dt> 
<dd>Array ref of regexes that post titles must NOT match in order to not be filtered out.</dd> 
<dt>include_content</dt> 
<dd>Array ref of regexes that a post's content must match in order to not be filtered out.</dd> 
<dt>exclude_content</dt> 
<dd>Array ref of regexes that a post's content must NOT match in order to not be filtered out.</dd> 
<dt>include_tags</dt> 
<dd>Array ref of tags that a post must have in order to not be filtered out.</dd> 
<dt>exclude_tags</dt> 
<dd>Array ref of tags that a post must NOT have in order to not be filtered out.</dd> 
<dt>autoread</dt> 
<dd>Boolean determining whether new posts will automatically be marked as read or not.</dd> 
<dt>default_update</dt> 
<dd>Boolean determining whether a feed should be included in a default update or not.</dd> 
<dt>hidden</dt> 
<dd>Boolean determining whether a feed should be omitted from the &quot;list&quot; command's default listing.</dd>
</dl> 
<dl> 
<dt>$limit = $conf-&gt;<b>limit()</b></dt> 
 
<dt>$conf-&gt;set_limit($limit)</dt> 
<dd>Getter/setter for the &quot;limit&quot; attribute.</dd> 
<dt>$respect = $conf-&gt;<b>respect_skip()</b></dt> 
 
<dt>$conf-&gt;set_respect_skip($respect)</dt> 
<dd>Getter/setter for the &quot;respect_skip&quot; attribute.</dd> 
<dt>\@inc = $conf-&gt;<b>include_title()</b></dt> 
 
<dt>$conf-&gt;set_include_title(\@inc)</dt> 
 
<dt>\@exc = $conf-&gt;<b>exclude_title()</b></dt> 
 
<dt>$conf-&gt;set_exclude_title(\@exc)</dt> 
<dd>Getter/setters for the &quot;include_title&quot; and &quot;exclude_title&quot; attributes.</dd> 
<dt>\@inc = $conf-&gt;<b>include_content()</b></dt> 
 
<dt>$conf-&gt;set_include_content(\@inc)</dt> 
 
<dt>\@exc = $conf-&gt;<b>exclude_content()</b></dt> 
 
<dt>$conf-&gt;set_exclude_content(\@exc)</dt> 
<dd>Getter/setters for the &quot;include_content&quot; and &quot;exclude_content&quot; attributes.</dd> 
<dt>\@inc = $conf-&gt;<b>include_tags()</b></dt> 
 
<dt>$conf-&gt;set_include_tags(\@inc)</dt> 
 
<dt>\@exc = $conf-&gt;<b>exclude_tags()</b></dt> 
 
<dt>$conf-&gt;set_exclude_tags(\@exc)</dt> 
<dd>Getter/setters for the &quot;include_tags&quot; and &quot;exclude_tags&quot; attributes.</dd> 
<dt>$autoread = $conf-&gt;<b>autoread()</b></dt> 
 
<dt>$conf-&gt;set_autoread($autoread)</dt> 
<dd>Getter/setter for the &quot;autoread&quot; attribute.</dd> 
<dt>$default = $conf-&gt;<b>default_update()</b></dt> 
 
<dt>$conf-&gt;set_default_update($default)</dt> 
<dd>Getter/setter for the &quot;default_update&quot; attribute.</dd> 
<dt>$hidden = $conf-&gt;<b>hidden()</b></dt> 
 
<dt>$conf-&gt;set_hidden($hidden)</dt> 
<dd>Getter/setter for the &quot;hidden&quot; attribute.</dd> 
<dt>$ok = $conf-&gt;title_ok($title)</dt> 
 
<dt>$ok = $conf-&gt;content_ok($content)</dt> 
 
<dt>$ok = $conf-&gt;tags_ok(\@tags)</dt> 
<dd>Methods returning a boolean of whether the given title/content/tags are acceptable according to their respective include and exclude attributes.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Noss::FeedConfig, WWW::Noss::GroupConfig, noss</p>
