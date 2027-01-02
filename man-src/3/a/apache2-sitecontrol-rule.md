---
title: "Apache2::SiteControl::Rule(3)"
name: "apache2-sitecontrol-rule"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-rule/"
description: "Apache2::SiteControl::Rule – Permission manager access rule."
---

<p>Apache2::SiteControl::Rule – Permission manager access rule.</p> <h3>DESCRIPTION</h3>
<p>Each rule is a custom-written class that implements some aspect of your site's access logic. Rules can choose to grant or deny a request.</p>

<pre>   package sample::Test;
   use strict;
   use warnings;
   use Carp;
   use Apache2::SiteControl::Rule;
   use base qw(Apache2::SiteControl::Rule);
   sub grants($$$$)
   {
      my $this = shift;
      my $user = shift;
      my $action = shift;
      my $resource = shift;
      if($action eq &quot;edit&quot; &amp;&amp; $resource-&gt;isa(&quot;sample::Record&quot;)) {
         return 1 if($user{name} eq &quot;root&quot;);
      }
      return 0;
   }
   sub denies($$$$)
   {
      return 0;
   }
   1;
</pre>
<p>The PermissionManager will only give permission if <i>at least</i> one rule grants permission, <i>and no</i> rule denies it.</p>
<p>It is important that your rules never grant or deny a request they do not understand, so it is a good idea to use type checking to prevent strangeness. <b>Assertions should not be used</b> if you expect different rules to accept different resource types or user types, since each rule is used on every access request.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::UserFactory, Apache::SiteControl::ManagerFactory, Apache2::SiteControl::PermissionManager, Apache::SiteControl</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p>
