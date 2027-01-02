---
title: "ModPerl::Registry(3)"
name: "modperl-registry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-registry/"
description: "ModPerl::Registry – Run unaltered CGI scripts persistently under mod_perl"
---

<p>ModPerl::Registry – Run unaltered CGI scripts persistently under mod_perl</p> <h2>Synopsis</h2>
<pre><code>  # httpd.conf
  PerlModule ModPerl::Registry
  Alias /perl/ /home/httpd/perl/
  &lt;Location /perl&gt;
      SetHandler perl-script
      PerlResponseHandler ModPerl::Registry
      #PerlOptions +ParseHeaders
      #PerlOptions -GlobalRequest
      Options +ExecCGI
  &lt;/Location&gt;</code></pre><h2>Description</h2>
<p>URIs in the form of &quot;http://example.com/perl/test.pl&quot; will be compiled as the body of a Perl subroutine and executed. Each child process will compile the subroutine once and store it in memory. It will recompile it whenever the file (e.g. <i>test.pl</i> in our example) is updated on disk. Think of it as an object oriented server with each script implementing a class loaded at runtime.</p>
<p>The file looks much like a &quot;normal&quot; script, but it is compiled into a subroutine.</p>
<p>For example:</p>

<pre>  my $r = Apache2::RequestUtil-&gt;request;
  $r-&gt;content_type(&quot;text/html&quot;);
  $r-&gt;print(&quot;mod_perl rules!&quot;);
</pre>
<p>XXX: STOPPED here. Below is the old Apache::Registry document which I haven't worked through yet.</p>
<p>META: document that for now we don't <b>chdir()</b> into the script's dir, because it affects the whole process under threads. &quot;ModPerl::RegistryPrefork&quot; should be used by those who run only under prefork MPM.</p>
<p>This module emulates the CGI environment, allowing programmers to write scripts that run under CGI or mod_perl without change. Existing CGI scripts may require some changes, simply because a CGI script has a very short lifetime of one HTTP request, allowing you to get away with &quot;quick and dirty&quot; scripting. Using mod_perl and ModPerl::Registry requires you to be more careful, but it also gives new meaning to the word &quot;quick&quot;!</p>
<p>Be sure to read all mod_perl related documentation for more details, including instructions for setting up an environment that looks exactly like CGI:</p>

<pre> print &quot;Content-type: text/html\n\n&quot;;
 print &quot;Hi There!&quot;;
</pre>
<p>Note that each httpd process or &quot;child&quot; must compile each script once, so the first request to one server may seem slow, but each request there after will be faster. If your scripts are large and/or make use of many Perl modules, this difference should be noticeable to the human eye.</p> <h2>DirectoryIndex</h2>
<p>If you are trying setup a DirectoryIndex under a Location covered by ModPerl::Registry* you might run into some trouble.</p>
<p>META: if this gets added to core, replace with real documentation. See http://marc.theaimsgroup.com/?l=apache-modperl&amp;m=112805393100758&amp;w=2</p> <h2>Special Blocks</h2> <h3>&quot;BEGIN&quot; Blocks</h3>
<p>&quot;BEGIN&quot; blocks defined in scripts running under the &quot;ModPerl::Registry&quot; handler behave similarly to the normal mod_perl handlers plus:</p>
<ul> <li>Only once, if pulled in by the parent process via &quot;Apache2::RegistryLoader&quot;.</li> <li>An additional time, once per child process or Perl interpreter, each time the script file changes on disk.</li>
</ul>
<p>&quot;BEGIN&quot; blocks defined in modules loaded from &quot;ModPerl::Registry&quot; scripts behave identically to the normal mod_perl handlers, regardless of whether they define a package or not.</p> <h3>&quot;CHECK&quot; and &quot;INIT&quot; Blocks</h3>
<p>Same as normal mod_perl handlers.</p> <h3>&quot;END&quot; Blocks</h3>
<p>&quot;END&quot; blocks encountered during compilation of a script, are called after the script has completed its run, including subsequent invocations when the script is cached in memory. This is assuming that the script itself doesn't define a package on its own. If the script defines its own package, the &quot;END&quot; blocks in the scope of that package will be executed at the end of the interpretor's life.</p>
<p>&quot;END&quot; blocks residing in modules loaded by registry script will be executed only once, when the interpreter exits.</p> <h2>Security</h2>
<p>&quot;ModPerl::Registry::handler&quot; performs the same sanity checks as mod_cgi does, before running the script.</p> <h2>Environment</h2>
<p>The Apache function `exit' overrides the Perl core built-in function.</p> <h2>Commandline Switches In First Line</h2>
<p>Normally when a Perl script is run from the command line or under CGI, arguments on the `#!' line are passed to the perl interpreter for processing.</p>
<p>&quot;ModPerl::Registry&quot; currently only honors the <b>-w</b> switch and will enable the &quot;warnings&quot; pragma in such case.</p>
<p>Another common switch used with CGI scripts is <b>-T</b> to turn on taint checking. This can only be enabled when the server starts with the configuration directive:</p>

<pre> PerlSwitches -T
</pre>
<p>However, if taint checking is not enabled, but the <b>-T</b> switch is seen, &quot;ModPerl::Registry&quot; will write a warning to the <i>error_log</i> file.</p> <h2>Debugging</h2>
<p>You may set the debug level with the $ModPerl::Registry::Debug bitmask</p>

<pre> 1 =&gt; log recompile in errorlog
 2 =&gt; ModPerl::Debug::dump in case of $@
 4 =&gt; trace pedantically
</pre> <h2>Caveats</h2>
<p>ModPerl::Registry makes things look just the CGI environment, however, you must understand that this *is not CGI*. Each httpd child will compile your script into memory and keep it there, whereas CGI will run it once, cleaning out the entire process space. Many times you have heard &quot;always use &quot;-w&quot;, always use &quot;-w&quot; and 'use strict'&quot;. This is more important here than anywhere else! Some other important caveats to keep in mind are discussed on the Perl Reference page.</p> <h2>Authors</h2>
<p>Andreas J. Koenig, Doug MacEachern and Stas Bekman.</p> <h2>See Also</h2>
<p>&quot;ModPerl::RegistryCooker&quot;, &quot;ModPerl::RegistryBB&quot; and &quot;ModPerl::PerlRun&quot;.</p>
