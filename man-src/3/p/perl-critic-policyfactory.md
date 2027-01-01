---
title: "Perl::Critic::PolicyFactory(3)"
name: "perl-critic-policyfactory"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policyfactory/"
description: "Perl::Critic::PolicyFactory – Instantiates Policy objects."
---

<p>Perl::Critic::PolicyFactory – Instantiates Policy objects.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class that instantiates Perl::Critic::Policy objects with the user's preferred parameters. There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( -profile =&gt; $profile, -errors =&gt; $config_errors )&quot;</dt> 
<dd>Returns a reference to a new Perl::Critic::PolicyFactory object. <p><b>-profile</b> is a reference to a Perl::Critic::UserProfile object. This argument is required.</p> <p><b>-errors</b> is a reference to an instance of Perl::Critic::ConfigErrors. This argument is optional. If specified, than any problems found will be added to the object.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;create_policy( -name =&gt; $policy_name, -params =&gt; \%param_hash )&quot;</dt> 
<dd>Creates one Policy object. If the object cannot be instantiated, it will throw a fatal exception. Otherwise, it returns a reference to the new Policy object. <p><b>-name</b> is the name of a Perl::Critic::Policy subclass module. The 'Perl::Critic::Policy' portion of the name can be omitted for brevity. This argument is required.</p> <p><b>-params</b> is an optional reference to hash of parameters that will be passed into the constructor of the Policy. If &quot;-params&quot; is not defined, we will use the appropriate Policy parameters from the Perl::Critic::UserProfile.</p> <p>Note that the Policy will not have had &quot;initialize_if_enabled&quot; in Perl::Critic::Policy invoked on it, so it may not yet be usable.</p> </dd> 
<dt> create_all_policies() </dt> 
<dd>Constructs and returns one instance of each Perl::Critic::Policy subclass that is installed on the local system. Each Policy will be created with the appropriate parameters from the user's configuration profile. <p>Note that the Policies will not have had &quot;initialize_if_enabled&quot; in Perl::Critic::Policy invoked on them, so they may not yet be usable.</p> </dd>
</dl> <h2>SUBROUTINES</h2>
<p>Perl::Critic::PolicyFactory has a few static subroutines that are used internally, but may be useful to you in some way.</p>
<dl> 
<dt>site_policy_names()</dt> 
<dd>Returns a list of all the Policy modules that are currently installed in the Perl::Critic:Policy namespace. These will include modules that are distributed with Perl::Critic plus any third-party modules that have been installed.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
