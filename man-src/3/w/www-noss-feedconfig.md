---
title: "WWW::Noss::FeedConfig(3)"
name: "www-noss-feedconfig"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-feedconfig/"
description: "WWW::Noss::FeedConfig – Class for storing feed configurations"
---

<p>WWW::Noss::FeedConfig – Class for storing feed configurations</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::FeedConfig;
  my $feed = WWW::Noss::FeedConfig-&gt;new(
      name =&gt; 'feed',
      feed =&gt; 'https://feed.xml',
      path =&gt; 'feed.xml',
  );
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::FeedConfig</b> is a module that provides a class for storing noss feed configurations. This is a private module, please consult the noss manual for user documentation.</p> <h2>METHODS</h2>
<p>Not all methods are documented here, as this class is derived from the WWW::Noss::BaseConfig module. Consult its documentation for additional methods.</p>
<dl> 
<dt>$feed = WWW::Noss::FeedConfig-&gt;new(%param)</dt> 
<dd>Returns a blessed <b>WWW::Noss::FeedConfig</b> object based on the parameters provided in the %param hash. <p>The following are valid fields for the %param hash. The &quot;name&quot;, &quot;feed&quot;, and &quot;path&quot; fields are the only required fields.</p> </dd>
</dl> <dl> 
<dt>name</dt> 
<dd>The name of feed. Can only only contain alphanumeric and underscore characters.</dd> 
<dt>feed</dt> 
<dd>The feed URL.</dd> 
<dt>path</dt> 
<dd>Path to the location to store the feed.</dd> 
<dt>etag</dt> 
<dd>Path to store the feed's etag.</dd> 
<dt>groups</dt> 
<dd>Array ref of WWW::Noss::GroupConfig groups that the feed is a part of.</dd> 
<dt>default</dt> 
<dd>WWW::Noss::GroupConfig object representing the default feed group.</dd>
</dl> <p>The following fields from WWW::Noss::BaseConfig are also available:</p>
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
<dt>$name = $feed-&gt;<b>name()</b></dt> 
 
<dt>$feed-&gt;set_name($name)</dt> 
<dd>Getter/setter for the feed's name attribute.</dd> 
<dt>$url = $feed-&gt;<b>feed()</b></dt> 
 
<dt>$feed-&gt;set_feed($url)</dt> 
<dd>Getter/setter for the feed's feed attribute.</dd> 
<dt>\@groups = $feed-&gt;<b>groups()</b></dt> 
 
<dt>$feed-&gt;set_groups(\@groups)</dt> 
<dd>Getter/setter for the feed's groups attribute. Do note that modifying the groups attribute does not affect the feed's configuration like it does during initialization.</dd> 
<dt>$ok = $feed-&gt;has_group($group)</dt> 
<dd>Returns true if $feed is a part of the group $group.</dd> 
<dt>$path = $feed-&gt;<b>path()</b></dt> 
 
<dt>$feed-&gt;set_path($path)</dt> 
<dd>Getter/setter for the feed's path attribute.</dd> 
<dt>$etag = $feed-&gt;<b>etag()</b></dt> 
 
<dt>$feed-&gt;set_etag($etag)</dt> 
<dd>Getter/setter for the feed's etag attribute.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Noss::BaseConfig, WWW::Noss::GroupConfig, noss</p>
