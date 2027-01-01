---
title: "Perlbal::Manual::Configuration(3)"
name: "perlbal-manual-configuration"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlbal-manual-configuration/"
description: "Perlbal::Manual::Configuration – How to configure Perlbal"
---

<p>Perlbal::Manual::Configuration – How to configure Perlbal</p> <h3>VERSION</h3>
<p>Perlbal 1.78.</p> <h3>DESCRIPTION</h3>
<p>By default, Perlbal looks for a configuration file at <i>/etc/perlbal/perlbal.conf</i>.</p>
<p>You can also point perlbal at a different configuration file with the <b>-c</b> flag.</p>

<pre>    $ perlbal -c /home/user/perlbal.conf
</pre>
<p><b>-c</b> has the alias <b>--conf</b>.</p> <h3>Setting up Perlbal as a daemon</h3>
<p>You can run &quot;perlbal&quot; as a daemon:</p>

<pre>    $ perlbal --daemon -c /home/user/perlbal.conf
</pre>
<p><b>--daemon</b> has the alias <b>-d</b>.</p>
<p>A common practice is to create a &quot;perlbal.sh&quot; file that supports the common operations you'll require (start, stop, restart) and place it under &quot;/etc/init.d&quot;. You can find a sample file in &quot;debian/perlbal.init&quot;.</p> <h3>Configuration file</h3>
<p>A Perlbal's configuration file is a text file where you create pools and services, add servers to pools, set services' parameters and enable/disable services.</p>
<p>Indentation is not mandatory, but it's considered a good practice for readability issues.</p>
<p>Configuration is case insensitive, but it's also a good practice to uppercase all directives.</p>
<p><i>Pools</i></p>
<p>Here's a sample configuration of a pool:</p>

<pre>    CREATE POOL mywebsite
        POOL mywebsite ADD 10.0.0.1:80
        POOL mywebsite ADD 10.0.0.2:80
</pre>
<p>The first line creates a pool called &quot;mywebsite&quot;. The second and third lines add two different servers to that pool.</p>
<p>From here on you'll be able to use this pool in a service.</p>
<p>Also, note that right after creating the pool, you don't need to specify which pool you're adding servers to, as it is considered to be the active pool:</p>

<pre>    CREATE POOL mywebsite
        POOL ADD 10.0.0.1:80
        POOL ADD 10.0.0.2:80
</pre>
<p>Configuring a pool in a separate file</p>
<p>You can create a pool in a separate file by using the &quot;nodefile&quot; parameter:</p>

<pre>    CREATE POOL dynamic
        SET nodefile = conf/nodelist.dat
</pre>
<p>This separate file should contain addresses in the form of &quot;ip:port&quot;, one per line (empty lines are ignored, as well as comments started by the &quot;#&quot; sign).</p>
<p>Perlbal will check the file periodically for updates.</p>
<p>The path to the file is relative to where perlbal was started.</p>
<p>Note that:</p>

<pre>    SET pool nodefile = none
    (also undef, null, &quot;&quot;, '')
</pre>
<p>...unsets the nodefile, but does not remove current members.</p>
<p>Also note: If you set a nodefile, then modify the pool via POOL ADD or POOL REMOVE, Perlbal will stop checking the nodefile for updates!</p>
<p>Check <i>conf/load-balancer.conf</i> and <i>conf/nodelist.dat</i> for an example.</p>
<p>Pool balance method</p>
<p>You can set the pool balance method:</p>

<pre>    SET pool balance_method = 'random'
</pre>
<p>At the present time, &quot;random&quot; is the only load balancing method available.</p>
<p><i>Services</i></p>
<p>Here's a sample service:</p>

<pre>    CREATE SERVICE service_mywebsite
        SET role            = reverse_proxy
        SET pool            = mywebsite
        SET listen          = 10.0.0.3:80
</pre>
<p>The first line creates a service called &quot;service_mywebsite&quot;.</p>
<p>On the three following lines we are setting up three parameters for that service (you can see this same example in Perlbal::Manual::LoadBalancer in more detail).</p>
<p>It is good practice to always start a service with the definition of its role; this way you'll avoid error messages caused by attempting to set parameters that are only acceptable for certain roles while Perlbal doesn't know which role the service is supposed to be yet.</p>
<p><i>Setting parameters</i></p>
<p>You can set parameters via commands of either forms:</p>

<pre>    SET &lt;service-name&gt; &lt;param&gt; = &lt;value&gt;
    SET &lt;param&gt; = &lt;value&gt;
</pre>
<p>For a full list of parameters see Perlbal::Manual::LoadBalancer, Perlbal::Manual::ReverseProxy or Perlbal::Manual::WebServer.</p>
<p><b>Note on types</b>:</p>
<p>'bool' values can be set using one of 1, true, yes, on, 0, false, off, or no.</p>
<p>'size' values are in integer bytes, or an integer followed by 'b', 'k', or 'm' (case-insensitive) for bytes, KiB, or MiB.</p>
<p><i>Setting parameter defaults</i></p>
<p>Outside the scope of a service you can set parameter defaults for all following created services:</p>

<pre>    SET &lt;param&gt; = &lt;value&gt;
</pre>
<p>This takes the same parameters as the section above &quot;&quot;Setting parameters&quot;</p>
<p><i>Enabling/Disabling services</i></p>
<p>To enable a service:</p>

<pre>    ENABLE service_mywebsite
</pre>
<p>To disable a service:</p>

<pre>    DISABLE service_mywebsite
</pre>
<p>These lines is what allows you to have several services configured in a file even if they are not currently active (a common scenario is to configure everything on the file and then enable/disable services on-the-fly as required; see Perlbal::Manual::Management for more information on this process).</p>
<p><i>Including configuration files</i></p>
<p>While Perlbal doesn't natively let you include a configuration file within another, one of its core Plugins does.</p>
<p>By using Perlbal::Plugin::Include you can use this feature:</p>

<pre>    LOAD include
    INCLUDE = /etc/perlbal/my.conf
    INCLUDE = /etc/perlbal/other.conf /etc/perlbal/*.conf
</pre>
<p>See Perlbal::Plugin::Include for further examples and more information.</p>
<p><i>Expansions</i></p>
<p>The following things expand/interpolate in config files/commands:</p>
<dl> 
<dt>&quot;${ip:eth0}&quot;</dt> 
<dd>Expands to the configured IP for interface &quot;eth0&quot;. Probably only works on Linux.</dd>
</dl>
<p><i>Comments</i></p>
<p>Comments in Perlbal's configuration files start with a &quot;#&quot;:</p>

<pre>    # this is a comment
    ENABLE myservice # this is also a comment
</pre> <h3>Environment variables</h3>
<p><i>DANGABUILD_DAEMONONLY</i></p>
<p>Used in &quot;Makefile.PL&quot;. If set to a true value the modules will not be built.</p>
<p><i>DANGABUILD_MODULESONLY</i></p>
<p>Used in &quot;Makefile.PL&quot;. If set to a true value only the modules will be built, not the &quot;perlbal&quot; executable.</p>
<p><i>PERLBAL_DEBUG</i></p>
<p>There are four levels of debugging in Perlbal.</p>
<p>By setting this variable to a value between 0 and 4 (included) you will activate Perbal's debug.</p>

<pre>    PERLBAL_DEBUG = 0 # no debug
    PERLBAL_DEBUG = 4 # debug everything
</pre>
<p>These four levels are described in more detail in Perlbal::Manual::Debugging.</p>
<p><i>PERLBAL_DEBUG_BUFFERED_UPLOADS</i></p>
<p>By setting this variable to 1 you can tell Perlbal to add a &quot;X-PERLBAL-BUFFERED-UPLOAD-REASON&quot; header to requests that have to be buffered.</p>
<p>This can be useful to let your backend machine know that Perlbal is buffering the request.</p>
<p>The value of the header contains the reason why the request was buffered.</p>
<p><i>PERLBAL_DEBUG_OBJ</i></p>
<p>This is the variable you'll have to set to a true value in order to properly use the commands &quot;obj&quot; or &quot;track&quot;.</p>
<p>See Perlbal::Manual::Management for more information.</p>
<p><i>PERLBAL_REMOVE_FIELDS</i></p>
<p>Setting this variable true will give perlbal an extra speed boost on perl 5.10+ by removing run-time locking of field names on internal objects. As a tradeoff this will make code such as plugins or patch sets that incorrectly handling fields in perlbal to silently fail rather than giving warnings and errors.</p>
<p>Use with caution until you trust your combination of perlbal version, plugins and versions and other patches you may have applied. Once you trust you perlbal instance to have no problems this option should simply make perlbal faster.</p>
<p><i>PERLBAL_TEST_ALPHA</i></p>
<p>This is a variable used to test Perlbal's alpha features.</p>
<p>If you're a developer working on one of these features, first set the variable to a true value:</p>

<pre>    PERLBAL_TEST_ALPHA = 1
</pre>
<p>And then, on your test file, use something like:</p>

<pre>    unless ($ENV{PERLBAL_TEST_ALPHA}) {
        plan skip_all =&gt; 'Alpha feature; test skipped without $ENV{PERLBAL_TEST_ALPHA}';
        exit 0;
    } else {
        plan tests =&gt; 4;
    }
</pre>
<p><i>PERLBAL_TRACK_STATES</i></p>
<p>This is the variable you'll have to set to a true value in order to properly use the command &quot;state changes&quot;.</p>
<p>See Perlbal::Manual::Management for more information.</p>
<p><i>PERLBAL_XS_HEADERS</i></p>
<p>By setting to a true value you can enable Perlbal::XS::HTTPHeaders, if installed.</p>
<p>Note that if you enable Perlbal::XS::HTTPHeaders you won't have access to the fields of Perlbal::HTTPHeaders.</p>
<p><i>TEST_PERLBAL_FOREGROUND</i></p>
<p>This variable is used by Perlbal::Test to test Perlbal.</p>
<p>&quot;TEST_PERLBAL_FOREGROUND&quot; with a true value tells Perlbal::Test that it should run a server in the foreground.</p>
<p>See Perlbal::Test for more information.</p>
<p><i>TEST_PERLBAL_USE_EXISTING</i></p>
<p>This variable is used by Perlbal::Test to test Perlbal.</p>
<p>If &quot;TEST_PERLBAL_USE_EXISTING&quot; is set to a true value then &quot;Perlbal::Test::start_server&quot; will be return a socket which is connected to an existing server's management port.</p>
<p>See Perlbal::Test for more information.</p> <h3>SEE ALSO</h3>
<p>Perlbal::Manual::Management.</p>
