---
title: "WWW::Noss::GroupConfig(3)"
name: "www-noss-groupconfig"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-groupconfig/"
description: "WWW::Noss::GroupConfig – Class for storing feed group configurations"
---

<p>WWW::Noss::GroupConfig – Class for storing feed group configurations</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::GroupConfig;
  my $group = WWW::Noss::GroupConfig-&gt;new(
      name  =&gt; 'name',
      feeds =&gt; [ 'feed1', 'feed2' ],
  );
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::GroupConfig</b> is a module that provides a class for storing feed group configurations. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<p>Not all methods are documented here, as this class is derived from the WWW::Noss::BaseConfig module. Consult its documentation for additional methods.</p>
<dl> 
<dt>$group = WWW::Noss::GroupConfig-&gt;new(%param)</dt> 
<dd>Returns a blessed <b>WWW::Noss::GroupConfig</b> object based on the parameters provided in the %param hash. <p>The following are valid fields for the %param hash. The only required field is &quot;name&quot;.</p> </dd>
</dl> <dl> 
<dt>name</dt> 
<dd>Name of the feed group. Can only contain alphanumeric and underscore characters.</dd> 
<dt>feeds</dt> 
<dd>Array ref of feed names that the group contains.</dd>
</dl> <p>The following fields from the WWW::Noss::BaseConfig module are also available:</p>
<dl> 
<dt>limit</dt> 
 
<dt>respect_skip</dt> 
 
<dt>include_title</dt> 
 
<dt>exclude_title</dt> 
 
<dt>include_content</dt> 
 
<dt>exclude_content</dt> 
 
<dt>include_tags</dt> 
 
<dt>exclude_tags</dt> 
 
<dt>autoread</dt> 
 
<dt>default_update</dt> 
 
<dt>hidden</dt> 

</dl> 
<dl> 
<dt>$name = $group-&gt;<b>name()</b></dt> 
 
<dt>$group-&gt;set-name($name)</dt> 
<dd>Getter/setter for the group's name attribute.</dd> 
<dt>$feeds = $group-&gt;<b>feeds()</b></dt> 
 
<dt>$group-&gt;set_feeds($feeds)</dt> 
<dd>Getter/setter for the group's feeds attribute.</dd> 
<dt>$ok = $group-&gt;has_feed($feed)</dt> 
<dd>Returns true if $group has the feed $feed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Noss::BaseConfig, WWW::Noss::FeedConfig, noss</p>
