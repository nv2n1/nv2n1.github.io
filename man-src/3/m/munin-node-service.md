---
title: "Munin::Node::Service(3)"
name: "munin-node-service"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-node-service/"
description: "Munin::Node::Service – Methods related to handling of Munin services"
---

<p>Munin::Node::Service – Methods related to handling of Munin services</p> <h2>SYNOPSIS</h2>
<pre><code> my $services = Munin::Node::Service-&gt;new(timeout =&gt; 30);
 $services-&gt;prepare_plugin_environment;
 if ($services-&gt;is_a_runnable_service($file_name)) {
    $services-&gt;fork_service($file_name);
 }</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> my $services = Munin::Node::Service-&gt;new(%args);
    </pre> <p>Constructor. All arguments are optional. Valid arguments are:</p> </dd>
</dl> <dl> 
<dt>&quot;servicedir&quot;</dt> 
<dd>The directory that will be searched for services.</dd> 
<dt>&quot;defuser&quot;, &quot;defgroup&quot;</dt> 
<dd>The default uid and gid that services will run as. Service-specific user and group directives (as set by the service configuration files) will override this.</dd> 
<dt>&quot;timeout&quot;</dt> 
<dd>The default timeout for services. Services taking longer than this to run will be killed. Service-specific timeouts will (as set in the service configuration files) will override this value.</dd>
</dl> 
<dl> 
<dt><b>is_a_runnable_service</b></dt> 
<dd> <pre> my $bool = $services-&gt;is_a_runnable_service($file_name);
    </pre> <p>Runs miscellaneous tests on $file_name in the service directory, to try and establish whether it is a runnable service.</p> </dd> 
<dt><b>list</b></dt> 
<dd> <pre>  my @services = $services-&gt;list;
    </pre> <p>Returns a list of all the runnable services in the directory.</p> </dd> 
<dt><b>prepare_plugin_environment</b></dt> 
<dd> <pre> $services-&gt;prepare_plugin_environment(@services);
    </pre> <p>Carries out various tasks that plugins require before being run, such as loading service configurations and exporting common environment variables.</p> </dd> 
<dt><b>export_service_environment</b></dt> 
<dd> <pre> $services-&gt;export_service_enviromnent($service);
    </pre> <p>Exports all the environment variables specific to service $service.</p> </dd> 
<dt><b>change_real_and_effective_user_and_group</b></dt> 
<dd> <pre> $service-&gt;change_real_and_effective_user_and_group($service);
    </pre> <p>Changes the current process' effective group and user IDs to those specified in the configuration, or the default user or group otherwise. Also changes the real group and user IDs if the operating system supports it.</p> <p>On failure, causes the process to exit.</p> </dd> 
<dt><b>exec_service</b></dt> 
<dd> <pre> $service-&gt;exec_service($service, [@arguments]);
    </pre> <p>Replaces the current process with an instance of service $service in $directory, running with the correct environment and privileges.</p> <p>This function never returns. The process will <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2) if the service to be run failed the paranoia check.</p> </dd> 
<dt><b>fork_service</b></dt> 
<dd> <pre> $result = $service-&gt;fork_service($service, [$argument]);
    </pre> <p>Identical to <b>exec_service()</b>, except it runs the service in a subprocess. If the service takes longer than the timeout, it will be terminated.</p> <p>Returns a hash reference containing (among other things) the service's output and exit value. (See documentation for <b>run_as_child()</b> in Munin::Node::Service for a comprehensive description.)</p> </dd>
</dl>
