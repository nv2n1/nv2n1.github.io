---
title: "SVN::Web::Checkout(3)"
name: "svn-web-checkout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-web-checkout/"
description: "SVN::Web::Checkout – SVN::Web action to checkout a given file"
---

<p>SVN::Web::Checkout – SVN::Web action to checkout a given file</p> <h2>SYNOPSIS</h2>
<p>In config.yaml</p><pre><code>  actions:
    ...
    checkout:
      class: SVN::Web::Checkout
      action_menu:
        show:
          - file
        link_text: (checkout)
    ...</code></pre><h2>DESCRIPTION</h2>
<p>Returns the contents of the given filename. Uses the &quot;svn:mime-type&quot; property.</p> <h2>OPTIONS</h2>
<dl> 
<dt>rev</dt> 
<dd>The repository revision to checkout. Defaults to the repository's youngest revision.</dd>
</dl> <h2>TEMPLATE VARIABLES</h2>
<p>N/A</p> <h2>EXCEPTIONS</h2>
<dl> 
<dt>(path %1 is not a file in revision %2)</dt> 
<dd>The given path is not a file in the given revision.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2004 by Chia-liang Kao &quot;&lt;clkao@clkao.org&gt;&quot;.</p>
<p>Copyright 2005-2007 by Nik Clayton &quot;&lt;nik@FreeBSD.org&gt;&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
