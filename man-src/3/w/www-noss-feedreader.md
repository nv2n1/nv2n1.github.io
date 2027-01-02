---
title: "WWW::Noss::FeedReader(3)"
name: "www-noss-feedreader"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-feedreader/"
description: "WWW::Noss::FeedReader – RSS/Atom feed reader"
---

<p>WWW::Noss::FeedReader – RSS/Atom feed reader</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::FeedReader qw(read_feed);
  my ($channel, $entries) = read_feed($feed);
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::FeedReader</b> is a module that provides the read_feed() subroutine for reading RSS and Atom feeds. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not exported automatically.</p>
<dl> 
<dt>(\%channel, \@entries) = read_feed($feed)</dt> 
<dd>Reads the given WWW::Noss::FeedConfig object and returns the channel and entry data. Returns both as &quot;undef&quot; on failure. <p>&quot;\%channel&quot; should look something like this:</p>  <pre>  {
    nossname    =&gt; ...,
    nosslink    =&gt; ...,
    title       =&gt; ...,
    link        =&gt; ...,
    description =&gt; ...,
    updated     =&gt; ...,
    author      =&gt; ...,
    category    =&gt; [ ... ],
    generator   =&gt; ...,
    image       =&gt; ...,
    rights      =&gt; ...,
    skiphours   =&gt; [ ... ],
    skipdays    =&gt; [ ... ],
  }
    </pre> <p>&quot;\@entries&quot; will be a list of hash refs that look something like this:</p>  <pre>  {
    nossid       =&gt; ...,
    status       =&gt; ...,
    feed         =&gt; ...,
    title        =&gt; ...,
    link         =&gt; ...,
    author       =&gt; ...,
    category     =&gt; [ ... ],
    summary      =&gt; ...,
    published    =&gt; ...,
    updated      =&gt; ...,
    uid          =&gt; ...,
    displaytitle =&gt; ...,
  }
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p>WWW::Noss::FeedConfig, noss</p>
