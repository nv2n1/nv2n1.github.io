---
title: "NetApp::Filer(3)"
name: "netapp-filer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netapp-filer/"
description: "NetApp::Filer – OO Class for managing NetApp Filer devices"
---

<p>NetApp::Filer -- OO Class for managing NetApp Filer devices</p> <h2>SYNOPSIS</h2>
<pre><code>    use NetApp::Filer;
    my $filer           = NetApp::Filer-&gt;new({
        hostname        =&gt; $hostname_of_nasfiler,
        ssh_identity    =&gt; "/path/to/ssh/identify/file",
    });
    my $filer           = NetApp::Filer-&gt;new({
        hostname        =&gt; $hostname_of_nasfiler,
        protocol        =&gt; 'telnet',
        telnet_password =&gt; $telnet_password,
    });</code></pre><h2>DESCRIPTION</h2>
<p>This class implements methods for communication with a NetApp Filer device. Both ssh and telnet are supported, but only ssh is really recommended. NetApp doesn't support concurrent access via telnet, and the error checking using ssh is far more robust. Not to mention, you can configure secure access via ssh without using passwords, but telnet access will always require a password.</p> <h2>METHODS</h2> <h3>Filer Specific Methods</h3>
<p><i>new( </i><i>$args_ref</i><i> )</i></p>
<p>This method takes a hash reference of arguments, and returns a NetApp::Filer object to be used to communicate with the specified filer.</p>
<p>The arguments are as follows:</p>

<pre>    NetApp::Filer-&gt;new({
        # Required arguments
        hostname        =&gt; $hostname,
        # Optional arguments
        username        =&gt; $username,
        ssh_identify    =&gt; $ssh_identity,
        ssh_command     =&gt; [ @ssh_command ],
        protocol        =&gt; 'ssh' | 'telnet',
        telnet_password =&gt; $telnet_password,
        telnet_timeout  =&gt; $telnet_timeout,
        cache_enabled   =&gt; 0 || 1,
        cache_expiration =&gt; $cache_expiration,
    });
</pre>
<dl> 
<dt>(required) hostname</dt> 
<dd>The value of this argument is a string, which is the hostname of the filer to connect to.</dd> 
<dt>(optional) username</dt> 
<dd>The username to use for communication. Defaults to 'root'.</dd> 
<dt>(optional) ssh_identify</dt> 
<dd>The ssh identify file to use for ssh communication. If not specified then ssh will be invoked without the -i argument, and will use whatever default identify file is setup for the current user. <p>In practice, this argument will almost always be required, but the code allows it to be optional.</p> <p>If the specified file doesn't exist, then a fatal exception is raised.</p> </dd> 
<dt>(optional) ssh_command</dt> 
<dd>An array reference representing the ssh command to be used to communication. Defaults to just ['ssh']. <p>Don't use this argument to specify the identity via -i. Instead, use the ssh_identify argument. If you need to specify certain ssh options, for example StrictHostKeyChecking, then use this argument. For example:</p>  <pre>    my $filer           = NetApp::Filer-&gt;new({
        hostname        =&gt; $somenasfiler,
        ssh_command     =&gt; [qw( ssh -o StrictHostKeyChecking=no )],
    });
    </pre> </dd> 
<dt>(optional) protocol</dt> 
<dd>This option is a string, either 'ssh' or 'telnet'. The default, and recommended, protocol is ssh. While telnet is supported, only one concurrent root telnet session per filer is allowed, and the error checking over telnet is far less robust than ssh.</dd> 
<dt>(optional) telnet_password</dt> 
<dd>This option is a string, and specified the root password to use when connecting via telnet. Note that password based ssh connectivity is not supported, and telnet access, while supported, is not recommended. The author uses the telnet support for only one thing: installing the ssh keys, and configuring ssh access.</dd> 
<dt>(optional) cache_enabled</dt> 
<dd>NOTE: The caching mechanism is considered experimental. For one thing, it depends on using a patched version of Memoize::Expire, which is still not yet available on CPAN. Use with caution. <p>This option has a boolean value, and is used to disable the internal caching of the results of several API calls. By default, the cache is disabled. If enabled, then the result of any of the following NetApp::Filer methods will be cached, using Memoize:</p>  <pre>    get_aggregate
    get_volume
    get_qtree
    </pre> <p>To enable caching of these API calls, set cache_enabled to a true value. The cached values will expire (see the next option), unless the expiration value is set to 0.</p> </dd> 
<dt>(optional) cache_expiration</dt> 
<dd>This option is an integer, and is the number of seconds to cache results of the above API calls. The default value is 10 seconds. Setting this value to 0 will prevent the cached values from expiring at all.</dd>
</dl>
<p><i>get_version</i></p>
<p>Returns a NetApp::Filer::Version object.</p>
<p><i>get_licenses</i></p>
<p>Returns a list of NetApp::Filer::License objects, each of which represents a single licensed service on the filer. Note that if the service is &quot;not licensed&quot;, it is ignored. Only services with active of expired licensed are returned.</p>
<p><i>get_license( </i><i>$service</i><i> )</i></p>
<p>Returns a single NetApp::Filer::License object for the specified service.</p>
<p><i>add_license( </i><i>$code</i><i> )</i></p>
<p>Adds a license using the specified code. Returns a boolean value only.</p>
<p><i>delete_license( </i><i>$service</i><i> )</i></p>
<p>Deleted the license for the specified service. Returns a boolean value only.</p> <h3>Aggregate Specific Methods</h3>
<p><i>get_aggregate_names</i></p>
<p>Returns a list of strings, each of which is the name of an aggregate on the filer.</p>
<p><i>get_aggregates</i></p>
<p>Returns a list of NetApp::Aggregate objects, each of which represents an aggregate on the filer.</p>
<p><i>get_aggregate( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Aggregate object for the specified aggregate name.</p>
<p><i>create_aggregate( </i><i>%args</i><i> )</i></p>
<p>Create an aggregate using the specified arguments, and returns the NetApp::Aggregate object that represents it. The arguments are as follows:</p>

<pre>    my $aggregate = $filer-&gt;create_aggregate(
        # Required arguments
        name            =&gt; $name,
        # Optional arguments
        raidtype        =&gt; 'raid0' | 'raid4' | 'raid_dp',
        raidsize        =&gt; $raidsize,
        disktype        =&gt; 'ATA' | 'FCAL' | 'LUN' | 'SAS' | 'SATA' | 'SCSI',
        diskcount       =&gt; $diskcount,
        disksize        =&gt; $disksize,
        rpm             =&gt; $rpm,
        language        =&gt; $language,
        snaplock        =&gt; 'Compliance' | 'Enterprise',
        mirrored        =&gt; 1,           # -m
        traditional     =&gt; 1,           # -v
        force           =&gt; 1,           # -f
        disks           =&gt; [
            # To specify a single set of disks:
            'disk1', 'disk2', ....
            # To specify two sets of disks:
            [ 'disk1', 'disk2', .... ],
            [ 'diskn', 'disktn+1', .... ],
        ],      
    );
</pre>
<p><i>destroy_aggregate( </i><i>%args</i><i> )</i></p>
<p>Destroy an aggregate using the specified arguments. The arguments are as follows:</p>

<pre>    $filer-&gt;destroy_aggregate(
        # Required arguments
        name            =&gt; $name,
    );
</pre> <h3>Volume Specific Methods</h3>
<p><i>get_volume_names</i></p>
<p>Returns a list of strings, each of which is the name of a volume on the filer.</p>
<p><i>get_volumes</i></p>
<p>Returns a list of NetApp::Volume objects, each of which represents a volume on the filer.</p>
<p><i>get_volume( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Volume object for the specified volume name.</p> <h3>Qtree Specific Methods</h3>
<p><i>get_qtree_names</i></p>
<p>Returns a list of strings, each of which is the name of a qtree on the filer.</p>
<p><i>get_qtrees</i></p>
<p>Returns a list of NetApp::Qtree objects, each of which represents a single qtree on the filer.</p>
<p><i>get_qtree( </i><i>$name</i><i> )</i></p>
<p>Returns a single NetApp::Qtree object for the specified qtree name. The name must in the form of a pathname, for example:</p>

<pre>    /vol/volume_name/qtree_name
</pre>
<p>The qtree_name is optional if querying the object for a volume's qtree.</p>
<p><i>create_qtree( </i><i>%args</i><i> )</i></p>
<p>Creates a qtree on the filer. The arguments are as follows:</p>

<pre>    $filer-&gt;create_qtree(
        # Required arguments
        name            =&gt; $name,
        # Optional arguments
        mode            =&gt; $mode,
        security        =&gt; 'unix' | 'ntfs' | 'mixed',
        oplocks         =&gt; 0 | 1,
    );
</pre>
<dl> 
<dt>(required) name</dt> 
<dd>The name of the qtree to create.</dd> 
<dt>(optional) mode</dt> 
<dd>The UNIX mode bits to use when creating the qtree.</dd> 
<dt>(optional) security</dt> 
<dd>The security of the qtree. This must be one of: unix, ntfs, or mixed.</dd> 
<dt>(optional) oplocks</dt> 
<dd>This option specified whether or not oplocks are to be enabled on the qtree. The value is interpreted in a boolean context, true meaning &quot;enabled&quot; and false meaning &quot;disabled&quot;.</dd>
</dl> <h3>Snapmirror Specific Methods</h3>
<p><i>set_snapmirror_state( </i><i>$state</i><i> )</i></p>
<p>Sets the snapmirror state on the filer to the specified value, which must be either of the strings &quot;off&quot; or &quot;on&quot;.</p>
<p><i>get_snapmirror_state</i></p>
<p>Returns a string, either &quot;off&quot; or &quot;on&quot;, indicating whether or not snapmirror is turned off or on for this filer.</p>
<p><i>get_snapmirrors</i></p>
<p>Returns a list of NetApp::Snapmirror objecte, each of which represents a single snapmirror relationship on the filer.</p> <h3>Export Specific Methods</h3>
<p>There is one general purpose method to retrieve all of the NFS exports on a filer, and 4 special purpose ones that make it easy to see the difference between the contents of /etc/exports, and the live exports reported by &quot;exportfs&quot;.</p>
<p><i>get_exports</i></p>
<p>Returns a list of NetApp::Filer::Export objects, each of which represents an NFS export on the filer.</p>
<p><i>get_permanent_exports</i></p>
<p>Returns a list of NetApp::Filer::Export objects, each of which represents a permanent export, which is one found in the /etc/exports file.</p>
<p><i>get_temporary_exports</i></p>
<p>Returns a list of NetApp::Filer::Export objects, each of which represents a temporary export, which is one NOT found in the /etc/exports file. Temporary exports are ones created manually, using &quot;exportfs -io&quot;, or by using the &quot;exportfs -b&quot; option to fence clients, or any other command which creates a live NFS export that has not yet been written to /etc/exports, and which will not survive a reboot of the filer.</p>
<p><i>get_active_exports</i></p>
<p>Returns a list of NetApp::Filer::Export objects, each of which represents a active export. Active exports are those reported by the &quot;exportfs&quot; command. They can be permanent, if they are found in /etc/exports, or temporary, if created by hand.</p>
<p><i>get_inactive_exports</i></p>
<p>Returns a list of NetApp::Filer::Export objects, each of which represents a inactive export. An inactive export is a permanent export found in /etc/exports, but which is NOT found in the list of active exports reported by &quot;exportfs&quot;. If the options of a permanent export are changed, but not saved to /etc/exports (eg. re-export something with &quot;exportfs -io&quot;), then the active, temporary export for that same path, and the inactive, permanent export in /etc/exports can both exist concurrently.</p>
