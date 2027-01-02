---
title: "chake(1)"
name: "chake"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chake/"
description: "chake – serverless configuration management tool"
---

<p><b>chake</b> - serverless configuration management tool</p> <h2>SYNOPSIS</h2>
<p>chake init</p><p>chake [rake arguments]</p><h2>DESCRIPTION</h2>
<p>chake is a tool that helps you manage multiple hosts without the need for a central server. Configuration is managed in a local directory, which should (but doesn't need to) be under version control with <b><a href="/docs/linux/man/1-git/">git</a>(1)</b> or any other version control system.</p>
<p>Configuration is deployed to managed hosts remotely, either by invoking a configuration management tool that will connect to them, or by first uploading the necessary configuration and them remotely running a tool on the hosts.</p> <h2>SUPPORTED CONFIGURATION MANAGERS.</h2>
<p>chake supports the following configuration management tools:</p>
<ul> <li><b>itamae</b>: configuration is applied by running the itamae command line tool on the management host; no configuration needs to be uploaded to the managed hosts. See chake-itamae(7) for details.</li> <li><b>shell</b>: the local repository is copied to the host, and the shell commands specified in the node configuration is executed from the directory where that copy is. See chake-shell(7) for details.</li> <li><b>chef</b>: the local repository is copied to the host, and <b>chef-solo</b> is executed remotely on the managed host. See chake-chef(7) for details.</li>
</ul>
<dl> 
 

</dl>
<p>Beyond applying configuration management recipes on the hosts, chake also provides useful tools to manage multiple hosts, such as listing nodes, running commands against all of them simultaneously, logging in to interactive shells, and others.</p> <h2>CREATING THE REPOSITORY</h2>
<pre>$ chake init[:configmanager]</pre>
<p>This will create an initial directory structure. Some of the files are specific to your your chosen <b>configmanager</b>, which can be one of [SUPPORTED CONFIGURATION MANAGERS]. The following files, though, will be common to any usage of chake:</p>
<ul> <li><b>nodes.yaml</b>: where you will list the hosts you will be managing, and what recipes to apply to each of them.</li> <li><b>nodes.d</b>: a directory with multiple files in the same format as nodes.yaml. All files matching <b>*.yaml</b> in it will be added to the list of nodes.</li> <li><b>Rakefile</b>: Contains just the <b>require 'chake'</b> line. You can augment it with other tasks specific to your intrastructure.</li>
</ul>
<dl> 
 

</dl>
<p>If you omit <i>configmanager</i>, <b>itamae</b> will be used by default.</p>
<p>After the repository is created, you can call either <b>chake</b> or <b>rake</b>, as they are completely equivalent.</p> <h2>MANAGING NODES</h2>
<p>Just after you created your repository, the contents of <b>nodes.yaml</b> is the following:</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  itamae:
    - roles/basic.rb</pre> </dd> 
 

</dl>
<p>The exact contents depends on the chosen configuration management tool.</p>
<p>You can list your hosts with <b>rake nodes</b>:</p>
<dl> 
 
<dd> <pre>$ rake nodes
host1.mycompany.com                      ssh</pre> </dd> 
 

</dl>
<p>To add more nodes, just append to <b>nodes.yaml</b>:</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  itamae:
    - roles/basic.rb
host2.mycompany.com:
  itamae:
    - roles/basic.rb</pre> </dd> 
 

</dl>
<p>And chake now knows about your new node:</p>
<dl> 
 
<dd> <pre>$ rake nodes
host1.mycompany.com                      ssh
host2.mycompany.com                      ssh</pre> </dd> 
 

</dl> <h2>PREPARINGS NODES TO BE MANAGED</h2>
<p>Nodes have very few initial requirements to be managed with <b>chake</b>:</p>
<ul> <li>The node must be accessible via SSH.</li> <li>The user you connect to the node must either be <b>root</b>, or be allowed to run <b>sudo</b> (in which case <b>sudo</b> must be installed).</li>
</ul>
<dl> 
 

</dl>
<p><b>A note on password prompts:</b> every time chake calls ssh on a node, you may be required to type in your password; every time chake calls sudo on the node, you may be require to type in your password. For managing one or two nodes this is probably fine, but for larger numbers of nodes it is not practical. To avoid password prompts, you can:</p>
<ul> <li>Configure SSH key-based authentication. This is more secure than using passwords. While you are at it, you also probably want disable password authentication completely, and only allow key-based authentication</li> <li>Configure passwordless <b>sudo</b> access for the user you use to connect to your nodes.</li>
</ul>
<dl> 
 

</dl> <h2>CHECKING CONNECTIVITY AND INITIAL HOST SETUP</h2>
<p>To check whether hosts are correctly configured, you can use the <b>check</b> task:</p>
<dl> 
 
<dd> <pre>$ rake check</pre> </dd> 
 

</dl>
<p>That will run the the <b>true</b> command as root on each host (using sudo is necessary). If that pass without you having to type any passwords, it means that:</p>
<ul> <li>you have SSH access to each host; and</li> <li>the user you are connecting as is root or has password-less sudo correctly setup.</li>
</ul>
<dl> 
 

</dl> <h2>APPLYING CONFIGURATION</h2>
<p>Note that by default all tasks that apply to all hosts will run in parallel, using rake's support for multitasks. If for some reason you need to prevent that, you can pass <b>-j1</b> (or --jobs=1<b>) in the rake invocation. Note that by default rake will only run N+4 tasks in parallel, where N is the number of cores on the machine you are running it. If you have more than N+4 hosts and want all of them to be handled in parallel, you might want to pass</b>-j<b>(or</b>--jobs`), without any number, as the last argument; with that rake will have no limit on the number of tasks to perform in parallel.</p>
<p>To apply the configuration to all nodes, run</p>
<dl> 
 
<dd> <pre>$ rake converge</pre> </dd> 
 

</dl>
<p>To apply the configuration to a single node, run</p>
<dl> 
 
<dd> <pre>$ rake converge:$NODE</pre> </dd> 
 

</dl>
<p>To preview the changes that would have been made when <b>converge</b> is run, you can issue the <b>preview</b> command:</p>
<dl> 
 
<dd> <pre>$ rake preview</pre> </dd> 
 

</dl>
<p>To preview the changes that would have been done to a single node, run:</p>
<dl> 
 
<dd> <pre>$ rake preview:$NODE</pre> </dd> 
 

</dl>
<p>To apply a single recipe on all nodes, run</p>
<dl> 
 
<dd> <pre>$ rake apply[myrecipe]</pre> </dd> 
 

</dl>
<p>What <b>recipe</b> is depends on the configuration manager.</p>
<p>To apply a single recipe on a specific node, run</p>
<dl> 
 
<dd> <pre>$ rake apply:$NODE[myrecipe]</pre> </dd> 
 

</dl>
<p>If you don't inform a recipe in the command line, you will be prompted for one.</p>
<p>To run a shell command on all nodes, run</p>
<dl> 
 
<dd> <pre>$ rake run The above will prompt you for a command, then execute it on all nodes.</pre> </dd> 
 

</dl>
<p>To pass the command to run in the command line, use the following syntax:</p>
<dl> 
 
<dd> <pre>$ rake run[command]</pre> </dd> 
 

</dl>
<p>If the <b>command</b> you want to run contains spaces, or other characters that are special do the shell, you have to quote them, for example:</p>
<dl> 
 
<dd> <pre>$ rake run[&quot;cat /etc/hostname&quot;]</pre> </dd> 
 

</dl>
<p>To run a shell command on a specific node, run</p>
<dl> 
 
<dd> <pre>$ rake run:$NODE[command]</pre> </dd> 
 

</dl>
<p>As before, if you run just <b>rake run:$NODE</b>, you will be prompted for the command.</p>
<p>To list all existing tasks, run:</p>
<dl> 
 
<dd> <pre>$ rake -T</pre> </dd> 
 

</dl> <h2>WRITING CONFIGURATION MANAGEMENT CODE</h2>
<p>As chake supports different configuration management tools, the specifics of configuration management code depends on the the tool you choose. See the corresponding documentation.</p> <h2>THE NODE BOOTSTRAPPING PROCESS</h2>
<p>Some of the configuration management tools require some software to be installed on the managed hosts. When that's the case, chake acts on a node for the first time, it has to bootstrap it. The bootstrapping process includes doing the following:</p>
<ul> <li>installing and configuring the needed software</li> <li>setting up the hostname</li>
</ul>
<dl> 
 

</dl> <h2>NODE URLS</h2>
<p>The keys in the hash that is represented in <b>nodes.yaml</b> is a node URL. All components of the URL but the hostname are optional, so just listing hostnames is the simplest form of specifying your nodes. Here are all the components of the node URLs:</p>
<dl> 
 
<dd> <pre>[connection://][username@]hostname[:port][/path]</pre> </dd> 
 

</dl>
<ul> <li><b>connection</b>: what to use to connect to the host. <b>ssh</b> or <b>local</b> (default: <b>ssh</b>)</li> <li><b>username</b>: user name to connect with (default: the username on your local workstation)</li> <li><b>hostname</b>: the hostname to connect to (default: <i>none</i>)</li> <li><b>port</b>: port number to connect to (default: 22)</li> <li><b>/path</b>: where to store the cookbooks at the node (default: <b>/var/tmp/chef.$USERNAME</b>)</li>
</ul>
<dl> 
 

</dl> <h2>EXTRA FEATURES</h2> <h3>HOOKS</h3>
<p>You can define rake tasks that will be executed before bootstrapping nodes, before uploading configuration management content to nodes, and before converging. To do this, you just need to enhance the corresponding tasks:</p>
<ul> <li><b>bootstrap_common</b>: executed before bootstrapping nodes (even if nodes have already been bootstrapped)</li> <li><b>upload_common</b>: executed before uploading content to the node</li> <li><b>converge_common</b>: executed before converging (i.e. running chef)</li> <li><b>connect_common</b>: executed before doing any action that connects to any of the hosts. This can be used for example to generate a ssh configuration file based on the contents of the nodes definition files.</li> <li><b>connect:HOSTNAME</b>: executed before doing any action that connects to <b>HOSTNAME</b>.</li>
</ul>
<dl> 
 

</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>task :bootstrap_common do
  sh './scripts/pre-bootstrap-checks'
end</pre> </dd> 
 

</dl> <h3>ENCRYPTED FILES</h3>
<p><b>chake</b> supports encrypted files matching either <b>\*.gpg</b> or <b>\*.asc</b>. There are two ways of specicying per-host encrypted files:</p>
<dl> 
<dt>1.</dt> 
<dd>listing them in the <b>encrypted</b> attribute in the node configuration file. Example:</dd> 
 
<dd> <pre>host1.mycompany.com:
  itamae:
    - roles/basic.rb
  encrypted:
    - foo.txt.asc</pre> </dd> 
 
 
<dt>2.</dt> 
<dd>(deprecated) any files matching <b>\*\*/files/{default,host-#{node}}/\*.{asc,gpg}</b> and <b>\*\*/files/\*.{asc,gpg}</b>, <b>if</b> <b>encrypted</b> is not defined in the node configuration.</dd> 
 

</dl>
<p>They will be decrypted with GnuPG before being sent to the node (for the configuration management tools that required files to be sent), without the <b>\*.asc</b> or <b>\*.gpg</b> extension. You can use them to store passwords and other sensitive information (SSL keys, etc) in the repository together with the rest of the configuration.</p>
<p>For configuration managers that don't require uploading files to the managed node, this decryption will happen right before converging or applying single recipes, and the decrypted files will be wiped right after that.</p>
<p>If you use this feature, make sure that you have the <b>wipe</b> program installed. This way chake will be able to delete the decrypted files in a slightly more secure way, after being done with them.</p> <h3>REPOSITORY-LOCAL SSH CONFIGURATION</h3>
<p>If you need special SSH configuration parameters, you can create a file called <b>.ssh_config</b> (or whatever file name you have in the <b>$CHAKE_SSH_CONFIG</b> environment variable, see below for details) in at the root of your repository, and chake will use it when calling <b>ssh</b>.</p> <h3>LOGGING IN TO A HOST</h3>
<p>To easily login to one of your host, just run <b>rake login:$HOSTNAME</b>. This will automatically use the repository-local SSH configuration as above so you don't have to type <b>-F .ssh_config</b> all the time.</p> <h3>RUNNING ALL SSH INVOCATIONS WITH SOME PREFIX COMMAND</h3>
<p>Some times, you will also want or need to prefix your SSH invocations with some prefix command in order to e.g. tunnel it through some central exit node. You can do this by setting <b>$CHAKE_SSH_PREFIX</b> on your environment. Example:</p>
<dl> 
 
<dd> <pre>CHAKE_SSH_PREFIX=tsocks rake converge</pre> </dd> 
 

</dl>
<p>The above will make all SSH invocations to all hosts be called as <b>tsocks ssh [...]</b></p> <h3>CONVERGING LOCAL HOST</h3>
<p>If you want to manage your local workstation with chake, you can declare a local node using the &quot;local&quot; connection type, like this (in <b>nodes.yaml</b>):</p>
<dl> 
 
<dd> <pre>local://thunderbolt:
  itamae:
    - role/workstation.rb</pre> </dd> 
 

</dl>
<p>To apply the configuration to the local host, you can use the conventional <b>rake converge:thunderbolt</b>, or the special target <b>rake local</b>.</p>
<p>When converging all nodes, <b>chake</b> will skip nodes that are declared with the <b>local://</b> connection and whose hostname does not match the hostname in the declaration. For example:</p>
<dl> 
 
<dd> <pre>local://desktop:
  itamae:
    - role/workstation.rb
local://laptop:
  itamae:
    - role/workstation.rb</pre> </dd> 
 

</dl>
<p>When you run <b>rake converge</b> on <b>desktop</b>, <b>laptop</b> will be skipped, and vice-versa.</p> <h3>ACCESSING NODE DATA FROM YOUR OWN TASKS</h3>
<p>It's often useful to be able to run arbitrary commands against the data you have about nodes. You can use the <b>Chake.nodes</b> for that. For example, if you want to geolocate each of yours hosts:</p>
<dl> 
 
<dd> <pre>task :geolocate do
  Chake.nodes.each do |node|
    puts &quot;#{node.hostname}: %s&quot; % `geoiplookup #{node.hostname}`.strip
  end
end</pre> </dd> 
 

</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>$CHAKE_SSH_CONFIG</b></dt> 
<dd>Local SSH configuration file. Defaults to <b>.ssh_config</b>.</dd> 
<dt><b>$CHAKE_SSH_PREFIX</b></dt> 
<dd>Command to prefix SSH (and rsync over SSH) calls with.</dd> 
<dt><b>$CHAKE_RSYNC_OPTIONS</b></dt> 
<dd>extra options to pass to <b>rsync</b>. Useful to e.g. exclude large files from being upload to each server.</dd> 
<dt><b>$CHAKE_NODES</b></dt> 
<dd>File containing the list of servers to be managed. Default: <b>nodes.yaml</b>.</dd> 
<dt><b>$CHAKE_NODES_D</b></dt> 
<dd>Directory containing node definition files servers to be managed. Default: <b>nodes.d</b>.</dd> 
<dt><b>$CHAKE_TMPDIR</b></dt> 
<dd>Directory used to store temporary cache files. Default: <b>tmp/chake</b>.</dd> 
<dt><b>$CHAKE_CHEF_CONFIG</b></dt> 
<dd>Chef configuration file, relative to the root of the repository. Default: <b>config.rb</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-rake/">rake</a>(1)</b></li> <li><b>chake-itamae(7)</b>, https://itamae.kitchen/</li> <li><b>chake-shell(7)</b></li> <li><b>chake-chef(7)</b>, <b>chef-solo(1)</b>, https://docs.chef.io/</li>
</ul>
<dl> 
 

</dl>
