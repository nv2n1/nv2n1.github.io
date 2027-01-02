---
title: "Git::Raw::Config(3)"
name: "git-raw-config"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-config/"
description: "Git::Raw::Config – Git config class"
---

<p>Git::Raw::Config – Git config class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>DESCRIPTION</h2>
<p>A Git::Raw::Config represents a Git configuration file.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>new( )</h3>
<p>Create a new config object.</p> <h3>default( )</h3>
<p>Retrieve the global, XDG and system configuration and open them into a single prioritized config object that can be used when accessing default config data outside a repository.</p> <h3>add_file( $path, $level )</h3>
<p>Add $path to the config object with priority level $level.</p> <h3>bool( $name [, $value ] )</h3>
<p>Retrieve the value of the $name configuration field of type boolean. If $value is passed, the value of the configration will be updated and returned. If $name configuration is not found, &quot;undef&quot; is returned.</p> <h3>int( $name [, $value ] )</h3>
<p>Retrieve the value of the $name configuration field of type integer. If $value is passed, the value of the configration will be updated and returned. If $name configuration is not found, &quot;undef&quot; is returned.</p> <h3>str( $name [, $value ] )</h3>
<p>Retrieve the value of the $name configuration field of type string. If $value is passed, the value of the configration will be updated and returned. If $name configuration is not found, &quot;undef&quot; is returned.</p> <h3>str_add( $name [, $value ] )</h3>
<p>Adds the value of the $name configuration field of type string. If $value is passed, the value of the configration will be updated and returned. If $name configuration is not found, &quot;undef&quot; is returned.</p> <h3>foreach( $callback )</h3>
<p>Run $callback for every config entry. The callback receives the name of the config entry, its value and its priority level. A non-zero return value stops the loop.</p> <h3>delete( $name )</h3>
<p>Delete the variable $name from the config object.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
