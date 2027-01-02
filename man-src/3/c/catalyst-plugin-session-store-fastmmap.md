---
title: "Catalyst::Plugin::Session::Store::FastMmap(3)"
name: "catalyst-plugin-session-store-fastmmap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-store-fastmmap/"
description: "Catalyst::Plugin::Session::Store::FastMmap – FastMmap session storage backend."
---

<p>Catalyst::Plugin::Session::Store::FastMmap – FastMmap session storage backend.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/Session Session::Store::FastMmap Session::State::Foo/;
    MyApp-&gt;config(
        'Plugin::Session' =&gt; {
            expires =&gt; 3600,
            storage =&gt; '/tmp/session'
        },
    );
    # ... in an action:
    $c-&gt;session-&gt;{foo} = 'bar'; # will be saved</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Catalyst::Plugin::Session::Store::FastMmap&quot; is a fast session storage plugin for Catalyst that uses an mmap'ed file to act as a shared memory interprocess cache. It is based on Cache::FastMmap.</p> <h3>METHODS</h3>
<dl> 
<dt>get_session_data</dt> 
 
<dt>store_session_data</dt> 
 
<dt>delete_session_data</dt> 
 
<dt>delete_expired_sessions</dt> 
<dd>These are implementations of the required methods for a store. See Catalyst::Plugin::Session::Store.</dd> 
<dt>get_and_set_session_data</dt> 
<dd>This is the optional method for atomic write semantics. See Catalyst::Plugin::Session::AtomicWrite.</dd> 
<dt>setup_session</dt> 
<dd>Sets up the session cache file.</dd>
</dl> <h2>CAVEATS</h2>
<p>Very loaded sites with lots of data in the session hash may have old sessions expired prematurely, due to the LRU caching policy employed by Cache::FastMmap. To get around this you can increase the &quot;cache_size&quot; parameter, or switch session storage backends. Cache::FastMmap defaults to around 5mb (89 * 64k).</p>
<p>This is particularly inappropriate for use as a backend for e.g. Catalyst::Plugin::Session::PerUser, for example.</p>
<p>As Cache::FastMmap is not &quot;thread-safe&quot; (at least version 1.30 and before) therefore also this module does not work in multi-threaded environment. It is &quot;fork-safe&quot;, however keep in mind that on Win32 the perl &quot;fork&quot; call is implemented as an emulation via threads - that is the reason why you cannot use this store for example when running you catalyst application on Win32 platform with Catalyst::Engine::HTTP::Prefork engine.</p> <h2>CONFIGURATION</h2>
<p>These parameters are placed in the hash under the &quot;Plugin::Session&quot; key in the configuration hash.</p>
<dl> 
<dt>storage</dt> 
<dd>Specifies the file to be used for the sharing of session data. The default value will use File::Spec to find the default tempdir, and use a file named &quot;MyApp_session_data&quot;, where &quot;MyApp&quot; is replaced with the appname. <p>Note that the file will be created with mode 0640, which means that it will only be writeable by processes running with the same uid as the process that creates the file. If this may be a problem, for example if you may try to debug the program as one user and run it as another, specify a filename like &quot;/tmp/session-$&gt;&quot;, which includes the UID of the process in the filename.</p> </dd> 
<dt>init_file</dt> 
 
<dt>cache_size</dt> 
 
<dt>unlink_on_exit</dt> 
<dd>See the Cache::FastMmap documentation for the meaning of these keys. If these keys are not present Cache::FastMmap's defaults will be used.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Plugin::Session, Cache::FastMmap.</p> <h2>AUTHORS</h2>
<p>This module is derived from Catalyst::Plugin::Session::FastMmap code, and has been heavily modified since.</p>

<pre>  Andrew Ford
  Andy Grundman
  Christian Hansen
  Yuval Kogman, &lt;nothingmuch@woobling.org&gt;
  Marcus Ramberg
  Sebastian Riedel
  Tomas Doran, (t0m) &lt;bobtfish@bobtfish.net&gt;
</pre> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2012 the Catalyst::Plugin::Session::Store::FastMmap &quot;AUTHORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
