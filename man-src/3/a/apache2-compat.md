---
title: "Apache2::compat(3)"
name: "apache2-compat"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-compat/"
description: "Apache2::compat – 1.0 backward compatibility functions deprecated in 2.0"
---

<p>Apache2::compat -- 1.0 backward compatibility functions deprecated in 2.0</p> <h2>Synopsis</h2>
<pre><code>  # either add at the very beginning of startup.pl
  use Apache2::compat;
  # or httpd.conf
  PerlModule Apache2::compat
  # override and restore compat functions colliding with mp2 API
  Apache2::compat::override_mp2_api('Apache2::Connection::local_addr');
  my ($local_port, $local_addr) = sockaddr_in($c-&gt;local_addr);
  Apache2::compat::restore_mp2_api('Apache2::Connection::local_addr');</code></pre><h2>Description</h2>
<p>&quot;Apache2::compat&quot; provides mod_perl 1.0 compatibility layer and can be used to smooth the transition process to mod_perl 2.0.</p>
<p>It includes functions that have changed their API or were removed in mod_perl 2.0. If your code uses any of those functions, you should load this module at the server startup, and everything should work as it did in 1.0. If it doesn't please report the bug, but before you do that please make sure that your code does work properly under mod_perl 1.0.</p>
<p>However, remember, that it's implemented in pure Perl and not C, therefore its functionality is not optimized and it's the best to try to port your code not to use deprecated functions and stop using the compatibility layer.</p> <h2>Compatibility Functions Colliding with mod_perl 2.0 API</h2>
<p>Most of the functions provided by Apache2::compat don't interfere with mod_perl 2.0 API. However there are several functions which have the same name in the mod_perl 1.0 and mod_perl 2.0 API, accept the same number of arguments, but either the arguments themselves aren't the same or the return values are different. For example the mod_perl 1.0 code:</p>

<pre>  require Socket;
  my $sockaddr_in = $c-&gt;local_addr;
  my ($local_port, $local_addr) = Socket::sockaddr_in($sockaddr_in);
</pre>
<p>should be adjusted to be:</p>

<pre>  require Apache2::Connection;
  require APR::SockAddr;
  my $sockaddr = $c-&gt;local_addr;
  my ($local_port, $local_addr) = ($sockaddr-&gt;port, $sockaddr-&gt;ip_get);
</pre>
<p>to work under mod_perl 2.0.</p>
<p>As you can see in mod_perl 1.0 API <b>local_addr()</b> was returning a SOCKADDR_IN object (see the Socket perl manpage), in mod_perl 2.0 API it returns an &quot;APR::SockAddr&quot; object, which is a totally different beast. If Apache2::compat overrides the function local_addr() to be back-compatible with mod_perl 1.0 API. Any code that relies on this function to work as it should under mod_perl 2.0 will be broken. Therefore the solution is not to override local_addr() by default. Instead a special API is provided which overrides colliding functions only when needed and which can be restored when no longer needed. So for example if you have code from mod_perl 1.0:</p>

<pre>  my ($local_port, $local_addr) = Socket::sockaddr_in($c-&gt;local_addr);
</pre>
<p>and you aren't ready to port it to to use the mp2 API:</p>

<pre>  my ($local_port, $local_addr) = ($c-&gt;local_addr-&gt;port,
                                   $c-&gt;local_addr-&gt;ip_get);
</pre>
<p>you could do the following:</p>

<pre>  Apache2::compat::override_mp2_api('Apache2::Connection::local_addr');
  my ($local_port, $local_addr) = Socket::sockaddr_in($c-&gt;local_addr);
  Apache2::compat::restore_mp2_api('Apache2::Connection::local_addr');
</pre>
<p>Notice that you need to restore the API as soon as possible.</p>
<p>Both override_mp2_api() and restore_mp2_api() accept a list of functions to operate on.</p> <h3>Available Overridable Functions</h3>
<p>At the moment the following colliding functions are available for overriding:</p>
<dl> 
<dt>Apache2::RequestRec::notes</dt> 
 
<dt>Apache2::RequestRec::filename</dt> 
 
<dt>Apache2::RequestRec::finfo</dt> 
 
<dt>Apache2::Connection::local_addr</dt> 
 
<dt>Apache2::Connection::remote_addr</dt> 
 
<dt>Apache2::Util::ht_time</dt> 
 
<dt>Apache2::Module::top_module</dt> 
 
<dt>Apache2::Module::get_config</dt> 
 
<dt>APR::URI::unparse</dt> 

</dl> <h2>Use in CPAN Modules</h2>
<p>The short answer: <b>Do not use</b> &quot;Apache2::compat&quot; in CPAN modules.</p>
<p>The long answer:</p>
<p>&quot;Apache2::compat&quot; is useful during the mod_perl 1.0 code porting. Though remember that it's implemented in pure Perl. In certain cases it overrides mod_perl 2.0 methods, because their API is very different and doesn't map 1:1 to mod_perl 1.0. So if anything, not under user's control, loads &quot;Apache2::compat&quot; user's code is forced to use the potentially slower method. Which is quite bad.</p>
<p>Some users may choose to keep using &quot;Apache2::compat&quot; in production and it may perform just fine. Other users will choose not to use that module, by porting their code to use mod_perl 2.0 API. However it should be users' choice whether to load this module or not and not to be enforced by CPAN modules.</p>
<p>If you port your CPAN modules to work with mod_perl 2.0, you should follow the porting Perl and XS module guidelines.</p>
<p>Users that are stuck with CPAN modules preloading &quot;Apache2::compat&quot;, can prevent this from happening by adding</p>

<pre>  $INC{'Apache2/compat.pm'} = __FILE__;
</pre>
<p>at the very beginning of their <i>startup.pl</i>. But this will most certainly break the module that needed this module.</p> <h2>API</h2>
<p>You should be reading the mod_perl 1.0 API docs for usage of the methods and functions in this package, since what this module is doing is providing a backwards compatibility and it makes no sense to duplicate documentation.</p>
<p>Another important document to read is: Migrating from mod_perl 1.0 to mod_perl 2.0 which covers all mod_perl 1.0 constants, functions and methods that have changed in mod_perl 2.0.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
