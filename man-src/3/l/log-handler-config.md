---
title: "Log::Handler::Config(3)"
name: "log-handler-config"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-config/"
description: "Log::Handler::Config – The main config loader."
---

<p>Log::Handler::Config – The main config loader.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    # Config::General
    $log-&gt;config(config =&gt; 'file.conf');
    # Config::Properties
    $log-&gt;config(config =&gt; 'file.props');
    # YAML
    $log-&gt;config(config =&gt; 'file.yaml');</code></pre><p>Or</p><pre><code>    use Log::Handler;
    my $log = Log::Handler-&gt;new();
    $log-&gt;config(
        config =&gt; 'file.conf'
        plugin =&gt; 'YAML',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module makes it possible to load the configuration from a file. The configuration type is determined by the file extension. It's also possible to mix file extensions with another configuration types.</p> <h2>PLUGINS</h2>
<pre>    Plugin name             File extensions
    ------------------------------------------
    Config::General         cfg, conf 
    Config::Properties      props, jcfg, jconf
    YAML                    yml, yaml
</pre>
<p>If the extension is not defined then &quot;Config::General&quot; is used by default.</p> <h2>METHODS</h2> <h3><b>config()</b></h3>
<p>With this method it's possible to load the configuration for your outputs.</p>
<p>The following options are valid:</p>
<dl> 
<dt><b>config</b></dt> 
<dd>With this option you can pass a file name or the configuration as a hash reference.  <pre>    $log-&gt;config(config =&gt; 'file.conf');
    # or
    $log-&gt;config(config =&gt; \%config);
    </pre> </dd> 
<dt><b>plugin</b></dt> 
<dd>With this option it's possible to say which plugin you want to use. Maybe you want to use the file extension &quot;conf&quot; with &quot;YAML&quot;, which is reserved for the plugin &quot;Config::General&quot;. <p>Examples:</p>  <pre>    # this would use Config::General
    $log-&gt;config(
        config =&gt; 'file.conf'
    );
    # this would force .conf with YAML
    $log-&gt;config(
        config =&gt; 'file.conf',
        plugin =&gt; 'YAML'
    );
    </pre> </dd> 
<dt><b>section</b></dt> 
<dd>If you want to write the configuration into a global configuration file then you can create a own section for the logger:  <pre>    &lt;logger&gt;
        &lt;file&gt;
            filename = file.log
            minlevel = emerg
            maxlevel = warning
        &lt;/file&gt;
        &lt;screen&gt;
            minlevel = emerg
            maxlevel = debug
        &lt;/screen&gt;
    &lt;/logger&gt;
    &lt;another_script_config&gt;
        foo = bar
        bar = baz
        baz = foo
    &lt;/another_script_config&gt;
    </pre> <p>Now your configuration is placed in the &quot;logger&quot; section. You can load this section with</p>  <pre>    $log-&gt;config(
        config  =&gt; 'file.conf',
        section =&gt; 'logger',
    );
    # or if you load the configuration yourself to %config
    $log-&gt;config(
        config  =&gt; \%config,
        section =&gt; 'logger',
    );
    # or just
    $log-&gt;config( config =&gt; $config{logger} );
    </pre> </dd>
</dl> <h2>PLUGINS</h2>
<pre>    Config::General     -  inspired by the well known apache config format
    Config::Properties  -  Java-style property files
    YAML                -  optimized for human readability
</pre> <h2>EXAMPLES</h2> <h3>Config structures</h3>
<p>A very simple configuration looks like:</p>

<pre>    $log-&gt;config(config =&gt; {
        file =&gt; {
            alias    =&gt; 'file1',
            filename =&gt; 'file1.log',
            maxlevel =&gt; 'info',
            minlevel =&gt; 'warn',
        },
        screen =&gt; {
            alias    =&gt; 'screen1',
            maxlevel =&gt; 'debug',
            minlevel =&gt; 'emerg',
        }
    });
</pre>
<p>Now, if you want to add another file-output then you can pass the outputs with a array reference:</p>

<pre>    $log-&gt;config(config =&gt; {
        file =&gt; [
            {
                alias    =&gt; 'file1,
                filename =&gt; 'file1.log',
                maxlevel =&gt; 'info',
                minlevel =&gt; 'warn',
            },
            {
                alias    =&gt; 'file2',
                filename =&gt; 'file2.log',
                maxlevel =&gt; 'error',
                minlevel =&gt; 'emergency',
            }
        ],
        screen =&gt; {
            alias    =&gt; 'screen1',
            maxlevel =&gt; 'debug',
            minlevel =&gt; 'emerg',
        },
    });
</pre>
<p>It's also possible to pass the outputs as a hash reference. The hash keys &quot;file1&quot; and &quot;file2&quot; will be used as aliases.</p>

<pre>    $log-&gt;config(config =&gt; {
        file =&gt; {
            file1 =&gt; {
                filename =&gt; 'file1.log',
                maxlevel =&gt; 'info',
                minlevel =&gt; 'warn',
            },
            file2 =&gt; {
                filename =&gt; 'file2.log',
                maxlevel =&gt; 'error',
                minlevel =&gt; 'emergency',
            }
        },
        screen =&gt; {
            alias    =&gt; 'screen1',
            maxlevel =&gt; 'debug',
            minlevel =&gt; 'emerg',
        },
    });
</pre>
<p>If you pass the configuration with the alias as a hash key then it's also possible to pass a section called &quot;default&quot;. The options from this section will be used as defaults.</p>

<pre>    $log-&gt;config(config =&gt; {
        file =&gt; {
            default =&gt; { # defaults for all file-outputs
                mode    =&gt; 'append',
            },
            file1 =&gt; {
                filename =&gt; 'file1.log',
                maxlevel =&gt; 'info',
                minlevel =&gt; 'warn',
            },
            file2 =&gt; {
                filename =&gt; 'file2.log',
                maxlevel =&gt; 'error',
                minlevel =&gt; 'emergency',
            }
        },
        screen =&gt; {
            alias    =&gt; 'screen1',
            maxlevel =&gt; 'debug',
            minlevel =&gt; 'emerg',
        },
    });
</pre> <h3>Examples for the config plugins</h3>
<p><i>Config::General</i></p>

<pre>    &lt;file&gt;
        alias = file1
        fileopen = 1
        reopen = 1
        permissions = 0640
        maxlevel = info
        minlevel = warn
        mode = append
        timeformat = %b %d %H:%M:%S
        debug_mode = 2
        filename = example.log
        message_layout = '%T %H[%P] [%L] %S: %m'
    &lt;/file&gt;
</pre>
<p>Or</p>

<pre>    &lt;file&gt;
        &lt;file1&gt;
            fileopen = 1
            reopen = 1
            permissions = 0640
            maxlevel = info
            minlevel = warn
            mode = append
            timeformat = %b %d %H:%M:%S
            debug_mode = 2
            filename = example.log
            message_layout = '%T %H[%P] [%L] %S: %m'
        &lt;/file1&gt;
    &lt;/file&gt;
</pre>
<p><i>YAML</i></p>

<pre>    ---
    file:
      alias: file1
      debug_mode: 2
      filename: example.log
      fileopen: 1
      maxlevel: info
      minlevel: warn
      mode: append
      permissions: 0640
      message_layout: '%T %H[%P] [%L] %S: %m'
      reopen: 1
      timeformat: '%b %d %H:%M:%S'
</pre>
<p>Or</p>

<pre>    ---
    file:
      file1:
        debug_mode: 2
        filename: example.log
        fileopen: 1
        maxlevel: info
        minlevel: warn
        mode: append
        permissions: 0640
        message_layout: '%T %H[%P] [%L] %S: %m'
        reopen: 1
        timeformat: '%b %d %H:%M:%S'
</pre>
<p><i>Config::Properties</i></p>

<pre>    file.alias = file1
    file.reopen = 1
    file.fileopen = 1
    file.maxlevel = info
    file.minlevel = warn
    file.permissions = 0640
    file.mode = append
    file.timeformat = %b %d %H:%M:%S
    file.debug_mode = 2
    file.filename = example.log
    file.message_layout = '%T %H[%P] [%L] %S: %m'
</pre>
<p>Or</p>

<pre>    file.file1.alias = file1
    file.file1.reopen = 1
    file.file1.fileopen = 1
    file.file1.maxlevel = info
    file.file1.minlevel = warn
    file.file1.permissions = 0640
    file.file1.mode = append
    file.file1.timeformat = %b %d %H:%M:%S
    file.file1.debug_mode = 2
    file.file1.filename = example.log
    file.file1.message_layout = '%T %H[%P] [%L] %S: %m'
</pre> <h2>PREREQUISITES</h2>
<pre>    Carp
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
