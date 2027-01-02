---
title: "Apache2::Module(3)"
name: "apache2-module"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-module/"
description: "Apache2::Module – Perl API for creating and working with Apache modules"
---

<p>Apache2::Module – Perl API for creating and working with Apache modules</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Module ();
  
  #Define a configuration directive
  my @directives = (
      {
          name =&gt; 'MyDirective',
      }
  );
  
  Apache2::Module::add(__PACKAGE__, \@directives);
  
  # iterate over the whole module list
  for (my $modp = Apache2::Module::top_module(); $modp; $modp = $modp-&gt;next) {
      my $name                  = $modp-&gt;name;
      my $index                 = $modp-&gt;module_index;
      my $ap_api_major_version  = $modp-&gt;ap_api_major_version;
      my $ap_api_minor_version  = $modp-&gt;ap_api_minor_version;
      my $commands              = $modp-&gt;cmds;
  }
  
  # find a specific module
  my $module = Apache2::Module::find_linked_module('mod_ssl.c');
  
  # remove a specific module
  $module-&gt;remove_loaded_module();
  
  # access module configuration from a directive
  sub MyDirective {
      my ($self, $parms, $args) = @_;
      my  $srv_cfg = Apache2::Module::get_config($self, $parms-&gt;server);
      [...]
  }
  
  # test if an Apache module is loaded
  if (Apache2::Module::loaded('mod_ssl.c')) {
      [...]
  }
  
  # test if a Perl module is loaded
  if (Apache2::Module::loaded('Apache2::Status')) {
      [...]
  }</code></pre><h2>Description</h2>
<p>&quot;Apache2::Module&quot; provides the Perl API for creating and working with Apache modules</p>
<p>See Apache Server Configuration Customization in Perl.</p> <h2>API</h2>
<p>&quot;Apache2::Module&quot; provides the following functions and/or methods:</p> <h3>&quot;add&quot;</h3>
<p>Add a module's custom configuration directive to Apache.</p>

<pre>  Apache2::Module::add($package, $cmds);
</pre>
<dl> 
<dt>arg1: $package ( string )</dt> 
<dd>the package of the module to add</dd> 
<dt>arg2: $cmds ( ARRAY of HASH refs )</dt> 
<dd>the list of configuration directives to add</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also Apache Server Configuration Customization in Perl.</p> <h3>&quot;ap_api_major_version&quot;</h3>
<p>Get the httpd API version this module was build against, <b>not</b> the module's version.</p>

<pre>  $major_version = $module-&gt;ap_api_major_version();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $major_version ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This methid is used to check that module is compatible with this version of the server before loading it.</p> <h3>&quot;ap_api_minor_version&quot;</h3>
<p>Get the module API minor version.</p>

<pre>  $minor_version = $module-&gt;ap_api_minor_version();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $minor_version ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>ap_api_minor_version() provides API feature milestones.</p>
<p>It's not checked during module init.</p> <h3>&quot;cmds&quot;</h3>
<p>Get the &quot;Apache2::Command&quot; object, describing all of the directives this module defines.</p>

<pre>  $command = $module-&gt;cmds();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $command ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;get_config&quot;</h3>
<p>Retrieve a module's configuration. Used by configuration directives.</p>

<pre>  $cfg = Apache2::Module::get_config($class, $server, $dir_config);
  $cfg = Apache2::Module::get_config($class, $server);
  $cfg =          $self-&gt;get_config($server, $dir_config);
  $cfg =          $self-&gt;get_config($server);
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>arg1: $class ( string )</dt> 
<dd>The Perl package this configuration is for</dd> 
<dt>arg2: $server ( &quot;Apache2::ServerRec object&quot; )</dt> 
<dd>The current server, typically &quot;$r-&gt;server&quot; or &quot;$parms-&gt;server&quot;.</dd> 
<dt>opt arg3: $dir_config ( &quot;Apache2::ConfVector object&quot; )</dt> 
<dd>By default, the configuration returned is the server level one. To retrieve the per directory configuration, use &quot;$r-&gt;per_dir_config&quot; as a last argument.</dd> 
<dt>ret: $cfg (HASH reference)</dt> 
<dd>A reference to the hash holding the module configuration data.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also Apache Server Configuration Customization in Perl.</p> <h3>&quot;find_linked_module&quot;</h3>
<p>Find a module based on the name of the module</p>

<pre>  $module = Apache2::Module::find_linked_module($name);
</pre>
<dl> 
<dt>arg1: $name ( string )</dt> 
<dd>The name of the module ending in &quot;.c&quot;</dd> 
<dt>ret: $module ( &quot;Apache2::Module object&quot; )</dt> 
<dd>The module object if found, &quot;undef&quot; otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  my $module = Apache2::Module::find_linked_module('mod_ssl.c');
</pre> <h3>&quot;loaded&quot;</h3>
<p>Determine if a certain module is loaded</p>

<pre>  $loaded = Apache2::Module::loaded($module);
</pre>
<dl> 
<dt>name: $module ( string )</dt> 
<dd>The name of the module to search for. <p>If $module ends with &quot;.c&quot;, search all the modules, statically compiled and dynamically loaded.</p> <p>If $module ends with &quot;.so&quot;, search only the dynamically loaded modules.</p> <p>If $module doesn't contain a &quot;.&quot;, search the loaded Perl modules (checks %INC).</p> </dd> 
<dt>ret: $loaded ( boolean )</dt> 
<dd>Returns true if the module is loaded, false otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, to test if this server supports ssl:</p>

<pre>  if (Apache2::Module::loaded('mod_ssl.c')) {
      [...]
  }
</pre>
<p>To test is this server dynamically loaded mod_perl:</p>

<pre>  if (Apache2::Module::loaded('mod_perl.so')) {
      [...]
  }
</pre>
<p>To test if &quot;Apache2::Status&quot; is loaded:</p>

<pre>  if (Apache2::Module::loaded('Apache2::Status')) {
      [...]
  }
</pre> <h3>&quot;module_index&quot;</h3>
<p>Get the index to this modules structures in config vectors.</p>

<pre>  $index = $module-&gt;module_index();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $index ( integer )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;name&quot;</h3>
<p>Get the name of the module's <i>.c</i> file</p>

<pre>  $name = $module-&gt;name();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $name ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example a mod_perl module, will return: <i>mod_perl.c</i>.</p> <h3>&quot;next&quot;</h3>
<p>Get the next module in the list, &quot;undef&quot; if this is the last module in the list.</p>

<pre>  $next_module = $module-&gt;next();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: $next_module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;remove_loaded_module&quot;</h3>
<p>Remove a module from the list of loaded modules permanently.</p>

<pre>  $module-&gt;remove_loaded_module();
</pre>
<dl> 
<dt>obj: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;top_module&quot;</h3>
<p>Returns the first module in the module list. Useful to start a module iteration.</p>

<pre>  $module = Apache2::Module::top_module();
</pre>
<dl> 
<dt>ret: $module ( &quot;Apache2::Module object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
