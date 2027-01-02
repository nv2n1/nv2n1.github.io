---
title: "Apache2::SiteControl(3)"
name: "apache2-sitecontrol"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol/"
description: "Apache2::SiteControl – Perl web site authentication/authorization system"
---

<p>Apache2::SiteControl – Perl web site authentication/authorization system</p> <h2>SYNOPSIS</h2>
<p>See samples/site for complete example. Note, this module is intended for mod_perl. See Apache2::SiteControl for mod_perl2.</p><h2>DESCRIPTION</h2>
<p>Apache2::SiteControl is a set of perl object-oriented classes that implement a fine-grained security control system for a web-based application. The intent is to provide a clear, easy-to-integrate system that does not require the policies to be written into your application components. It attempts to separate the concerns of how to show and manipulate data from the concerns of who is allowed to view and manipulate data and why.</p>
<p>For example, say your web application is written in HTML::Mason. Your individual &quot;screens&quot; are composed of Mason modules, and you would like to keep those as clean as possible, but decisions have to be made about what to allow as the component is processed. SiteControl attempts to make that as easy as possible.</p> <h3>DEVELOPER'S VIEWPOINT - EXAMPLE</h3>
<p>In this document we use HTML::Mason to create examples of how to use the control mechanisms, but any mod_perl based system should be supportable.</p>
<p>A good mason component tries to do most of the perl processing in a separate block, so that simple substitutions can be made in HTML in the rest of the page. This makes it much easier for web developers and perl developers to co-exist on a project.</p>
<p>The SiteControl system tries to make it possible to continue to follow this model. You obtain a user object and permission manager from the SiteControl system. These are intended to be opaque data types to the page designer, and are defined elsewhere (see USERS). The actual web page component should carry these objects around without implementing anything in the way of policy.</p>
<p>For example, your mason component might look like this:</p>

<pre>   &lt;HTML&gt;
      &lt;HEAD&gt; ... &lt;/HEAD&gt;
   % if($manager-&gt;can($currentUser, &quot;edit&quot;, $table)) {
         &lt;FORM METHOD=POST ACTION=&quot;...&quot;&gt;
            &lt;P&gt;&lt;INPUT TYPE=TEXT NAME=&quot;x&quot; VALUE=&quot;&lt;% $table-&gt;{x} %&gt;&quot;&gt;
            ...
         &lt;/FORM&gt;
   % } else {
         &lt;P&gt;x is &lt;% $table-&gt;{x} %&gt;
   % }
   &lt;%init&gt;
   my $currentUser = Apache2::SiteControl-&gt;getCurrentUser($r);
   my $manager = Apache2::SiteControl-&gt;getPermissionManager($r);
   ... application specific stuff...
   i.e. 
   my $table = ...
   &lt;/%init&gt;
</pre>
<p>Notice that the component does not bother looking at the user object, and there is no policy code...just a request for permission:</p>

<pre>   if($manager-&gt;can($currentUser, &quot;do something to&quot;, $resource))
</pre>
<p>Of course the developer needs to know <i>something</i> about the underlying system. For example, the action string &quot;do something to&quot; is rather arbitrary. These can be anything, and must be specified as rule actions. It is recommended that you use some form of Perl constants for these instead of strings, but that is up to you.</p>
<p>The resource is intended to be less opaque. This is likely the object that the page developer wants to muck with, and so probably knows the internals of that object a bit better. This is the crossover point from what SiteControl can figure out on its own to information you have to supply.</p>
<p>The default behavior is for the manager to deny any request. In order for a request to be approved, someone has to write a rule that joins together the user, action, and resource and makes a decision about the permissibility of the action.</p>
<p>If all you want is login and user tracking (but no permission manager), then it is safe to ignore the permission manager altogether.</p> <h2>USERS</h2>
<p>Users and Rules are the central components of the SiteControl system. The user object must be Apache2::SiteControl::User (or a subclass). See Apache2::SiteControl::User for a description of what it supports (session storage, logout, etc.). The glue to SiteControl is the UserFactory, which you can define or accept the default of Apache2::SiteControl::UserFactory (recommended).</p>
<p>Whenever a login attempt succeeds, the factory returns an object that represents a valid, logged-in user. See Apache2::SiteControl::UserFactory for more information.</p> <h3>PERMISSION MANAGER</h3>
<p>Each site will have a permission manager. There is usually no need for you to subclass Apache2::SiteControl::PermissionManager, but you do need to create one and populate it with your access rules. You do this by creating a factory class, which looks something like this:</p>

<pre>   package samples::site::MyPermissionFactory;
   use Apache2::SiteControl::PermissionManager;
   use Apache2::SiteControl::GrantAllRule;
   use samples::site::EditControlRule;
   use base qw(Apache2::SiteControl::ManagerFactory);
   our $manager;
   sub getPermissionManager
   {
      return $manager if defined($manager);
      $manager = new Apache2::SiteControl::PermissionManager;
      $manager-&gt;addRule(new Apache2::SiteControl::GrantAllRule);
      $manager-&gt;addRule(new samples::site::EditControlRule);
      return $manager;
   }
   1;
</pre>
<p>The primary goal of your factory is to produce an instance of a permission manager that knows the rules for permitting access to your site. This is an easy process that involves calling the constructor (via new) and then calling addRule one or more times.</p> <h3>RULES</h3>
<p>The PermissionManager is the object that the site developers ask about what is allowed and what is not. As you saw in the previous section, you create a manager, and add some rules.</p>
<p>Each rule is a custom-written class that implements some aspect of your site's access logic. Rules can choose to grant or deny a request. The following is a pretty complex example that demonstrates the features of a rule.</p>
<p>Most rules with either specifically grant permission, or deny it. Most will not deal with both possibilities. In this example we are assuming that the user is implemented as an object that has attributes which can be retrieved with a getAttribute method (of course, you would have to have implemented that as well). The basic action that this rule handles is called &quot;beat up&quot;, so the site makes calls like:</p>

<pre>   if($referee-&gt;can($userA, &quot;beat up&quot;, $userB)) { ... }
</pre>
<p>In terms of English, we would describe the rule &quot;If A is taller than B, then we say that A can beat up B. If A is less skilled than B, then we say that A cannot beat up B&quot;. The rule looks like this:</p>

<pre>   package samples::FightRules;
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
      if($action eq &quot;beat up&quot; &amp;&amp; $resource-&gt;isa(&quot;Apache2::SiteControl::User&quot;)) {
         my ($h1, $h2);
         $h1 = $user-&gt;getAttribute(&quot;height&quot;);
         $h2 = $resource-&gt;getAttribute(&quot;height&quot;);
         return 1 if(defined($h1) &amp;&amp; defined($h2) &amp;&amp; $h1 &gt; $h2);
      }
      return 0;
   }
   sub denies($$$$)
   {
      my $this = shift;
      my $user = shift;
      my $action = shift;
      my $resource = shift;
      if($action eq &quot;beat up&quot; &amp;&amp; $resource-&gt;isa(&quot;Apache2::SiteControl::User&quot;)) {
         my ($s1, $s2);
         $s1 = $user-&gt;getAttribute(&quot;skill&quot;);
         $s2 = $resource-&gt;getAttribute(&quot;skill&quot;);
         return 1 if(defined($s1) &amp;&amp; defined($s2) &amp;&amp; $s1 &lt; $s2);
      }
      return 0;
   }
   1;
</pre>
<p>The PermissionManager will only give permission if <i>at least</i> one rule grants permission, <i>and</i> no rule denies it.</p>
<p>I think it is clearer to separate rules like the previous one into separate rule classes altogether. A HeightMakesMightRule and a DefenseSkillRule. Splitting into two rules makes things clearer, and there is no limit to the number of rules that the PermissionManager can check.</p>
<p>It is important that your rules never grant or deny a request they do not understand, so it is a good idea to use type checking to prevent strangeness. <b>Assertions should not be used</b> if you expect different rules to accept different resource types or user types, since each rule is used on every access request.</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::UserFactory, Apache::SiteControl::ManagerFactory, Apache2::SiteControl::PermissionManager, Apache::SiteControl::Rule</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This modules is covered by the GNU public license.</p>
