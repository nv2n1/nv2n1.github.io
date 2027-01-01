---
title: "Perl::Critic::Policy::Modules::RequireBarewordIncludes(3)"
name: "perl-critic-policy-modules-requirebarewordincludes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-modules-requirebarewordincludes/"
description: "Perl::Critic::Policy::Modules::RequireBarewordIncludes – Write \"require Module\" instead of \"require 'Module.pm'\"."
---

<p>Perl::Critic::Policy::Modules::RequireBarewordIncludes – Write &quot;require Module&quot; instead of &quot;require 'Module.pm'&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>When including another module (or library) via the &quot;require&quot; or &quot;use&quot; statements, it is best to identify the module (or library) using a bareword rather than an explicit path. This is because paths are usually not portable from one machine to another. Also, Perl automatically assumes that the filename ends in '.pm' when the library is expressed as a bareword. So as a side-effect, this Policy encourages people to write '*.pm' modules instead of the old-school '*.pl' libraries.</p>

<pre>    use 'My/Perl/Module.pm';  #not ok
    use My::Perl::Module;     #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>NOTES</h2>
<p>This Policy is a replacement for &quot;ProhibitRequireStatements&quot;, which completely banned the use of &quot;require&quot; for the sake of eliminating the old '*.pl' libraries from Perl4. Upon further consideration, I realized that &quot;require&quot; is quite useful and necessary to enable run-time loading. Thus, &quot;RequireBarewordIncludes&quot; does allow you to use &quot;require&quot;, but still encourages you to write '*.pm' modules.</p>
<p>Sometimes, you may want to load modules at run-time, but you don't know at design-time exactly which module you will need to load (Perl::Critic is an example of this). In that case, just attach the '## no critic' annotation like so:</p>

<pre>    require $module_name;  ## no critic
</pre> <h2>CREDITS</h2>
<p>Chris Dolan &lt;cdolan@cpan.org&gt; was instrumental in identifying the correct motivation for and behavior of this Policy. Thanks Chris.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
