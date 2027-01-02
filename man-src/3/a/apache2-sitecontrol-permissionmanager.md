---
title: "Apache2::SiteControl::PermissionManager(3)"
name: "apache2-sitecontrol-permissionmanager"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-sitecontrol-permissionmanager/"
description: "Apache2::SiteControl::PermissionManager – Rule-based permission management"
---

<p>Apache2::SiteControl::PermissionManager – Rule-based permission management</p> <h2>SYNOPSIS</h2>
<pre><code>  use Apache2::SiteControl::PermissionManager;
  $manager = new Apache2::SiteControl::PermissionManager();
  $rule1 = new SomeSubclassOfSiteControl();
  $manager-&gt;addRule($rule1);
  ...
  $user = new SomeUserTypeYouDefineThatMakesSenseToRules;
  if($manager-&gt;can($user, $action, $resource)) {
     # OK to do action
  }
  # For example
  if($manager-&gt;can($user, "read", "/etc/shadow")) {
     open DATA, "&lt;/etc/shadow";
     ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a user capabilities API. The basic idea is that you have a set of users and a set of things that can be done in a system. In the code of the system itself, you want to surround sensitive operations with code that determines if the current user is allowed to do that operation.</p>
<p>This module attempts to make such a system possible, and easily extensible. The module requires that you write implementations of rules for you system that are subclasses of Apache2::SiteControl::Rule. The rules can be written to use any data types, which are abstractly known as &quot;users&quot;, &quot;actions&quot;, and &quot;resources.&quot;</p>
<p>A user is some object that your applications uses to identify the person operating the program. The expectation is that at some point the application authenticated the user and obtained their identity, and the rest of the application is merely applying a ruleset to determine what that user is allowed to do. In the context of the SiteControl system, this user is a Apache2::SiteControl::User or subclass thereof.</p>
<p>An action can be any data type (i.e. simply a string). Again, it is really up to the code of the rules (which are primarily written by you) to determine what is valid.</p>
<p>The overall usage of this package is as follows:</p>
<dl> 
<dt><b>1.</b> Decide how you want to represent a user. (i.e. Apache2::SiteControl::User)</dt> 
 
<dt><b>2.</b> Decide the critical sections of your code that need to be protected, and decide what to do if the user doesn't pass muster. For example if a screen should just hide fields, then the application code needs to reflect that.</dt> 
 
<dt><b>3.</b> Create a permission manager instance for your application. Typically use a singleton pattern (there need be only one manager). In the SiteControl system, this is done by a ManagerFactory that you write.</dt> 
 
<dt><b>4.</b> Surround sensitive sections of code with something like:</dt> 
<dd> <pre>   if($manager-&gt;can($user, &quot;view salary&quot;, $payrollRecord))
   {
      # show salary fields
   } else
      # hide salary fields
   }
    </pre> </dd> 
<dt><b>5.</b> Create rules that spell out the behavior you want and add them to your application's permission manager. The basic idea is that a rule can grant permission, or deny it. If it neither grants or denies, then the manager will take the safe route and say that the action cannot be taken. Part of the code for the rule for protecting salaries might look like:</dt> 
<dd> <pre>   package SalaryViewRule;
   use Apache2::SiteControl::Rule;
   use Apache2::SiteControl::User;
   use base qw(Apache2::SiteControl::Rule);
   sub grants
   {
      $this = shift;
      $user = shift;
      $action = shift;
      $resource = shift;
      # Do not grant on requests we don't understand.
      return 0 if(!$user-&gt;isa(&quot;Apache2::SiteControl::User&quot;) ||
                  !$this-&gt;isa(&quot;Apache2::SiteControl::Rule&quot;));
      if($action eq &quot;view salary&quot; &amp;&amp; $resource-&gt;isa(&quot;Payroll::Record&quot;)) {
         if($user-&gt;getUsername() eq $resource-&gt;getEmployeeName()) {
            return &quot;user can view their own salary&quot;;
         }
      }
      return 0;
   }
    </pre> <p>Then in your subclass of ManagerFactory:</p>  <pre>   use SalaryViewRule;
   ...
   $viewRule = new SalaryViewRule;
   $manager-&gt;addRule($viewRule);
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>can</b>(<i>user</i>, <i>action verb</i>, <i>resource</i>)</dt> 
<dd>This is the primary method of the PermissionManager. It asks if the specified user can do the specified action on the specified resource. For example,  <pre>   $manager-&gt;can($user, &quot;eat&quot;, &quot;cake&quot;);
    </pre> <p>would return true if the user is allowed to eat cake. Note that this gives you quite a bit of flexibility, but at the expense of strong type safety. It is suggested that all of your rules do type checking to insure that a rule is properly applied.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Apache2::SiteControl::Rule, Apache::SiteControl::ManagerFactory, Apache2::SiteControl::UserFactory, Apache::SiteControl</p> <h2>AUTHOR</h2>
<p>This module was written by Tony Kay, &lt;tkay@uoregon.edu&gt;.</p>
