---
title: "mrtglib(3)"
name: "mrtglib"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mrtglib/"
description: "MRTG_lib.pm – Library for MRTG and support scripts"
---

<p>MRTG_lib.pm – Library for MRTG and support scripts</p> <h2>SYNOPSIS</h2>
<pre><code> use MRTG_lib;
 my ($configfile, @target_names, %globalcfg, %targetcfg);
 readcfg($configfile, \@target_names, \%globalcfg, \%targetcfg);
 my (@parsed_targets);
 cfgcheck(\@target_names, \%globalcfg, \%targetcfg, \@parsed_targets);</code></pre><h2>DESCRIPTION</h2>
<p>MRTG_lib is part of MRTG, the Multi Router Traffic Grapher. It was separated from MRTG to allow other programs to easily use the same config files. The main part of MRTG_lib is the config file parser but some other functions are there too.</p>
<dl> 
<dt>$MRTG_lib::OS</dt> 
<dd>Type of OS: WIN, UNIX, VMS</dd> 
<dt>$MRTG_lib::SL</dt> 
<dd><i>Slash</i> in the current OS.</dd> 
<dt>$MRTG_lib::PS</dt> 
<dd>Path separator in PATH variable</dd> 
<dt>&quot;readcfg&quot;</dt> 
<dd>&quot;readcfg($file, \@targets, \%globalcfg, \%targetcfg [, $prefix, \%extrules])&quot; <p>Reads a config file, parses it and fills some arrays and hashes. The mandatory arguments are: the name of the config file, a ref to an array which will be filled with a list of the target names, a hashref for the global configuration, a hashref for the target configuration.</p> <p>The configuration file syntax is:</p>  <pre> globaloption: value
 targetoption[targetname]: value
 aprefix*extglobal: value
 aprefix*exttarget[target2]: value
    </pre> <p>E.g.</p>  <pre> workdir: /var/stat/mrtg
 target[router1]: 2:public@router1.local.net
 14all*columns: 2
    </pre> <p>The global config hash has the structure</p>  <pre> $globalcfg{configoption} = 'value'
    </pre> <p>The target config hash has the structure</p>  <pre> $targetcfg{configoption}{targetname} = 'value'
    </pre> <p>See mrtg-reference for more information about the MRTG configuration syntax.</p> <p>&quot;readcfg&quot; can take two additional arguments to extend the config file syntax. This allows programs to put their configuration into the mrtg config file. The fifth argument is the prefix of the extension, the sixth argument is a hash with the checkrules for these extension settings. E.g. if the prefix is &quot;14all&quot; &quot;readcfg&quot; will check config lines that begin with &quot;14all*&quot;, i.e. all lines like</p>  <pre> 14all*columns: 2
 14all*graphsize[target3]: 500 200
    </pre> <p>against the rules in %extrules. The format of this hash is:</p>  <pre> $extrules{option} = [sub{$_[0] =~ m/^\d+$/}, sub{&quot;Error message for $_[0]&quot;}]
     i.e.
 $extrules{option}[0] -&gt; a test expression
 $extrules{option}[1] -&gt; error message if test fails
    </pre> <p>The first part of the array is a perl expression to test the value of the option. The test can access this value in the variable &quot;$arg&quot;. The second part of the array is an error message to display when the test fails. The failed value can be integrated by using the variable &quot;$arg&quot;.</p> <p>Config settings with an different prefix than the one given in the &quot;readcfg&quot; call are not checked but inserted into <i></i><i>%globalcfg</i><i></i> and <i></i><i>%targetcfg</i><i></i>. Prefixed settings keep their prefix in the config hashes:</p>  <pre> $targetcfg{'14all*graphsize'}{'target3'} = '500 200'
    </pre> </dd> 
<dt>&quot;cfgcheck&quot;</dt> 
<dd>&quot;cfgcheck(\@target_names, \%globalcfg, \%targetcfg, \@parsed_targets)&quot; <p>Checks the configuration read by &quot;readcfg&quot;. Checks the values in the config for syntactical and/or semantical errors. Sets defaults for some options. Parses the &quot;target[...]&quot; options and files the array @parsed_targets ready for mrtg functions.</p> <p>The first three arguments are the same as for &quot;readcfg&quot;. The fourth argument is an arrayref which will be filled with the parsed target defs.</p> <p>&quot;cfgcheck&quot; converts the values of target settings <i>options</i>, e.g.</p>  <pre> options[router1]: bits, growright
    </pre> <p>to a hash:</p>  <pre> $targetcfg{'option'}{'bits'}{'router1'} = 1
 $targetcfg{'option'}{'growright'}{'router1'} = 1
    </pre> <p>This is not done by &quot;readcfg&quot; so if you don't use &quot;cfgcheck&quot; you have to check the scalar variable <i></i><i>$targetcfg</i><i>{'option'}{'router1'}</i> (MRTG allows options to be separated by space or ',').</p> </dd> 
<dt>&quot;ensureSL&quot;</dt> 
<dd>&quot;ensureSL(\$pathname)&quot; <p>Checks that the <i>pathname</i> does not contain double path separators and ends with a path separator. It uses $MRTG_lib::SL as path separator which will be / or \ depending on the OS.</p> </dd> 
<dt>&quot;log2rrd&quot;</dt> 
<dd>&quot;log2rrd ($router,\%globalcfg,\%targetcfg)&quot; <p>Convert log file to rrd format. Needs rrdtool.</p> </dd> 
<dt>&quot;datestr&quot;</dt> 
<dd>&quot;datestr(time)&quot; <p>Returns the time given in the argument as a nicely formatted date string. The argument has to be in UNIX time format (seconds since 1970-1-1).</p> </dd> 
<dt>&quot;timestamp&quot;</dt> 
<dd>&quot;timestamp()&quot; <p>Return a string representing the current time.</p> </dd> 
<dt>&quot;setup_loghandlers&quot;</dt> 
<dd>&quot;setup_loghandlers(filename)&quot; <p>Install signalhandlers for __DIE__ and __WARN__ making the errors go the the specified destination. If filename is 'eventlog' mrtg will log to the windows event logger.</p> </dd> 
<dt>&quot;expistr&quot;</dt> 
<dd>&quot;expistr(time)&quot; <p>Returns the time given in the argument formatted suitable for HTTP Expire-Headers.</p> </dd> 
<dt>&quot;create_pid&quot;</dt> 
<dd>&quot;create_pid()&quot; <p>Creates a pid file for the mrtg daemon</p> </dd> 
<dt>&quot;demonize_me&quot;</dt> 
<dd>&quot;demonize_me()&quot; <p>Puts the running program into background, detaching it from the terminal.</p> </dd> 
<dt>&quot;populatecache&quot;</dt> 
<dd>&quot;populatecache(\%confcache, $host, $reread, $snmpoptshash)&quot; <p>Reads the SNMP variables <i>ifDescr</i>, <i>ipAdEntIfIndex</i>, <i>ifPhysAddress</i>, <i>ifName</i> from the <i>host</i> and stores the values in <i></i><i>%confcache</i><i></i> as follows:</p>  <pre> $confcache{$host}{'Descr'}{ifDescr}{oid} = (ifDescr or 'Dup')
 $confcache{$host}{'IP'}{ipAdEntIfIndex}{oid} = (ipAdEntIfIndex or 'Dup')
 $confcache{$host}{'Eth'}{ifPhysAddress}{oid} = (ifPhysAddress or 'Dup')
 $confcache{$host}{'Name'}{ifName}{oid} = (ifName or 'Dup')
 $confcache{$host}{'Type'}{ifType}{oid} = (ifType or 'Dup')
    </pre> <p>The value (at the right side of =) is 'Dup' if a value was retrieved multiple times, the retrieved value else.</p> </dd> 
<dt>&quot;readconfcache&quot;</dt> 
<dd>&quot;my $confcache = readconfcache($file)&quot; <p>Preload the confcache from a file.</p> </dd> 
<dt>&quot;readfromconfcache&quot;</dt> 
<dd>&quot;writeconfcache($confcache,$file)&quot; <p>Store the current confcache into a file.</p> </dd> 
<dt>&quot;writeconfcache&quot;</dt> 
<dd>&quot;writeconfcache($confcache,$file)&quot; <p>Store the current confcache into a file.</p> </dd> 
<dt>&quot;storeincache&quot;</dt> 
<dd>&quot;storeincache($confcache,$host,$method,$key,$value)&quot;</dd> 
<dt>&quot;readfromcache&quot;</dt> 
<dd>&quot;readfromcache($confcache,$host,$method,$key)&quot;</dd> 
<dt>&quot;clearfromcache&quot;</dt> 
<dd>&quot;clearfromcache($confcache,$host)&quot;</dd> 
<dt>&quot;debug&quot;</dt> 
<dd>&quot;debug($type, $message)&quot; <p>Prints the <i>message</i> on STDERR if debugging is enabled for type <i>type</i>. A debug type is enabled if <i>type</i> is in array @main::DEBUG.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>Rainer Bawidamann &lt;Rainer.Bawidamann@rz.uni-ulm.de&gt;</p>
<p>(This Manpage)</p>
