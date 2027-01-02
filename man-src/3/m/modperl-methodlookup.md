---
title: "ModPerl::MethodLookup(3)"
name: "modperl-methodlookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-modperl-methodlookup/"
description: "ModPerl::MethodLookup – Lookup mod_perl modules, objects and methods"
---

<p>ModPerl::MethodLookup -- Lookup mod_perl modules, objects and methods</p> <h2>Synopsis</h2>
<pre><code>  use ModPerl::MethodLookup;
  
  # return all module names containing XS method 'print'
  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print');
  
  # return only module names containing method 'print' which
  # expects the first argument to be of type 'Apache2::Filter'
  # (here $filter is an Apache2::Filter object)
  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print', $filter);
  # or
  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print', 'Apache2::Filter');
  
  # what XS methods defined by module 'Apache2::Filter'
  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_module('Apache2::Filter');
  
  # what XS methods can be invoked on the object $r (or a ref)
  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_object($r);
  # or
  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_object('Apache2::RequestRec');
  
  # preload all mp2 modules in startup.pl
  ModPerl::MethodLookup::preload_all_modules();
  
  # command line shortcuts
  % perl -MModPerl::MethodLookup -e print_module \
    Apache2::RequestRec Apache2::Filter
  % perl -MModPerl::MethodLookup -e print_object Apache2
  % perl -MModPerl::MethodLookup -e print_method \
    get_server_built request
  % perl -MModPerl::MethodLookup -e print_method read
  % perl -MModPerl::MethodLookup -e print_method read APR::Bucket</code></pre><h2>Description</h2>
<p>mod_perl 2.0 provides many methods, which reside in various modules. One has to load each of the modules before using the desired methods. &quot;ModPerl::MethodLookup&quot; provides the Perl API for finding module names which contain methods in question and other helper functions, to find out out what methods defined by some module, what methods can be called on a given object, etc.</p> <h2>API</h2> <h3>lookup_method()</h3>
<p>Find modules (packages) containing a certain method</p>

<pre>  ($hint, @modules) = lookup_method($method_name);
  ($hint, @modules) = lookup_method($method_name, $object);
  ($hint, @modules) = lookup_method($method_name, $class));
</pre>
<dl> 
<dt>arg1: $method_name ( string )</dt> 
<dd>the method name to look up</dd> 
<dt>opt arg2: $object or $class</dt> 
<dd>a blessed object or the name of the class it's blessed into. If there is more than one match, this extra information is used to return only modules containing methods operating on the objects of the same kind. <p>If a sub-classed object is passed it'll be handled correctly, by checking its super-class(es). This usage is useful when the &quot;AUTOLOAD&quot; is used to find a not yet loaded module which include the called method.</p> </dd> 
<dt>ret1: $hint</dt> 
<dd>a string containing a human readable lookup result, suggesting which modules should be loaded, ready for copy-n-paste or explaining the failure if the lookup didn't succeed.</dd> 
<dt>ret2: @modules</dt> 
<dd>an array of modules which have matched the query, i.e. the names of the modules which contain the requested method.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<p>Return all module names containing XS method <i>print</i>:</p>

<pre>  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print');
</pre>
<p>Return only module names containing method <i>print</i> which expects the first argument to be of type &quot;Apache2::Filter&quot;:</p>

<pre>  my $filter = bless {}, 'Apache2::Filter';
  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print', $filter);
</pre>
<p>or:</p>

<pre>  my ($hint, @modules) =
      ModPerl::MethodLookup::lookup_method('print', 'Apache2::Filter');
</pre> <h3>lookup_module()</h3>
<p>Find methods contained in a certain module (package)</p>

<pre>  ($hint, @methods) = lookup_module($module_name);
</pre>
<dl> 
<dt>arg1: $module_name ( string )</dt> 
<dd>the module name</dd> 
<dt>ret1: $hint</dt> 
<dd>a string containing a human readable lookup result, suggesting, which methods the module $module_name implements, or explaining the failure if the lookup failed.</dd> 
<dt>ret2: @methods</dt> 
<dd>an array of methods which have matched the query, i.e. the names of the methods defined in the requested module.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>
<p>What XS methods defined by module &quot;Apache2::Filter&quot;:</p>

<pre>  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_module('Apache2::Filter');
</pre> <h3>lookup_object()</h3>
<pre>  ($hint, @methods) = lookup_object($object);
  ($hint, @methods) = lookup_object($class);
</pre>
<dl> 
<dt>arg1: $object or $class</dt> 
<dd>an object or a name of a class an object is blessed into <p>If a sub-classed object is passed it'll be handled correctly, by including methods provided by its super-class(es).</p> </dd> 
<dt>ret1: $hint</dt> 
<dd>a string containing a human readable lookup result, suggesting, which methods the given object can invoke (including module names that need to be loaded to use those methods), or explaining the failure if the lookup failed.</dd> 
<dt>ret2: @methods</dt> 
<dd>an array of methods which have matched the query, i.e. the names of the methods that can be invoked on the given object (or its class name).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: As of this writing this function may miss some of the functions/methods that can be invoked on the given object. Currently we can't programmatically deduct the objects they are invoked on, because these methods are written in pure XS and manipulate the arguments stack themselves. Currently these are mainly XS functions, not methods, which of course aren't invoked on objects. There are also logging function wrappers (&quot;Apache2::Log&quot;).</p>
<p>Examples:</p>
<p>What XS methods can be invoked on the object $r:</p>

<pre>  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_object($r);
</pre>
<p>or $r's class -- &quot;Apache2::RequestRec&quot;:</p>

<pre>  my ($hint, @methods) =
      ModPerl::MethodLookup::lookup_object('Apache2::RequestRec');
</pre> <h3>preload_all_modules()</h3>
<p>The function preload_all_modules() preloads all mod_perl 2.0 modules, which implement their API in XS. This is similar to the mod_perl 1.0 behavior which has most of its methods loaded at the startup.</p>
<p>CPAN modules developers should make sure their distribution loads each of the used mod_perl 2.0 modules explicitly, and not use this function, as it takes the fine control away from the users. One should avoid doing this the production server (unless all modules are used indeed) in order to save memory.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>print_method()</h3>
<p>print_method() is a convenience wrapper for lookup_method(), mainly designed to be used from the command line. For example to print all the modules which define method <i>read</i> execute:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_method read
</pre>
<p>Since this will return more than one module, we can narrow the query to only those methods which expect the first argument to be blessed into class &quot;APR::Bucket&quot;:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_method read APR::Bucket
</pre>
<p>You can pass more than one method and it'll perform a lookup on each of the methods. For example to lookup methods &quot;get_server_built&quot; and &quot;request&quot; you can do:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_method \
    get_server_built request
</pre>
<p>The function print_method() is exported by default.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>print_module()</h3>
<p>print_module() is a convenience wrapper for lookup_module(), mainly designed to be used from the command line. For example to print all the methods defined in the module &quot;Apache2::RequestRec&quot;, followed by methods defined in the module &quot;Apache2::Filter&quot; you can run:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_module \
    Apache2::RequestRec Apache2::Filter
</pre>
<p>The function print_module() is exported by default.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h3>print_object()</h3>
<p>print_object() is a convenience wrapper for lookup_object(), mainly designed to be used from the command line. For example to print all the methods that can be invoked on object blessed into a class &quot;Apache2::RequestRec&quot; run:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_object \
    Apache2::RequestRec
</pre>
<p>Similar to print_object(), more than one class can be passed to this function.</p>
<p>The function print_object() is exported by default.</p>
<dl> 
<dt>since: 2.0.00</dt> 

</dl> <h2>Applications</h2> <h3>&quot;AUTOLOAD&quot;</h3>
<p>When Perl fails to locate a method it checks whether the package the object belongs to has an &quot;AUTOLOAD&quot; function defined and if so, calls it with the same arguments as the missing method while setting a global variable $AUTOLOAD (in that package) to the name of the originally called method. We can use this facility to lookup the modules to be loaded when such a failure occurs. Though since we have many packages to take care of we will use a special &quot;UNIVERSAL::AUTOLOAD&quot; function which Perl calls if can't find the &quot;AUTOLOAD&quot; function in the given package.</p>
<p>In that function you can query &quot;ModPerl::MethodLookup&quot;, <b>require()</b> the module that includes the called method and call that method again using the <b>goto()</b> trick:</p>

<pre>  use ModPerl::MethodLookup;
  sub UNIVERSAL::AUTOLOAD {
      my ($hint, @modules) =
          ModPerl::MethodLookup::lookup_method($UNIVERSAL::AUTOLOAD, @_);
      if (@modules) {
          eval &quot;require $_&quot; for @modules;
          goto &amp;$UNIVERSAL::AUTOLOAD;
      }
      else {
          die $hint;
      }
  }
</pre>
<p>However we don't endorse this approach. It's a better approach to always abort the execution which printing the $hintand use fix the code to load the missing module. Moreover installing &quot;UNIVERSAL::AUTOLOAD&quot; may cause a lot of problems, since once it's installed Perl will call it every time some method is missing (e.g. undefined &quot;DESTROY&quot; methods). The following approach seems to somewhat work for me. It installs &quot;UNIVERSAL::AUTOLOAD&quot; only when the the child process starts.</p>

<pre>  httpd.conf:
  -----------
  PerlChildInitHandler ModPerl::MethodLookupAuto
  startup.pl:
  -----------
  {
      package ModPerl::MethodLookupAuto;
      use ModPerl::MethodLookup;
    
      use Carp;
      sub handler {
    
          *UNIVERSAL::AUTOLOAD = sub {
              my $method = $AUTOLOAD;
              return if $method =~ /DESTROY/; # exclude DESTROY resolving
    
              my ($hint, @modules) =
                  ModPerl::MethodLookup::lookup_method($method, @_);
              $hint ||= &quot;Can't find method $AUTOLOAD&quot;;
              croak $hint;
          };
          return 0;
      }
  }
</pre>
<p>This example doesn't load the modules for you. It'll print to STDERR what module should be loaded, when a method from the not-yet-loaded module is called.</p>
<p>A similar technique is used by &quot;Apache2::porting&quot;.</p>
<p>META: there is a better version of AUTOLOAD discussed on the dev list. Replace the current one with it. (search the archive for EazyLife)</p> <h3>Command Line Lookups</h3>
<p>When a method is used and mod_perl has reported a failure to find it, it's often useful to use the command line query to figure out which module needs to be loaded. For example if when executing:</p>

<pre>  $r-&gt;construct_url();
</pre>
<p>mod_perl complains:</p>

<pre>  Can't locate object method &quot;construct_url&quot; via package
  &quot;Apache2::RequestRec&quot; at ...
</pre>
<p>you can ask &quot;ModPerl::MethodLookup&quot; for help:</p>

<pre>  % perl -MModPerl::MethodLookup -e print_method construct_url
  To use method 'construct_url' add:
          use Apache2::URI ();
</pre>
<p>and after copy-n-pasting the use statement in our code, the problem goes away.</p>
<p>One can create a handy alias for this technique. For example, C-style shell users can do:</p>

<pre>   % alias lookup &quot;perl -MModPerl::MethodLookup -e print_method&quot;
</pre>
<p>For Bash-style shell users:</p>

<pre>   % alias lookup=&quot;perl -MModPerl::MethodLookup -e print_method&quot;
</pre>
<p>Now the lookup is even easier:</p>

<pre>  % lookup construct_url
  to use method 'construct_url' add:
          use Apache2::URI;
</pre>
<p>Similar aliases can be provided for print_object() and print_module().</p> <h2>Todo</h2>
<p>These methods aren't yet picked by this module (the extract from the map file):</p>

<pre> modperl_filter_attributes     | MODIFY_CODE_ATTRIBUTES
 modperl_spawn_proc_prog       | spawn_proc_prog
 apr_ipsubnet_create           | new
</pre>
<p>Please report to the mod_perl development mailing list if you find any other missing methods. But remember that as of this moment the module reports only XS functions. In the future we may add support for pure perl functions/methods as well.</p> <h2>See Also</h2>
<ul> <li>the mod_perl 1.0 backward compatibility document</li> <li>porting Perl modules</li> <li>porting XS modules</li> <li>&quot;Apache2::porting&quot;</li>
</ul> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
