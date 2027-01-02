---
title: "SVN::Web::RSS(3)"
name: "svn-web-rss"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-rss/"
description: "SVN::Web::RSS – SVN::Web action to generate an RSS feed"
---

<p>SVN::Web::RSS – SVN::Web action to generate an RSS feed</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    rss:
      class: SVN::Web::RSS
      action_menu:
        show:
          - file
          - directory
        link_text: (rss)
        head_only: 1
        icon: /css/trac/feed-icon-16x16.png
      opts:
        publisher: address@domain
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Generates an RSS feed of commits to a file or path in the Subversion repository.</p> <h2>CONFIGURATION</h2>
<p>The following options may be specified in <i>config.yaml</i>.</p>
<dl> 
<dt>publisher</dt> 
<dd>The e-mail address of the feed's publisher. This is placed in to the &quot;&lt;dc:publisher&gt;&quot; element in the RSS output. <p>There is no default. If not specified then no &quot;&lt;dc:publisher&gt;&quot; element is included.</p> </dd>
</dl>
<p><b>Note:</b> RSS dates have a specific format. Accordingly, the &quot;timezone&quot; and &quot;timedate_format&quot; configuration options are ignored by this action.</p> <h2>OPTIONS</h2>
<p>See SVN::Web::Log.</p> <h2>TEMPLATE VARIABLES</h2>
<p>See SVN::Web::Log.</p> <h2>EXCEPTIONS</h2>
<p>See SVN::Web::Log.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>Copyright 2012 by Dean Hamstead &quot;&lt;dean@fragfest.com.au&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
