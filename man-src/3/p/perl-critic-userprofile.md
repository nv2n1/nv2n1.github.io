---
title: "Perl::Critic::UserProfile(3)"
name: "perl-critic-userprofile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-userprofile/"
description: "Perl::Critic::UserProfile – The contents of the user's profile, often .perlcriticrc."
---

<p>Perl::Critic::UserProfile – The contents of the user's profile, often .perlcriticrc.</p> <h2>DESCRIPTION</h2>
<p>This is a helper class that encapsulates the contents of the user's profile, which is usually stored in a <i>.perlcriticrc</i> file. There are no user-serviceable parts here.</p> <h2>INTERFACE SUPPORT</h2>
<p>This is considered to be a non-public class. Its interface is subject to change without notice.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new( -profile =&gt; $p )&quot;</dt> 
<dd><b>-profile</b> is the path to the user's profile. If -profile is not defined, then it looks for the profile at <i>./.perlcriticrc</i> and then <i>$HOME</i><i>/.perlcriticrc</i>. If neither of those files exists, then the UserProfile is created with default values. <p>This object does not take into account any command-line overrides; Perl::Critic::Config does that.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt> options_processor() </dt> 
<dd>Returns the Perl::Critic::OptionsProcessor object for this UserProfile.</dd> 
<dt> policy_is_disabled( $policy ) </dt> 
<dd>Given a reference to a Perl::Critic::Policy object or the name of one, returns true if the user has disabled that policy in their profile.</dd> 
<dt> policy_is_enabled( $policy ) </dt> 
<dd>Given a reference to a Perl::Critic::Policy object or the name of one, returns true if the user has explicitly enabled that policy in their user profile.</dd> 
<dt> policy_params( $policy ) </dt> 
<dd>Given a reference to a Perl::Critic::Policy object or the name of one, returns a Perl::Critic::PolicyConfig for the user's configuration parameters for that policy.</dd> 
<dt> raw_policy_params( $policy ) </dt> 
<dd>Given a reference to a Perl::Critic::Policy object or the name of one, returns a reference to a hash of the user's configuration parameters for that policy.</dd> 
<dt> listed_policies() </dt> 
<dd>Returns a list of the names of all the Policies that are mentioned in the profile. The Policy names will be fully qualified (e.g. Perl::Critic::Foo).</dd> 
<dt> source() </dt> 
<dd>The place where the profile information came from, if available. Usually the path to a <i>.perlcriticrc</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Perl::Critic::Config, Perl::Critic::OptionsProcessor</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2023 Imaginative Software Systems.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
