---
title: "Rex::Test::Base(3)"
name: "rex-test-base"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-test-base/"
description: "Rex::Test::Base – Basic Test Module"
---

<p>Rex::Test::Base – Basic Test Module</p> <h2>DESCRIPTION</h2>
<p>This is a basic test module to test your code with the help of local VMs. You can place your tests in the &quot;t&quot; directory.</p> <h2>EXAMPLE</h2>
<pre> use Rex::Test::Base;
 use Data::Dumper;
 use Rex -base;
 test {
   my $t = shift;
   $t-&gt;name(&quot;ubuntu test&quot;);
   $t-&gt;base_vm(&quot;http://box.rexify.org/box/ubuntu-server-12.10-amd64.ova&quot;);
   $t-&gt;vm_auth(user =&gt; &quot;root&quot;, password =&gt; &quot;box&quot;);
   $t-&gt;run_task(&quot;setup&quot;);
   $t-&gt;has_package(&quot;vim&quot;);
   $t-&gt;has_package(&quot;ntp&quot;);
   $t-&gt;has_package(&quot;unzip&quot;);
   $t-&gt;has_file(&quot;/etc/ntp.conf&quot;);
   $t-&gt;has_service_running(&quot;ntp&quot;);
   $t-&gt;has_content(&quot;/etc/passwd&quot;, qr{root:x:0:}ms);
   run &quot;ls -l&quot;;
   $t-&gt;ok($? == 0, &quot;ls -l returns success.&quot;);
   $t-&gt;finish;
 };
 1; # last line
</pre> <h2>METHODS</h2> <h3>new(name =&gt; $test_name)</h3>
<p>Constructor if used in OO mode.</p>

<pre> my $test = Rex::Test::Base-&gt;new(name =&gt; &quot;test_name&quot;);
</pre> <h3>name($name)</h3>
<p>The name of the test. A VM called $name will be created for each test. If the VM already exists, Rex will try to reuse it.</p> <h3>memory($amount)</h3>
<p>The amount of memory the VM should use, in Megabytes.</p> <h3>cpus($number)</h3>
<p>The number of CPUs the VM should use.</p> <h3>vm_auth(%auth)</h3>
<p>Authentication options for the VM. It accepts the same parameters as &quot;Rex::Box::Base-&gt;auth()&quot;.</p> <h3>base_vm($vm)</h3>
<p>The URL to a base image to be used for the test VM.</p> <h3>redirect_port($port)</h3>
<p>Redirect local $port to the VM's SSH port (default: 2222).</p> <h3>run_task($task)</h3>
<p>The task to run on the test VM. You can run multiple tasks by passing an array reference.</p> <h2>TEST METHODS</h2> <h3>has_content($file, $regexp)</h3>
<p>Test if the content of $file matches against $regexp.</p> <h3>has_dir($path)</h3>
<p>Test if $path is present and is a directory.</p> <h3>has_file($file)</h3>
<p>Test if $file is present.</p> <h3>has_package($package, $version)</h3>
<p>Test if $package is installed, optionally at $version.</p> <h3>has_service_running($service)</h3>
<p>Test if $service is running.</p> <h3>has_service_stopped($service)</h3>
<p>Test if $service is stopped.</p> <h3>has_stat($file, $stat)</h3>
<p>Test if $file has properties described in hash reference $stat. List of supported checks:</p>
<dl> 
<dt>group</dt> 
 
<dt>owner</dt> 

</dl>
