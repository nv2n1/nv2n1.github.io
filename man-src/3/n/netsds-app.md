---
title: "NetSDS::App(3)"
name: "netsds-app"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-app/"
description: "NetSDS::App – common application superclass"
---

<p>NetSDS::App – common application superclass</p> <h2>SYNOPSIS</h2>
<pre><code>        #!/usr/bin/env perl
        
        use 5.8.0;
        use warnings;
        use strict;
        MyApp-&gt;run(
                conf_file =&gt; '/etc/NetSDS/myapp.conf', # default place for config search
                daemon =&gt; 1,      # run in daemon mode
                use_pidfile =&gt; 1, # write PID file to avoid double processing
                verbose =&gt; 0,     # no verbosity
        );
        1;
        # Application logic here
        package MyApp;
        use base 'NetSDS::App';
        # Startup hook
        sub start {
                my ($self) = @_;
                # Use configuration
                $self-&gt;{listen_port} = $self-&gt;conf-&gt;{listen_port};
                # Use logging subsystem
                $self-&gt;log("info", "Application successfully started with PID=".$self-&gt;pid);
        }
        # Main processing hook
        sub process {
                my ($self) = @_;
                print "Hello!";
                # Use verbose output
                $self-&gt;speak("Trying to be more verbose");
        }</code></pre><h2>DESCRIPTION</h2>
<p>&quot;NetSDS::App&quot; is a base class for NetSDS applications. It implements common functionality including the following:</p>

<pre>        * initialization
        * configuration file processing
        * command line parameters processing
        * application workflow
        * daemonization
        * PID file processing
        * logging
        * event detail records writing
        * default signal handling
</pre>
<p>New application should be inherited from &quot;NetSDS::App&quot; class directly or via child classes for more specific tasks like CGI, AGI, SMPP and other.</p>
<p>Common application workflow is described on this diagram:</p>

<pre>        App-&gt;run(%params)
           |
        initialize()
           |
           ----------
           |        |
        start()     |
           |        |
        process()   --- main_loop()
           |        |
        stop()      |
           |        |
           ----------
           |
        finalize()
</pre>
<p>When application is starting initialize() method is invoked first. It provides common start time functionality like CLI parameters processing, daemonization, reading configuration.</p>
<p>initialize() method may be overwritten in more specific frameworks to change default behaviour of some application types.</p>
<p>Then main_loop() method invoked to process main application logic. This method provides three redefinable hooks: start(), process() and stop(). Theese hooks should be overwritten to implement necessary logic.</p>
<ul> <li><b>start()</b> - start time hook</li> <li><b>process()</b> - process iteration hook</li> <li><b>stop()</b> - finish time hook</li>
</ul>
<p>Depending on &quot;infinite&quot; flag <b>main_loop()</b> may call <b>process()</b> hook in infinite loop or only once.</p>
<p>main_loop() workflow may be redefined in inherited framework to implement some other process flow logic.</p>
<p>On the last step finalize() method is invoked to make necessary finalization actions on framework level.</p> <h2>STARTUP PARAMETERS</h2>
<p>Application class may be provided with a number of parameters that allows to manage application behaviour. For example it may be a configuration file, daemonization mode or debugging flag.</p>
<p>Such parameters are passed to <b>run()</b> method as hash:</p>

<pre>        MyApp-&gt;run(
                has_conf =&gt; 1,
                conf_file =&gt; '/etc/sample/file.conf',
                daemon =&gt; 1,
                use_pidfile =&gt; 1,
        );
</pre>
<ul> <li><b>has_conf</b> - 1 if configuration file is required (default: yes) <p>Mostly our applications requires configuration files but some of them doesn't require any configuration (e.g. small utilities, etc). Set &quot;has_conf&quot; parameter to 0 to avoid search of configuration file.</p> </li> <li><b>conf_file</b> - default path to configuration file (default: autodetect) <p>This parameter allows to set explicitly path to configuration file. By default it's determined from application name and is looking like &quot;/etc/NetSDS/{name}.conf&quot;</p> </li> <li><b>name</b> - application name (default: autodetect) <p>This name is used for config and PID file names, logging. By default it's automatically detected by executable script name.</p> </li> <li><b>debug</b> - 1 for debugging flag (default: no)</li> <li><b>daemon</b> - 1 for daemon mode (default: no)</li> <li><b>verbose</b> - 1 for verbose mode (default: no)</li> <li><b>use_pidfile</b> - 1 to use PID files (default: no)</li> <li><b>pid_dir</b> - path to PID files catalog (default: '/var/run/NetSDS')</li> <li><b>auto_features</b> - 1 for auto features inclusion (default: no) <p>This parameter should be set to 1 if you plan to use automatically plugged application features. Read &quot;PLUGGABLE APPLICATION FEATURES&quot; section below.</p> </li> <li><b>infinite</b> - 1 for inifinite loop (default: yes)</li> <li><b>edr_file</b> - EDR (event detail records) file name (default: undef)</li>
</ul> <h2>COMMAND LINE PARAMETERS</h2>
<p>Command line parameters may be passed to NetSDS application to override defaults.</p>
<ul> <li><b>--conf</b> - path to config file</li> <li><b>--[no]debug</b> - set debug mode</li> <li><b>--[no]daemon</b> - set daemon/foreground mode</li> <li><b>--[no]verbose</b> - set verbosity mode</li> <li><b>--name</b> - set application name</li>
</ul>
<p>These CLI options overrides &quot;conf_file&quot;, &quot;debug&quot;, &quot;daemon&quot;, &quot;verbose&quot; and &quot;name&quot; default parameters that are passed in <b>run()</b> method.</p>
<p>Examples:</p>

<pre>        # Debugging in foreground mode
        ./application --config=/etc/myapp.conf --nodaemon --debug
        # Set application name explicitly
        ./application --name=myapp
</pre> <h2>CLASS API</h2>
<dl> 
<dt><b>new([%params])</b> - class constructor</dt> 
<dd>Constructor is usually invoked from run() class method. It creates application object and set its initial properties from oarameters passed as hash. <p>Standard parameters are:</p>  <pre>        * name - application name
        * debug - set to 1 for debugging
        * daemon - set to 1 for daemonization
        * verbose - set to 1 for more verbosity
        * use_pidfile - set to 1 for PID files processing
        * pid_dir - path to PID files catalog
        * conf_file - path to configuration file
        * has_conf - set to 1 if configuration file is necessary
        * auto_features - set to 1 for auto features inclusion
        * infinite - set to 1 for inifinite loop
    </pre> </dd> 
<dt><b>run(%parameters)</b> - application launcher</dt> 
<dd>This method calls class constructor and then switch to main_loop() method. <p>All method parameters are transparently passed to application constructor.</p>  <pre>        #!/usr/bin/env perl
        
        use 5.8.0;
        use warnings;
        use strict;
        MyApp-&gt;run(
                conf_file =&gt; '/etc/myapp.conf',
                daemon =&gt; 1,
                use_pidfile =&gt; 1,
        );
        1;
        # **********************************
        # Logic of application
        package MyApp;
        use base 'NetSDS::App';
        1;
    </pre> </dd> 
<dt><b>name([$name])</b> - application name</dt> 
<dd>This method is an accessor to application name allowing to retrieve this or set new one.  <pre>        print &quot;My name is &quot; . $self-&gt;name;
    </pre> </dd> 
<dt><b>pid()</b> - PID of application process</dt> 
<dd>Read only access to process identifier (PID).  <pre>        print &quot;My PID is &quot; . $self-&gt;pid;
    </pre> </dd> 
<dt><b>debug()</b> - debugging flag</dt> 
<dd>This method provides an accessor to debugging flag. If application called with --debug option it will return TRUE value.  <pre>        if ($self-&gt;debug) {
                print &quot;Debug info: &quot; . $debug_data;
        }
    </pre> </dd> 
<dt><b>verbose()</b> - verbosity flag</dt> 
<dd>This method provides an accessor to verbosity flag. <p>It may be used to increase application verbosity level if necessary.</p>  <pre>        if ($self-&gt;verbose) {
                print &quot;I'm working!&quot;;
        };
    </pre> <p>NOTE: This flag is is for normal operations. If you need implement debug output or other development/testing functionality - use <b>debug()</b> instead.</p> </dd> 
<dt><b>logger()</b> - accessor to logger</dt> 
<dd>This method is accessor to logger (object of NetSDS::Logger class). <p>NOTE: There is no need to use this method directly in application. See log() method description to understand logging features.</p> </dd> 
<dt><b>conf()</b> - accessor to configuration</dt> 
<dd>This method is accessor to application configuration represented as hash reference returned by NetSDS::Conf module. <p>Configuration sample:</p>  <pre>        ------------------------
        content_dir /var/lib/content
        &lt;kannel&gt;
                send_url http://127.0.0.1:13013/
                login netsds
                passwd topsecret
        &lt;/kannel&gt;
        ------------------------
    </pre> <p>Code sample:</p>  <pre>        # Retrieve configuration
        my $content_dir = $self-&gt;conf-&gt;{content_dir};
        my $kannel_url = $self-&gt;conf-&gt;{kannel}-&gt;{send_url};
    </pre> </dd> 
<dt><b>use_pidfile(BOOL)</b> - PID file checking flag</dt> 
<dd>Paramters: TRUE if PID file checking required</dd> 
<dt><b>pid_dir([$directory])</b> - PID files storage</dt> 
<dd>Paramters: directory name  <pre>        $app-&gt;pid_dir(&quot;/var/run&quot;);
    </pre> </dd> 
<dt><b>daemon(BOOL)</b> - daemonization flag</dt> 
<dd>Paramters: TRUE if application should be a daemon  <pre>        if ($self-&gt;daemon()) {
                $self-&gt;log(&quot;info&quot;, &quot;Yeah! I'm daemon!&quot;);
        };
    </pre> </dd> 
<dt><b>auto_features()</b> - auto features flag</dt> 
<dd>Automatic features inclusion allowed if TRUE.</dd> 
<dt><b>infinite([$bool])</b> - is application in infinite loop</dt> 
<dd>Example:  <pre>        # Switch to infinite loop mode
        $app-&gt;infinite(1);
    </pre> </dd> 
<dt><b>edr_file([$file_name])</b> - accessor to EDR file name</dt> 
<dd>Paramters: EDR file path</dd> 
<dt><b>initialize()</b></dt> 
<dd>Common application initialization: <p>1. Reading config if necessary.</p> <p>2. Daemonize application.</p> <p>3. Check PID file for already running application instances.</p> <p>4. Start logger.</p> <p>5. Prepare default signal handlers.</p> </dd> 
<dt><b>use_auto_features()</b> - add features to application</dt> 
<dd>This method implements automatic features inclusion by application configuration file (see &quot;feature&quot; sections).</dd> 
<dt><b>add_feature($name, </b><b>$class</b><b>, </b><b>$config</b><b>, </b><b>%params</b><b>)</b> - add feature</dt> 
<dd>Paramters: feature name, class name, parameters (optional) <p>Returns: feature object</p>  <pre>        $self-&gt;add_feature('kannel','NetSDS::Feature::Kannel', $self-&gt;conf-&gt;{feature}-&gt;{kannel});
        $self-&gt;kannel-&gt;send(.....);
    </pre> </dd> 
<dt><b>finalize()</b> - switch to finalization stage</dt> 
<dd>This method called if we need to finish application.</dd> 
<dt><b>start()</b> - user defined initialization hook</dt> 
<dd>Abstract method for postinitialization procedures execution. <p>Arguments and return defined in inherited classes. This method should be overwritten in exact application.</p> <p>Remember that <b>start()</b> methhod is invoked after <b>initialize()</b></p> </dd> 
<dt><b>process()</b> - main loop iteration hook</dt> 
<dd>Abstract method for main loop iteration procedures execution. <p>Arguments and return defined in inherited classes.</p> <p>This method should be overwritten in exact application.</p> </dd> 
<dt><b>stop()</b> - post processing hook</dt> 
<dd>This method should be rewritten in target class to contain real post processing routines.</dd> 
<dt><b>main_loop()</b> - main loop algorithm</dt> 
<dd>This method provide default main loop alghorythm implementation and may be rewritten for alternative logic.</dd>
</dl> <h2>LOGGING AND ERROR HANDLING</h2>
<dl> 
<dt><b>log($level, </b><b>$message</b><b>)</b> - write message to log</dt> 
<dd>This method provides ablity to write log messages to syslog. <p>Example:</p>  <pre>        $self-&gt;log(&quot;info&quot;, &quot;New message arrived with id=$msg_id&quot;);
    </pre> </dd> 
<dt><b>error($message)</b> - return error with logging</dt> 
<dd>This method extends inherited method functionality with automatically logging this message to syslog. <p>Example:</p>  <pre>        if (!$dbh-&gt;ping) {
                return $self-&gt;error(&quot;We have problem with DBMS&quot;);
        }
    </pre> </dd> 
<dt><b>speak(@strs)</b> - verbose output</dt> 
<dd>Paramters: list of strings to be written as verbose output <p>This method implements verbose output to STDOUT.</p>  <pre>        $self-&gt;speak(&quot;Do something&quot;);
    </pre> </dd> 
<dt><b>edr($record [,$record..])</b> - write EDR</dt> 
<dd>Paramters: list of EDR records to write  <pre>        $app-&gt;edr({
                event =&gt; &quot;call&quot;,
                status =&gt; &quot;rejected&quot;,
        });
    </pre> </dd> 
<dt><b>config_file($file_name)</b> - determine full configuration file name</dt> 

</dl> <h2>PLUGGABLE APPLICATION FEAUTURES</h2>
<p>To add more flexibility to application development &quot;NetSDS::App&quot; framework allows to add pluggable features. Application feature is a class dynamically loaded into application using configuration file parameters.</p>
<p>To use application features developer should do the following:</p>
<p>* set auto_features <b>run()</b> parameter</p>
<p>* create &quot;feature&quot; sections in application as described</p>
<p>* create feature classes inherited from NetSDS::Feature</p> <h2>EXAMPLES</h2>
<p>See samples/app.pl</p> <h2>BUGS</h2>
<p>This module is a one bug itself :-)</p> <h2>SEE ALSO</h2>
<p>NetSDS, NetSDS::Class::Abstract, NetSDS::Logger</p> <h2>TODO</h2>
<p>Fix and cleanup!</p> <h2>AUTHOR</h2>
<p>Valentyn Solomko &lt;val@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2008-2009 Net Style Ltd.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
