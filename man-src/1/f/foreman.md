---
title: "foreman(1)"
name: "foreman"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foreman/"
description: "foreman – manage Procfile-based applications"
---

<p><b>foreman</b> - manage Procfile-based applications</p> <h2>SYNOPSIS</h2>
<pre><code>foreman start [process]
foreman run &lt;command&gt;
foreman export &lt;format&gt; [location]</code></pre><h2>DESCRIPTION</h2>
<p>Foreman is a manager for Procfile-based applications. Its aim is to abstract away the details of the Procfile format, and allow you to either run your application directly or export it to some other process management format.</p> <h2>RUNNING</h2>
<p><b>foreman start</b> is used to run your application directly from the command line.</p>
<p>If no additional parameters are passed, foreman will run one instance of each type of process defined in your Procfile.</p>
<p>If a parameter is passed, foreman will run one instance of the specified application type.</p>
<p>The following options control how the application is run:</p>
<dl> 
<dt><b>-m</b>, <b>--formation</b></dt> 
<dd>Specify the number of each process type to run. The value passed in should be in the format <b>process=num,process=num</b></dd> 
<dt><b>-e</b>, <b>--env</b></dt> 
<dd>Specify one or more .env files to load</dd> 
<dt><b>-f</b>, <b>--procfile</b></dt> 
<dd>Specify an alternate Procfile to load, implies <b>-d</b> at the Procfile root.</dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>Specify which port to use as the base for this application. Should be a multiple of 1000.</dd> 
<dt><b>-t</b>, <b>--timeout</b></dt> 
<dd>Specify the amount of time (in seconds) processes have to shutdown gracefully before receiving a SIGKILL, defaults to 5.</dd>
</dl>
<p><b>foreman run</b> is used to run one-off commands using the same environment as your defined processes.</p> <h2>EXPORTING</h2>
<p><b>foreman export</b> is used to export your application to another process management format.</p>
<p>A location to export can be passed as an argument. This argument may be either required or optional depending on the export format.</p>
<p>The following options control how the application is run:</p>
<dl> 
<dt><b>-a</b>, <b>--app</b></dt> 
<dd>Use this name rather than the application's root directory name as the name of the application when exporting.</dd> 
<dt><b>-m</b>, <b>--formation</b></dt> 
<dd>Specify the number of each process type to run. The value passed in should be in the format <b>process=num,process=num</b></dd> 
<dt><b>-l</b>, <b>--log</b></dt> 
<dd>Specify the directory to place process logs in.</dd> 
<dt><b>-p</b>, <b>--port</b></dt> 
<dd>Specify which port to use as the base for this application. Should be a multiple of 1000.</dd> 
<dt><b>-t</b>, <b>--template</b></dt> 
<dd>Specify an alternate template to use for creating export files. See <i>https://github.com/ddollar/foreman/tree/master/data/export</i> for examples.</dd> 
<dt><b>-u</b>, <b>--user</b></dt> 
<dd>Specify the user the application should be run as. Defaults to the app name</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<p>These options control all modes of foreman's operation.</p>
<dl> 
<dt><b>-d</b>, <b>--root</b></dt> 
<dd>Specify an alternate application root. This defaults to the directory containing the Procfile.</dd> 
<dt><b>-e</b>, <b>--env</b></dt> 
<dd>Specify an alternate environment file. You can specify more than one file by using: <b>--env file1,file2</b>.</dd> 
<dt><b>-f</b>, <b>--procfile</b></dt> 
<dd>Specify an alternate location for the application's Procfile. This file's containing directory will be assumed to be the root directory of the application.</dd>
</dl> <h2>EXPORT FORMATS</h2>
<p>foreman currently supports the following output formats:</p>
<ul> <li>bluepill</li> <li>inittab</li> <li>launchd</li> <li>runit</li> <li>supervisord</li> <li>systemd</li> <li>upstart</li>
</ul>
<dl> 
 

</dl> <h2>INITTAB EXPORT</h2>
<p>Will export a chunk of inittab-compatible configuration:</p>
<dl> 
 
<dd> <pre># ----- foreman example processes -----
EX01:4:respawn:/bin/su - example -c 'PORT=5000 bundle exec thin start &gt;&gt; /var/log/web-1.log 2&gt;&amp;1'
EX02:4:respawn:/bin/su - example -c 'PORT=5100 bundle exec rake jobs:work &gt;&gt; /var/log/job-1.log 2&gt;&amp;1'
# ----- end foreman example processes -----</pre> </dd> 
 

</dl> <h2>SYSTEMD EXPORT</h2>
<p>Will create a series of systemd scripts in the location you specify. Scripts will be structured to make the following commands valid:</p>
<p><b>systemctl start appname.target</b></p>
<p><b>systemctl stop appname-processname.target</b></p>
<p><b>systemctl restart appname-processname-3.service</b></p> <h2>UPSTART EXPORT</h2>
<p>Will create a series of upstart scripts in the location you specify. Scripts will be structured to make the following commands valid:</p>
<p><b>start appname</b></p>
<p><b>stop appname-processname</b></p>
<p><b>restart appname-processname-3</b></p> <h2>PROCFILE</h2>
<p>A Procfile should contain both a name for the process and the command used to run it.</p>
<dl> 
 
<dd> <pre>web: bundle exec thin start
job: bundle exec rake jobs:work</pre> </dd> 
 

</dl>
<p>A process name may contain letters, numbers and the underscore character. You can validate your Procfile format using the <b>check</b> command:</p>
<dl> 
 
<dd> <pre>$ foreman check</pre> </dd> 
 

</dl>
<p>The special environment variables <b>$PORT</b> and <b>$PS</b> are available within the Procfile. <b>$PORT</b> is the port selected for that process. <b>$PS</b> is the name of the process for the line.</p>
<p>The <b>$PORT</b> value starts as the base port as specified by <b>-p</b>, then increments by 100 for each new process line. Multiple instances of the same process are assigned <b>$PORT</b> values that increment by 1.</p> <h2>ENVIRONMENT</h2>
<p>If a <b>.env</b> file exists in the current directory, the default environment will be read from it. This file should contain key/value pairs, separated by <b>=</b>, with one key/value pair per line.</p>
<dl> 
 
<dd> <pre>FOO=bar
BAZ=qux</pre> </dd> 
 

</dl> <h2>DEFAULT OPTIONS</h2>
<p>If a <b>.foreman</b> file exists in the current directory, default options will be read from it. This file should be in YAML format with the long option name as keys. Example:</p>
<dl> 
 
<dd> <pre>formation: alpha=0,bravo=1
port: 15000</pre> </dd> 
 

</dl> <h2>EXAMPLES</h2>
<p>Start one instance of each process type, interleave the output on stdout:</p>
<dl> 
 
<dd> <pre>$ foreman start</pre> </dd> 
 

</dl>
<p>Export the application in upstart format:</p>
<dl> 
 
<dd> <pre>$ foreman export upstart /etc/init</pre> </dd> 
 

</dl>
<p>Run one process type from the application defined in a specific Procfile:</p>
<dl> 
 
<dd> <pre>$ foreman start alpha -f ~/myapp/Procfile</pre> </dd> 
 

</dl>
<p>Start all processes except the one named worker:</p>
<dl> 
 
<dd> <pre>$ foreman start -m all=1,worker=0</pre> </dd> 
 

</dl> <h2>COPYRIGHT</h2>
<p>Foreman is Copyright (C) 2010 David Dollar <i>http://daviddollar.org</i></p>
