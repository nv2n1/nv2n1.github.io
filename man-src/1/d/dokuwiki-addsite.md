---
title: "dokuwiki-addsite(1)"
name: "dokuwiki-addsite"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dokuwiki-addsite/"
description: "dokuwiki-addsite – Create a new site driven by DokuWiki"
---

<p>dokuwiki-addsite - Create a new site driven by DokuWiki</p> <h2>Synopsis</h2>
<pre><code>dokuwiki-addsite ['OPTIONS'] {'SITE_NAME'}</code></pre><h2>Description</h2>
<p>DokuWiki is a standards compliant, simple to use wiki mainly aimed at creating documentation of any kind.</p>
<p><b>dokuwiki-addsite</b> creates the file hierarchy and configuration required to define a new site driven by the installed DokuWiki engine.</p> <h2>Options</h2> <dl> 
<dt><b>--no-admin:</b></dt> 
<dd>Do create any administrator user and do not ask for a password.</dd> 
<dt><b>-h, --help:</b></dt> 
<dd>Show a help message and exit.</dd> 
<dt><b>SITE_NAME:</b></dt> 
<dd>Name of the site to create. For a virtual host-based setup, it reflects the corresponding hostname. For instance, for a site accessible at an address such as &lt;http://wiki.project.example.com:8080/foo/bar/&gt;, it can be either project.example.com, wiki.project.example.com, wiki.project.example.com.foo.bar or even 8080.wiki.project.example.com.foo.bar. For a directory or htaccess-based setup, this is the corresponding site identifier. For instance, for a site accessible at an address such as &lt;http://wiki.example.com/project/&gt;, rewritten by the web server as doku.php?animal=project, it is simply project.</dd>
</dl><h2>Notes</h2>
<p>The site configuration is stored in /etc/dokuwiki/farm/SITE_NAME/, and the data is stored in /var/lib/dokuwiki/farm/SITE_NAME/, as indicated in the site configuration.</p>
<p>In a virtual host-based setup, if you need to make a given site accessible at several URLs, you can symlink its configuration directory to another name (it is not necessary to symlink the data directory).</p>
<p>If you need to rename a site, you can rename the configuration and data directories, and edit the configuration to point to the new data directory.</p> <h2>Bugs</h2>
<p>No check is done against the SITE_NAME, just avoid names like ../../../etc. Please report any bug to the Debian BTS.</p> <h2>See also</h2>
<pre>dokuwiki-delsite(1),
&lt;http://www.dokuwiki.org/tips:farm&gt;</pre>
 <h2>Authors</h2>
<p>Tanguy Ortolo &lt;&lt;tanguy+debian@ortolo.eu&gt;&gt;</p>
