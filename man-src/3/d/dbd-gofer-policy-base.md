---
title: "DBD::Gofer::Policy::Base(3)"
name: "dbd-gofer-policy-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-gofer-policy-base/"
description: "DBD::Gofer::Policy::Base – Base class for DBD::Gofer policies"
---

<p>DBD::Gofer::Policy::Base – Base class for DBD::Gofer policies</p> <h2>SYNOPSIS</h2>
<pre><code>  $dbh = DBI-&gt;connect("dbi:Gofer:transport=...;policy=...", ...)</code></pre><h2>DESCRIPTION</h2>
<p>DBD::Gofer can be configured via a 'policy' mechanism that allows you to fine-tune the number of round-trips to the Gofer server. The policies are grouped into classes (which may be subclassed) and referenced by the name of the class.</p>
<p>The DBD::Gofer::Policy::Base class is the base class for all the policy classes and describes all the individual policy items.</p>
<p>The Base policy is not used directly. You should use a policy class derived from it.</p> <h2>POLICY CLASSES</h2>
<p>Three policy classes are supplied with DBD::Gofer:</p>
<p>DBD::Gofer::Policy::pedantic is most 'transparent' but slowest because it makes more round-trips to the Gofer server.</p>
<p>DBD::Gofer::Policy::classic is a reasonable compromise - it's the default policy.</p>
<p>DBD::Gofer::Policy::rush is fastest, but may require code changes in your applications.</p>
<p>Generally the default &quot;classic&quot; policy is fine. When first testing an existing application with Gofer it is a good idea to start with the &quot;pedantic&quot; policy first and then switch to &quot;classic&quot; or a custom policy, for final testing.</p> <h2>POLICY ITEMS</h2>
<p>These are temporary docs: See the source code for list of policies and their defaults.</p>
<p>In a future version the policies and their defaults will be defined in the pod and parsed out at load-time.</p>
<p>See the source code to this module for more details.</p> <h2>POLICY CUSTOMIZATION</h2>
<p>XXX This area of DBD::Gofer is subject to change.</p>
<p>There are three ways to customize policies:</p>
<p>Policy classes are designed to influence the overall behaviour of DBD::Gofer with existing, unaltered programs, so they work in a reasonably optimal way without requiring code changes. You can implement new policy classes as subclasses of existing policies.</p>
<p>In many cases individual policy items can be overridden on a case-by-case basis within your application code. You do this by passing a corresponding &quot;&lt;go_&lt;policy_name&quot;&gt;&gt; attribute into DBI methods by your application code. This lets you fine-tune the behaviour for special cases.</p>
<p>The policy items are implemented as methods. In many cases the methods are passed parameters relating to the DBD::Gofer code being executed. This means the policy can implement dynamic behaviour that varies depending on the particular circumstances, such as the particular statement being executed.</p> <h2>AUTHOR</h2>
<p>Tim Bunce, &lt;http://www.tim.bunce.name&gt;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Tim Bunce, Ireland. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
