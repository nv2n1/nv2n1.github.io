---
title: "Ocsinventory::Agent::Modules::Apache::Vhosts::Common(3)"
name: "ocsinventory-agent-modules-apache-vhosts-common"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ocsinventory-agent-modules-apache-vhosts-common/"
description: "Apache::Vhosts::Common – Lib for common operations in vhosts inventory"
---

<p>Apache::Vhosts::Common – Lib for common operations in vhosts inventory</p> <h2>DESCRIPTION</h2>
<p>This package is meant to contain common functions used by OCS modules for Apache virtualhosts.</p>
<p>For example, we could have two OCS modules:</p>
<dl> 
<dt>ApacheVhostsPackaged</dt> 
<dd>which would deal with packaged apache setups</dd> 
<dt>ApacheVhostsCompiled</dt> 
<dd>which would deal with compiled apache versions</dd>
</dl>
<p>At different times, these modules still would need to do the same things, such as parsing apache configuration files, reading and extracting information from a vhost dump, reading a x509 certificate with openssl, ...</p>
<p>To avoid code duplication, the specific modules can call the functions contained in this common package.</p> <h3>Exports</h3>
<p>The module exports the following functions:</p>
<dl> 
<dt>&quot;readVhostsDump&quot;</dt> 
 
<dt>&quot;readVhostConfFile&quot;</dt> 

</dl> <h3><b>readVhostsDump()</b></h3>
<p>Return an array of hashes with the virtualhosts found thanks to Apache's vhosts dump (&quot;httpd -S&quot; command).</p>
<p><i>Return type</i></p>
<p>The function returns a reference to an array of hashes.</p>
<p><i>Process</i></p>
<p>The function's workflow is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Open &quot;httpd -S&quot; command output, with the current configuration file</dd> 
<dt>2.</dt> 
<dd>Read dump line by line to match IP-based or name-based virtualhost information (both types of lines should be recognized):  <pre> port 80 namevhost mynamevhost.fr (/etc/httpd/.../10-mynamevhost.conf:50)
 10.0.0.1:80 myvhost myipvhost.fr (/etc/httpd/.../20-myipvhost.conf:1)
    </pre> </dd> 
<dt>3.</dt> 
<dd>Create a hash with the virtualhost's data <p>We put the following attributes in it:</p>  <pre> (string) computedname, (int) port, (string) srvname,
 (string) vhostfile, (string) vhostline, (string) docroot, (bool) ssl
    </pre> <p>At this stage we do not know docroot or ssl, so they are &quot;/nonexistent&quot; and false (0), respectively.</p> </dd> 
<dt>4.</dt> 
<dd>Push the vhost hash to the array.</dd>
</dl>
<p><i>Return example</i></p>

<pre> [
   {
     'computedname' =&gt; &quot;[httpd] myvhost.fr:80&quot;,
     'port' =&gt; 80,
     'srvname' =&gt; 'myvhost.fr',
     'vhostfile' =&gt; '/etc/httpd/conf.d/10-myvhost.conf',
     'vhostline' =&gt; 1,
     'docroot' =&gt; '/nonexistent',
     'ssl' =&gt; 0
   },
   {
     'computedname' =&gt; &quot;[httpd] myvhost.fr:443&quot;,
     'port' =&gt; 443,
     'srvname' =&gt; 'myvhost.fr',
     'vhostfile' =&gt; '/etc/httpd/conf.d/10-myvhost.conf',
     'vhostline' =&gt; 20,
     'docroot' =&gt; '/nonexistent',
     'ssl' =&gt; 0
   }
 ]
</pre>
<p><i>Calling</i></p>

<pre>    my $vhosts = readVhostsDump($httpd_bin, $httpd_conf_file, $logger);
</pre>
<dl> 
<dt>Parameter: $httpd_bin (string)</dt> 
<dd>Path to the httpd binary to execute (for example: &quot;/usr/sbin/httpd&quot;). Specific options (such as &quot;-D&quot; parameters) may be added to the string.</dd> 
<dt>Parameter: $httpd_conf_file (string)</dt> 
<dd>Path to the main httpd configuration file (for example: &quot;/etc/httpd/conf/httpd.conf&quot;).</dd> 
<dt>Parameter: $logger (reference to OCS logger instance)</dt> 
<dd>To make use of OCS logging capabilities within the function.</dd>
</dl> <h3><b>readVhostConfFile()</b></h3>
<p>Enhance a virtualhost's information with elements found when parsing the vhost's configuration file.</p>
<p><i>Return type</i></p>
<p>The function returns nothing.</p>
<p>It only operates on the (referenced) vhost hash it got in parameter.</p>
<p><i>Process</i></p>
<p>The function must read the apache configuration file in which the vhost gets defined (&lt;VirtualHost&gt; block).</p>
<p>The path to the particular configuration file and the line number of the vhost declaration are known in the &quot;vhostfile&quot; and &quot;vhostline&quot; attributes, thanks to the vhost dump.</p>
<p>The function's process, for the given vhost, is as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>Open the configuration file at &quot;vhostfile&quot;</dd> 
<dt>2.</dt> 
<dd>Read line by line, waiting to be at correct line number (&quot;vhostline&quot;) to start searching for information.</dd> 
<dt>3.</dt> 
<dd>Search for the following information in the &lt;VirtualHost&gt; and enhance the given vhost hash with:</dd>
</dl> <ul> <li>docroot (string) <p>the value of the &quot;DocumentRoot&quot; directive</p> </li> <li>ssl (bool) <p>we turn it to true if we find a &quot;SSLEngine on&quot; directive</p> </li> <li>sslcertpath (string) <p>value of the &quot;SSLCertificateFile&quot; directive, if such a directive is present</p> </li>
</ul> 
<dl> 
<dt>4.</dt> 
<dd>File reading stops when we find the &quot;&lt;/VirtualHost&gt;&quot; closing block (in case multiple vhosts are declared in the same configuration file).</dd>
</dl>
<p><i>Calling</i></p>

<pre>    foreach my $vhost (@$vhosts) # Generally
    {
        readVhostConfFile($vhost, $httpd_basedir);
    }
</pre>
<dl> 
<dt>Parameter: $vhost (reference to hash)</dt> 
<dd>The virtualhost hash to enhance.</dd> 
<dt>Parameter: $httpd_basedir (string)</dt> 
<dd>The path to base directory of httpd, in case we encounter a relative path in &quot;SSLCertificateFile&quot; and need to complete it. <p><b>IMPORTANT</b>: the given path is expected to end with a slash '/', for example:</p>  <pre>    &quot;/etc/httpd/&quot;
    </pre> </dd>
</dl>
