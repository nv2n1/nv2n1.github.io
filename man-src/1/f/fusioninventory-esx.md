---

title: "fusioninventory-esx(1)"
name: "fusioninventory-esx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-esx/"
description: "fusioninventory-esx – vCenter/ESX/ESXi remote inventory from command line"
---

<p>fusioninventory-esx – vCenter/ESX/ESXi remote inventory from command line</p> <h2>SYNOPSIS</h2>
<p>fusioninventory-esx --host &lt;host&gt; --user &lt;user&gt; --password &lt;password&gt; --directory &lt;directory&gt;</p><pre><code>  Options:
    --help                 this menu
    --host hostname        ESX server hostname
    --user username        user name
    --password xxxx        user password
    --directory directory  output directory
    --tag tag              tag for the inventoried machine
  Advanced options:
    --dump                 also dump esx host full info datas in a *-hostfullinfo.dump file
    --dumpfile file        generate one inventory from a *-hostfullinfo.dump file</code></pre><h2>EXAMPLES</h2>
<pre>    % fusioninventory-esx --host myesx --user foo --password bar --directory /tmp
</pre>
<p>You can import the .ocs file in your inventory server with the fusioninventory-injector tool.</p>

<pre>    %fusioninventory-injector -v --file /tmp/*.ocs -u https://example/plugins/fusioninventory/
</pre> <h2>DESCRIPTION</h2>
<p><i>fusioninventory-esx</i> creates inventory of remote ESX/ESXi and vCenter VMware. It uses the SOAP interface of the remote server.</p>
<p>Supported systems:</p>
<dl> 
<dt><i>ESX and ESXi 3.5</i></dt> 
 
<dt><i>ESX and ESXi 4.1</i></dt> 
 
<dt><i>ESXi 5.0</i></dt> 
 
<dt><i>vCenter 4.1</i></dt> 
 
<dt><i>vCenter 5.0</i></dt> 

</dl>
<p>Active Directory users, please note the AD authentication doesn't work. You must create a account on the VMware server.</p> <h2>LIMITATION</h2>
<p>So far, ESX serial number are not collected.</p> <h2>SECURITY</h2>
<p>The SSL hostname check of the server is disabled.</p>
