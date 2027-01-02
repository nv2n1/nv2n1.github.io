---
title: "Rex::Commands::Service(3)"
name: "rex-commands-service"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-service/"
description: "Rex::Commands::Service – Manage System Services"
---

<p>Rex::Commands::Service – Manage System Services</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage Linux services.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Service
 service apache2 =&gt; "start";
 service apache2 =&gt; "stop";
 service apache2 =&gt; "restart";
 service apache2 =&gt; "status";
 service apache2 =&gt; "reload";
 service apache2 =&gt; "ensure", "started";
 service apache2 =&gt; "ensure", "stopped";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>service($service, $action, [$option])</h3>
<p>The service function accepts 2 parameters. The first is the service name and the second the action you want to perform.</p>
<dl> 
<dt>starting a service</dt> 
<dd> <pre> task &quot;start-service&quot;, &quot;server01&quot;, sub {
   service apache2 =&gt; &quot;start&quot;;
 };
    </pre> </dd> 
<dt>stopping a service</dt> 
<dd> <pre> task &quot;stop-service&quot;, &quot;server01&quot;, sub {
   service apache2 =&gt; &quot;stop&quot;;
 };
    </pre> </dd> 
<dt>restarting a service</dt> 
<dd> <pre> task &quot;restart-service&quot;, &quot;server01&quot;, sub {
   service apache2 =&gt; &quot;restart&quot;;
 };
    </pre> </dd> 
<dt>checking status of a service</dt> 
<dd> <pre> task &quot;status-service&quot;, &quot;server01&quot;, sub {
   if( service apache2 =&gt; &quot;status&quot; ) {
     say &quot;Apache2 is running&quot;;
   }
   else {
     say &quot;Apache2 is not running&quot;;
   }
 };
    </pre> </dd> 
<dt>reloading a service</dt> 
<dd> <pre> task &quot;reload-service&quot;, &quot;server01&quot;, sub {
   service apache2 =&gt; &quot;reload&quot;;
 };
    </pre> </dd> 
<dt>ensure that a service will started at boot time</dt> 
<dd> <pre> task &quot;prepare&quot;, sub {
   service &quot;apache2&quot;,
     ensure =&gt; &quot;started&quot;;
 };
    </pre> </dd> 
<dt>ensure that a service will NOT be started.</dt> 
<dd> <pre> task &quot;prepare&quot;, sub {
   service &quot;apache2&quot;,
     ensure =&gt; &quot;stopped&quot;;
 };
    </pre> <p>If you need to define a custom command for start, stop, restart, reload or status you can do this with the corresponding options.</p>  <pre> task &quot;prepare&quot;, sub {
   service &quot;apache2&quot;,
     ensure  =&gt; &quot;started&quot;,
     start   =&gt; &quot;/usr/local/bin/httpd -f /etc/my/httpd.conf&quot;,
     stop    =&gt; &quot;killall httpd&quot;,
     status  =&gt; &quot;ps -efww | grep httpd&quot;,
     restart =&gt; &quot;killall httpd &amp;&amp; /usr/local/bin/httpd -f /etc/my/httpd.conf&quot;,
     reload  =&gt; &quot;killall httpd &amp;&amp; /usr/local/bin/httpd -f /etc/my/httpd.conf&quot;;
 };
    </pre> <p>This function supports the following hooks:</p> </dd>
</dl> <dl> 
<dt>before_${action}</dt> 
<dd>For example: &quot;before_start&quot;, &quot;before_stop&quot;, &quot;before_restart&quot; <p>This gets executed right before the given service action. All original parameters are passed to it.</p> </dd> 
<dt>after_${action}</dt> 
<dd>For example: &quot;after_start&quot;, &quot;after_stop&quot;, &quot;after_restart&quot; <p>This gets executed right after the given service action. All original parameters, and any returned results are passed to it.</p> </dd>
</dl>  <h3>service_provider_for $os =&gt; $type;</h3>
<p>To set another service provider as the default, use this function.</p>

<pre> user &quot;root&quot;;
 group &quot;db&quot; =&gt; &quot;db[01..10]&quot;;
 service_provider_for SunOS =&gt; &quot;svcadm&quot;;
 task &quot;start&quot;, group =&gt; &quot;db&quot;, sub {
    service ssh =&gt; &quot;restart&quot;;
 };
</pre>
<p>This example will restart the <i>ssh</i> service via svcadm (but only on SunOS, on other operating systems it will use the default).</p>
