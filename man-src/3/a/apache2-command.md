---
title: "Apache2::Command(3)"
name: "apache2-command"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-command/"
description: "Apache2::Command – Perl API for accessing Apache module command information"
---

<p>Apache2::Command – Perl API for accessing Apache module command information</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Module ();
  use Apache2::Command ();
  my $module = Apache2::Module::find_linked_module('mod_perl.c');
  
  for (my $cmd = $module-&gt;cmds; $cmd; $cmd = $cmd-&gt;next) {
      $cmd-&gt;args_how();
      $cmd-&gt;errmsg();
      $cmd-&gt;name();
      $cmd-&gt;req_override();
  }</code></pre><h2>Description</h2>
<p>&quot;Apache2::Command&quot; provides the Perl API for accessing Apache module command information</p> <h2>API</h2>
<p>&quot;Apache2::Command&quot; provides the following functions and/or methods:</p> <h3>&quot;args_how&quot;</h3>
<p>What the command expects as arguments:</p>

<pre>  $how = $cmd-&gt;args_how();
</pre>
<dl> 
<dt>obj: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>ret: $how ( &quot;Apache2::Const :cmd_how constant&quot; )</dt> 
<dd>The flag value representing the type of this command (i.e. &quot;Apache2::Const::ITERATE&quot;, &quot;Apache2::Const::TAKE2&quot;).</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;errmsg&quot;</h3>
<p>Get <i>usage</i> message for that command, in case of syntax errors:</p>

<pre>  $error = $cmd-&gt;errmsg();
</pre>
<dl> 
<dt>obj: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>ret: $error ( string )</dt> 
<dd>The error message</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;name&quot;</h3>
<p>Get the name of this command:</p>

<pre>  $name = $cmd-&gt;name();
</pre>
<dl> 
<dt>obj: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>ret: $name ( string )</dt> 
<dd>The command name</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;next&quot;</h3>
<p>Get the next command in the chain of commands for this module:</p>

<pre>  $next = $cmd-&gt;next();
</pre>
<dl> 
<dt>obj: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>ret: $next ( &quot;Apache2::Command object&quot; )</dt> 
<dd>Returns the next command in the chain for this module, &quot;undef&quot; for the last command.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;req_override&quot;</h3>
<p>What overrides need to be allowed to enable this command:</p>

<pre>  $override = $cmd-&gt;req_override
</pre>
<dl> 
<dt>obj: $cmd ( &quot;Apache2::Command object&quot; )</dt> 
 
<dt>ret: $override ( &quot;Apache2::Const :override constant&quot; )</dt> 
<dd>The bit mask representing the overrides this command is allowed in (i.e &quot;Apache2::Const::OR_ALL&quot;/&quot;Apache2::Const::ACCESS_CONF&quot;).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:override);
  $cmd-&gt;req_override() &amp; Apache2::Const::OR_AUTHCFG;
  $cmd-&gt;req_override() &amp; Apache2::Const::OR_LIMIT;
</pre> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
