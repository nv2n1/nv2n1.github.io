---
title: "App::Cme::Command::search(3)"
name: "app-cme-command-search"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cme-command-search/"
description: "App::Cme::Command::search – Search the configuration of an application"
---

<p>App::Cme::Command::search – Search the configuration of an application</p> <h2>VERSION</h2>
<p>version 1.049</p>  <h2>DESCRIPTION</h2>
<p>Search configuration data with the following options:</p>
<dl> 
<dt>-search</dt> 
<dd>Specifies a string or pattern to search. &quot;cme&quot; will a list of path pointing to the matching tree element and their value. See &quot;grab(...)&quot; in Config::Model::AnyThing for details on the path syntax.</dd> 
<dt>-narrow-search</dt> 
<dd>Narrows down the search to:</dd>
</dl> <dl> 
<dt>element</dt> 
<dd>The element name (e.g. &quot;Host&quot; for ssh model)</dd> 
<dt>value</dt> 
<dd>The element value</dd> 
<dt>key</dt> 
<dd>A hash key (e.g. key of &quot;Match&quot; element for ssh model)</dd> 
<dt>summary</dt> 
<dd>Summary text</dd> 
<dt>description</dt> 
<dd>description text</dd> 
<dt>help</dt> 
<dd>value help text</dd>
</dl> 
<p>Example:</p>

<pre> $ cme search ssh --search dod -narrow value
 Host:&quot;*.debian.org&quot; User -&gt; 'dod'
</pre> <h2>Common options</h2>
<p>See &quot;Global Options&quot; in cme.</p> <h2>SEE ALSO</h2>
<p>cme</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
