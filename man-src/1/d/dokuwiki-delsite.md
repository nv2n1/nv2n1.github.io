---
title: "dokuwiki-delsite(1)"
name: "dokuwiki-delsite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dokuwiki-delsite/"
description: "dokuwiki-delsite – Remove and existing site driven by DokuWiki"
---

<p>dokuwiki-delsite - Remove and existing site driven by DokuWiki</p> <h2>Synopsis</h2>
<pre><code>dokuwiki-delsite {'SITE_NAME'}</code></pre><h2>Description</h2>
<p>DokuWiki is a standards compliant, simple to use wiki mainly aimed at creating documentation of any kind.</p>
<p><b>dokuwiki-delsite</b> creates the file hierarchy and configuration required to define a new site driven by the installed DokuWiki engine.</p> <h2>Options</h2> <dl> 
<dt><b>SITE_NAME:</b></dt> 
<dd>Name of the site to remove. For a virtual host-based setup, it reflects the corresponding hostname. For a directory or htaccess-based setup, this is the corresponding site identifier.</dd>
</dl><h2>Bugs</h2>
<p>No check is done against the SITE_NAME, just avoid names like ../../../etc. Please report any bug to the Debian BTS.</p> <h2>See also</h2>
<pre>dokuwiki-addsite(1),
&lt;http://www.dokuwiki.org/tips:farm&gt;</pre>
 <h2>Authors</h2>
<p>Tanguy Ortolo &lt;&lt;tanguy+debian@ortolo.eu&gt;&gt;</p>
