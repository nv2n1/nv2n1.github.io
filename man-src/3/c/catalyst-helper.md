---
title: "Catalyst::Helper(3)"
name: "catalyst-helper"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-helper/"
description: "Catalyst::Helper – Bootstrap a Catalyst application"
---

<p>Catalyst::Helper – Bootstrap a Catalyst application</p> <h2>SYNOPSIS</h2>
<pre><code>  catalyst.pl &lt;myappname&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by <b>catalyst.pl</b> to create a set of scripts for a new catalyst application. The scripts each contain documentation and will output help on how to use them if called incorrectly or in some cases, with no arguments.</p>
<p>It also provides some useful methods for a Helper module to call when creating a component. See &quot;METHODS&quot;.</p> <h2>SCRIPTS</h2> <h3>_create.pl</h3>
<p>Used to create new components for a catalyst application at the development stage.</p> <h3>_server.pl</h3>
<p>The catalyst test server, starts an HTTPD which outputs debugging to the terminal.</p> <h3>_test.pl</h3>
<p>A script for running tests from the command-line.</p> <h3>_cgi.pl</h3>
<p>Run your application as a CGI.</p> <h3>_fastcgi.pl</h3>
<p>Run the application as a fastcgi app. Either by hand, or call this from FastCgiServer in your http server config.</p> <h2>HELPERS</h2>
<p>The &quot;_create.pl&quot; script creates application components using Helper modules. The Catalyst team provides a good number of Helper modules for you to use. You can also add your own.</p>
<p>Helpers are classes that provide two methods.</p>

<pre>    * mk_compclass - creates the Component class
    * mk_comptest  - creates the Component test
</pre>
<p>So when you call &quot;scripts/myapp_create.pl view MyView TT&quot;, create will try to execute Catalyst::Helper::View::TT-&gt;mk_compclass and Catalyst::Helper::View::TT-&gt;mk_comptest.</p>
<p>See Catalyst::Helper::View::TT and Catalyst::Helper::Model::DBIC::Schema for examples.</p>
<p>All helper classes should be under one of the following namespaces.</p>

<pre>    Catalyst::Helper::Model::
    Catalyst::Helper::View::
    Catalyst::Helper::Controller::
</pre> <h3>COMMON HELPERS</h3>
<ul> <li>Catalyst::Helper::Model::DBIC::Schema - DBIx::Class models</li> <li>Catalyst::Helper::View::TT - Template Toolkit view</li> <li>Catalyst::Helper::Model::LDAP</li> <li>Catalyst::Helper::Model::Adaptor - wrap any class into a Catalyst model</li>
</ul>
<p><i>NOTE</i></p>
<p>The helpers will read author name from /etc/passwd by default. To override, please export the AUTHOR variable.</p> <h2>METHODS</h2> <h3>mk_compclass</h3>
<p>This method in your Helper module is called with $helper which is a Catalyst::Helper object, and whichever other arguments the user added to the command-line. You can use the $helper to call methods described below.</p>
<p>If the Helper module does not contain a &quot;mk_compclass&quot; method, it will fall back to calling &quot;render_file&quot;, with an argument of &quot;compclass&quot;.</p> <h3>mk_comptest</h3>
<p>This method in your Helper module is called with $helper which is a Catalyst::Helper object, and whichever other arguments the user added to the command-line. You can use the $helper to call methods described below.</p>
<p>If the Helper module does not contain a &quot;mk_compclass&quot; method, it will fall back to calling &quot;render_file&quot;, with an argument of &quot;comptest&quot;.</p> <h3>mk_stuff</h3>
<p>This method is called if the user does not supply any of the usual component types &quot;view&quot;, &quot;controller&quot;, &quot;model&quot;. It is passed the $helper object (an instance of Catalyst::Helper), and any other arguments the user typed.</p>
<p>There is no fallback for this method.</p> <h2>INTERNAL METHODS</h2>
<p>These are the methods that the Helper classes can call on the &lt;$helper&gt; object passed to them.</p> <h3>render_file ($file, $path, $vars, $perms)</h3>
<p>Render and create a file from a template in DATA using Template Toolkit. $file is the relevant chunk of the __DATA__ section, $path is the path to the file, $vars is the hashref as expected by Template Toolkit and $perms are desired permissions (or system defaults if not set).</p> <h3>get_file ($class, $file)</h3>
<p>Fetch file contents from the DATA section. This is used internally by &quot;render_file&quot;. $class is the name of the class to get the DATA section from. __PACKAGE__ or ( <b>caller</b>(0) )[0] might be sensible values for this.</p> <h3>mk_app</h3>
<p>Create the main application skeleton. This is called by catalyst.pl.</p> <h3>mk_component ($app)</h3>
<p>This method is called by create.pl to make new components for your application.</p> <h3>mk_dir ($path)</h3>
<p>Surprisingly, this function makes a directory.</p> <h3>mk_file ($file, $content)</h3>
<p>Writes content to a file. Called by &quot;render_file&quot;.</p> <h3>next_test ($test_name)</h3>
<p>Calculates the name of the next numbered test file and returns it. Don't give the number or the .t suffix for the test name.</p> <h3>get_sharedir_file</h3>
<p>Method for getting a file out of share/</p> <h3>render_file_contents</h3>
<p>Process a Template::Toolkit template.</p> <h3>render_sharedir_file</h3>
<p>Render a template/image file from our share directory</p> <h2>NOTE</h2>
<p>The helpers will read author name from /etc/passwd by default. To override, please export the AUTHOR variable.</p> <h2>SEE ALSO</h2>
<p>Catalyst::Manual, Catalyst::Test, Catalyst::Request, Catalyst::Response, Catalyst</p> <h2>AUTHORS</h2>
<p>Catalyst Contributors, see Catalyst.pm</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
