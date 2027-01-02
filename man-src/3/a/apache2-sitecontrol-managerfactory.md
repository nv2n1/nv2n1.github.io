---
title: "Apache2::SiteControl::ManagerFactory(3)"
name: "apache2-sitecontrol-managerfactory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-managerfactory/"
description: "Apache2::SiteControl::ManagerFactory – An abstract base class to use as a pattern for custom PermissionManager production."
---

<p>Apache2::SiteControl::ManagerFactory – An abstract base class to use as a pattern for custom PermissionManager production.</p> <h2>DESCRIPTION</h2>
<p>This package is a simple abstract base class. Use it as the base for creating your instances of permission managers. For example,</p>
<p>package MyManagerFactory;</p>
<p>use strict; use Apache2::SiteControl::ManagerFactory;</p>
<p>use base qw(Apache2::SiteControl::ManagerFactory);</p>
<p>our $manager;</p>
<p>sub getPermissionManager { <br/> return $manager if(defined($manager) &amp;&amp; $manager-&gt;isa(Apache2::SiteControl::ManagerFactory));</p>

<pre>   $manager = new Apache2::SiteControl::PermissionManager;
   $manager-&gt;addRule(new XYZRule);
   $manager-&gt;addRule(new SomeOtherRule);
   return $manager;
}
</pre>
<p>1;</p> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::PermissionManager, Apache::SiteControl::Rule</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p>
