---
title: "puppet-apply(8)"
name: "puppet-apply"
section: "8"
letter: "p"
url: "/docs/linux/man/8-puppet-apply/"
description: "puppet-apply – Apply Puppet manifests locally"
---

<p><b>puppet-apply</b> - Apply Puppet manifests locally</p> <h2>SYNOPSIS</h2>
<pre><code>Applies a standalone Puppet manifest to the local system.</code></pre><h2>USAGE</h2>
<p>puppet apply [-h|--help] [-V|--version] [-d|--debug] [-v|--verbose] [-e|--execute] [--detailed-exitcodes] [-L|--loadclasses] [-l|--logdest syslog|eventlog|<i>ABS FILEPATH</i>|console] [--noop] [--catalog <i>catalog</i>] [--write-catalog-summary] <i>file</i></p> <h2>DESCRIPTION</h2>
<p>This is the standalone puppet execution tool; use it to apply individual manifests.</p>
<p>When provided with a modulepath, via command line or config file, puppet apply can effectively mimic the catalog that would be served by puppet master with access to the same modules, although there are some subtle differences. When combined with scheduling and an automated system for pushing manifests, this can be used to implement a serverless Puppet site.</p>
<p>Most users should use 'puppet agent' and 'puppet master' for site-wide manifests.</p> <h2>OPTIONS</h2>
<p>Any setting that's valid in the configuration file is a valid long argument for puppet apply. For example, 'tags' is a valid setting, so you can specify '--tags <i>class</i>,<i>tag</i>' as an argument.</p>
<p>See the configuration file documentation at https://puppet.com/docs/puppet/latest/configuration.html for the full list of acceptable parameters. You can generate a commented list of all configuration options by running puppet with '--genconfig'.</p>
<ul> <li>--debug: Enable full debugging.</li> <li>--detailed-exitcodes: Provide extra information about the run via exit codes. If enabled, 'puppet apply' will use the following exit codes:</li>
</ul>
<dl> 
 
<dd>0: The run succeeded with no changes or failures; the system was already in the desired state.</dd> 
 
<dd>1: The run failed.</dd> 
 
<dd>2: The run succeeded, and some resources were changed.</dd> 
 
<dd>4: The run succeeded, and some resources failed.</dd> 
 
<dd>6: The run succeeded, and included both changes and failures.</dd>
</dl>
<ul> <li>--help: Print this help message</li> <li>--loadclasses: Load any stored classes. 'puppet agent' caches configured classes (usually at /etc/puppetlabs/puppet/classes.txt), and setting this option causes all of those classes to be set in your puppet manifest.</li> <li>--logdest: Where to send log messages. Choose between 'syslog' (the POSIX syslog service), 'eventlog' (the Windows Event Log), 'console', or the path to a log file. Defaults to 'console'. Multiple destinations can be set using a comma separated list (eg: <b>/path/file1,console,/path/file2</b>)&quot;</li>
</ul>
<dl> 
 
<dd>A path ending with '.json' will receive structured output in JSON format. The log file will not have an ending ']' automatically written to it due to the appending nature of logging. It must be appended manually to make the content valid JSON.</dd> 
 
<dd>A path ending with '.jsonl' will receive structured output in JSON Lines format.</dd>
</dl>
<ul> <li>--noop: Use 'noop' mode where Puppet runs in a no-op or dry-run mode. This is useful for seeing what changes Puppet will make without actually executing the changes.</li> <li>--execute: Execute a specific piece of Puppet code</li> <li>--test: Enable the most common options used for testing. These are 'verbose', 'detailed-exitcodes' and 'show_diff'.</li> <li>--verbose: Print extra information.</li> <li>--catalog: Apply a JSON catalog (such as one generated with 'puppet master --compile'). You can either specify a JSON file or pipe in JSON from standard input.</li> <li>--write-catalog-summary After compiling the catalog saves the resource list and classes list to the node in the state directory named classes.txt and resources.txt</li>
</ul>
<dl> 
 

</dl> <h2>EXAMPLE</h2>
<pre>$ puppet apply -e 'notify { &quot;hello world&quot;: }'
$ puppet apply -l /tmp/manifest.log manifest.pp
$ puppet apply --modulepath=/root/dev/modules -e &quot;include ntpd::server&quot;
$ puppet apply --catalog catalog.json</pre> <h2>AUTHOR</h2>
<p>Luke Kanies</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011 Puppet Inc., LLC Licensed under the Apache 2.0 License</p>
