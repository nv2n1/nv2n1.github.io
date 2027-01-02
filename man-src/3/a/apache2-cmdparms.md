---
title: "Apache2::CmdParms(3)"
name: "apache2-cmdparms"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-cmdparms/"
description: "Apache2::CmdParms – Perl API for Apache command parameters object"
---

<p>Apache2::CmdParms – Perl API for Apache command parameters object</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::CmdParms ();
  use Apache2::Module ();
  use Apache2::Const -compile =&gt; qw(NOT_IN_LOCATION);
  
  my @directives = (
    {
      name =&gt; 'MyDirective',
      cmd_data =&gt; 'some extra data',
    },
  );
  
  Apache2::Module::add(__PACKAGE__, \@directives);
  
  sub MyDirective {
      my ($self, $parms, $args) = @_;
  
      # push config
      $parms-&gt;add_config(['ServerTokens off']);
  
      # this command's command object
      $cmd = $parms-&gt;cmd;
  
      # check the current command's context
      $error = $parms-&gt;check_cmd_context(Apache2::Const::NOT_IN_LOCATION);
  
      # this command's context
      $context = $parms-&gt;context;
  
      # this command's directive object
      $directive = $parms-&gt;directive;
  
      # the extra information passed thru cmd_data to
      # Apache2::Module::add()
      $info = $parms-&gt;info;
  
      # which methods are &lt;Limit&gt;ed ?
      $is_limited = $parms-&gt;method_is_limited('GET');
  
      # which allow-override bits are set
      $override = $parms-&gt;override;
  
      # which Options are allowed by AllowOverride (since Apache 2.2)
      $override = $parms-&gt;override_opts;
  
      # the path this command is being invoked in
      $path = $parms-&gt;path;
  
      # this command's pool
      $p = $parms-&gt;pool;
  
      # this command's configuration time pool
      $p = $parms-&gt;temp_pool;
  }</code></pre><h2>Description</h2>
<p>&quot;Apache2::CmdParms&quot; provides the Perl API for Apache command parameters object.</p> <h2>API</h2>
<p>&quot;Apache2::CmdParms&quot; provides the following functions and/or methods:</p> <h3>&quot;add_config&quot;</h3>
<p>Dynamically add Apache configuration at request processing runtime:</p>

<pre>  $parms-&gt;add_config($lines);
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>arg1: $lines (ARRAY ref)</dt> 
<dd>An ARRAY reference containing configuration lines per element, without the new line terminators.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: &quot;$s-&gt;add_config&quot;, &quot;$r-&gt;add_config&quot;</p> <h3>&quot;check_cmd_context&quot;</h3>
<p>Check the current command against a context bitmask of forbidden contexts.</p>

<pre>  $error = $parms-&gt;check_cmd_context($check);
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>arg1: $check ( &quot;Apache2::Const :context constant&quot; )</dt> 
<dd>the context to check against.</dd> 
<dt>ret: $error ( string / undef )</dt> 
<dd>If the context is forbidden, this method returns a textual description of why it was forbidden. If the context is permitted, this method returns &quot;undef&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example here is how to check whether a command is allowed in the &quot;&lt;Location&gt;&quot; container:</p>

<pre>  use Apache2::Const -compile qw(NOT_IN_LOCATION);
  if (my $error = $parms-&gt;check_cmd_context(Apache2::Const::NOT_IN_LOCATION)) {
      die &quot;directive ... not allowed in &lt;Location&gt; context&quot;
  }
</pre> <h3>&quot;cmd&quot;</h3>
<p>This module's command information</p>

<pre>  $cmd = $parms-&gt;cmd();
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;directive&quot;</h3>
<p>This command's directive object in the configuration tree</p>

<pre>  $directive = $parms-&gt;directive;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $directive ( &quot;Apache2::Directive object&quot; )</dt> 
<dd>The current directive node in the configuration tree</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;info&quot;</h3>
<p>The extra information passed through &quot;cmd_data&quot; in Apache2::Module::add().</p>

<pre>  $info = $parms-&gt;info;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $info ( string )</dt> 
<dd>The string passed in &quot;cmd_data&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example here is how to pass arbitrary information to a directive subroutine:</p>

<pre>  my @directives = (
    {
      name =&gt; 'MyDirective1',
      func =&gt; \&amp;MyDirective,
      cmd_data =&gt; 'One',
    },
    {
      name =&gt; 'MyDirective2',
      func =&gt; \&amp;MyDirective,
      cmd_data =&gt; 'Two',
    },
  );
  Apache2::Module::add(__PACKAGE__, \@directives);
  
  sub MyDirective {
    my ($self, $parms, $args) = @_;
    my $info = $parms-&gt;info;
  }
</pre>
<p>In this example $info will either be 'One' or 'Two' depending on whether the directive was called as <i>MyDirective1</i> or <i>MyDirective2</i>.</p> <h3>&quot;method_is_limited&quot;</h3>
<p>Discover if a method is &lt;Limit&gt;ed in the current scope</p>

<pre>  $is_limited = $parms-&gt;method_is_limited($method);
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>arg1: $method (string)</dt> 
<dd>The name of the method to check for</dd> 
<dt>ret: $is_limited ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, to check if the &quot;GET&quot; method is being &quot;&lt;Limit&gt;&quot;ed in the current scope, do:</p>

<pre>  if ($parms-&gt;method_is_limited('GET') {
      die &quot;...&quot;;
  }
</pre> <h3>&quot;override&quot;</h3>
<p>Which allow-override bits are set (&quot;AllowOverride&quot; directive)</p>

<pre>  $override = $parms-&gt;override;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $override ( bitmask )</dt> 
<dd>the allow-override bits bitmask, which can be tested against &quot;Apache2::Const :override constants&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example to check that the &quot;AllowOverride&quot;'s &quot;AuthConfig&quot; and &quot;FileInfo&quot; options are enabled for this command, do:</p>

<pre>  use Apache2::Const -compile qw(:override);
  $wanted = Apache2::Const::OR_AUTHCFG | Apache2::Const::OR_FILEINFO;
  $masked = $parms-&gt;override &amp; $wanted;
  unless ($wanted == $masked) {
      die &quot;...&quot;;
  }
</pre> <h3>&quot;override_opts&quot;</h3>
<p>Which options are allowed to be overridden by &quot;.htaccess&quot; files. This is set by &quot;AllowOverride Options=...&quot;.</p>

<pre>  $override_opts = $parms-&gt;override_opts;
</pre>
<p>Enabling single options was introduced with Apache 2.2. For Apache 2.0 this function simply returns a bitmask with all options allowed.</p>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $override_opts ( bitmask )</dt> 
<dd>the bitmask, which can be tested against &quot;Apache2::Const :options constants&quot;.</dd> 
<dt>since: 2.0.3</dt> 

</dl> <h3>&quot;path&quot;</h3>
<p>The current pathname/location/match of the block this command is in</p>

<pre>  $path = $parms-&gt;path;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $path ( string / &quot;undef&quot; )</dt> 
<dd>If configuring for a block like &lt;Location&gt;, &lt;LocationMatch&gt;, &lt;Directory&gt;, etc., the pathname part of that directive. Otherwise, &quot;undef&quot; is returned.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example for a container block:</p>

<pre>  &lt;Location /foo&gt;
  ...
  &lt;/Location&gt;
</pre>
<p><i>'/foo'</i> will be returned.</p> <h3>&quot;pool&quot;</h3>
<p>Pool associated with this command</p>

<pre>  $p = $parms-&gt;pool;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server&quot;</h3>
<p>The (vhost) server this command was defined in <i>httpd.conf</i></p>

<pre>  $s = $parms-&gt;server;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $s ( &quot;Apache2::Server object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;temp_pool&quot;</h3>
<p>Pool for scratch memory; persists during configuration, but destroyed before the first request is served.</p>

<pre>  $temp_pool = $parms-&gt;temp_pool;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $temp_pool ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Most likely you shouldn't use this pool object, unless you know what you are doing. Use &quot;$parms-&gt;pool&quot; instead.</p> <h2>Unsupported API</h2>
<p>&quot;Apache2::CmdParms&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;context&quot;</h3>
<p>Get context containing pointers to modules' per-dir config structures.</p>

<pre>  $context = $parms-&gt;context;
</pre>
<dl> 
<dt>obj: $parms ( &quot;Apache2::CmdParms object&quot; )</dt> 
 
<dt>ret: $newval ( &quot;Apache2::ConfVector object&quot; )</dt> 
<dd>Returns the commands' per-dir config structures</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
