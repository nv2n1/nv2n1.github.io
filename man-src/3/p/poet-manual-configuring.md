---
title: "Poet::Manual::Configuring(3)"
name: "poet-manual-configuring"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-manual-configuring/"
description: "Poet::Manual::Configuring – Built-in Poet configuration options"
---

<p>Poet::Manual::Configuring – Built-in Poet configuration options</p> <h2>DESCRIPTION</h2>
<p>This is a list of configuration keys used by Poet itself. These may be placed in any Poet conf file, e.g. &quot;local.cfg&quot; or &quot;conf/global/*.cfg&quot;.</p>
<p>Entries like &quot;foo.bar&quot; can be listed either in dot notation</p>

<pre>    foo.bar: 5
</pre>
<p>or as part of a hash:</p>

<pre>    foo:
       bar: 5
</pre>
<p>See Dot notation for details.</p>
<dl> 
<dt>cache</dt> 
<dd>The entire hash under this entry will be passed to Poet::Cache-&gt;<b>config()</b>. See Poet::Cache for examples. e.g.  <pre>   cache:
      defaults:
         expires_variance: 0.2
      storage:
         file:
            driver: File
            root_dir: ${root}/data/cache
         memcached:
            driver: Memcached
            servers: [&quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot;]
            compress_threshold: 4096
      namespace:
         /some/component:       { storage: file, expires_in: 5min }
         /some/other/component: { storage: memcached, expires_in: 1h }
         Some::Library:         { storage: memcached, expires_in: 10min }
    </pre> </dd> 
<dt>env.bin_dir, env.comps_dir, etc.</dt> 
<dd>These entries affect what is returned from &quot;$poet-&gt;bin_dir&quot;, &quot;$poet-&gt;bin_path&quot;, &quot;$poet-&gt;comps_dir&quot;, etc., and thus where various Poet resources are kept. See Poet::Environment. For example, to move data and logs into external directories outside the environment:  <pre>    env:
      data_dir: /some/external/data/dir
      logs_dir: /some/external/logs/dir
    </pre> </dd> 
<dt>log.defaults, log.category</dt> 
<dd>Specify the log level, output location, and layout string for logging, in the default case and for particular categories respectively. See Poet::Log for examples. e.g.  <pre>    log:
      defaults:
        level: info
        output: poet.log
        layout: &quot;%d{dd/MMM/yyyy:HH:mm:ss.SS} [%p] %c - %m - %F:%L - %P%n&quot;
      class:
        CHI:
          level: debug
          output: chi.log
          layout: &quot;%d{dd/MMM/yyyy:HH:mm:ss.SS} %m - %P%n&quot;
        MyApp::Foo:
          output: stdout
    </pre> </dd> 
<dt>log.log4perl_conf</dt> 
<dd>Bypass Poet's simplified logging configuration and specify a log4perl conf file directly. e.g.  <pre>    log:
      log4perl_conf: /path/to/log4perl.conf
    </pre> </dd> 
<dt>mason</dt> 
<dd>The hash under this entry will be treated as options that are passed to &quot;Mason-&gt;new&quot; for the main Mason instance, overriding any default options. See Poet::Mason. e.g.  <pre>    mason:
      static_source: 1
      static_source_touch_file: ${root}/data/purge.dat
    </pre> </dd> 
<dt>server.default_content_type</dt> 
<dd>Content type for requests that don't explicitly set one. Defaults to &quot;text/html&quot;.</dd> 
<dt>server.host</dt> 
<dd>The IP address to listen on.</dd> 
<dt>server.load_modules</dt> 
<dd>A list of modules to load on server startup, e.g.  <pre>    server.load_modules:
       - DBI
       - List::Util
       - MyApp::Foo
       - MyApp::Bar
    </pre> </dd> 
<dt>server.port</dt> 
<dd>The port to listen on.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
