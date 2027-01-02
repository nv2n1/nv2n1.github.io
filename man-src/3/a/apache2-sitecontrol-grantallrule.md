---
title: "Apache2::SiteControl::GrantAllRule(3)"
name: "apache2-sitecontrol-grantallrule"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-grantallrule/"
description: "Apache2::SiteControl::GrantAllRule – A rule that grants permission to do everything."
---

<p>Apache2::SiteControl::GrantAllRule – A rule that grants permission to do everything.</p> <h2>SYNOPSIS</h2>
<p>In your instance of a ManagerFactory:</p><pre><code>   use Apache2::SiteControl::GrantAllRule;
   ...
   sub getPermissionManager
   {
      ...
      $manager-&gt;addRule(new Apache2::SiteControl::GrantAllRule);
      ...
      return $manager;
   }</code></pre><h2>DESCRIPTION</h2>
<p>Apache2::SiteControl::GrantAllRule is a pre-built rule that grants access for all permission requests. This rule can be used to help implement a system that has a default policy of allowing access, and to which you add rules that deny access for specific cases.</p>
<p>Note that the loose type checking of Perl makes this inherently dangerous, since a typo is likely to fail to deny access. It is recommended that you take the opposite approach with your rules, since a typo will err on the side of denying access. The former is a security hole, the latter is a bug that people will complain about (so you can fix it).</p> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::ManagerFactory, Apache::SiteControl::PermissionManager, Apache2::SiteControl::Rule</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p>
