---
title: "ClamAV::Config(3)"
name: "clamav-config"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clamav-config/"
description: "ClamAV::Config – A Perl class providing configuration information for Perl modules related to ClamAV"
---

<p>ClamAV::Config – A Perl class providing configuration information for Perl modules related to ClamAV</p> <h2>VERSION</h2>
<p>0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use ClamAV::Config;
    
    # ClamAV base configuration:
    ClamAV::Config-&gt;config_dir;
    ClamAV::Config-&gt;clamd_config_file;
    
    # clamd run-time configuration:
    ClamAV::Config-&gt;clamd_config;
    ClamAV::Config-&gt;clamd_option($option);</code></pre><h2>DESCRIPTION</h2>
<p>This class provides configuration information for Perl modules related to the ClamAV virus scanner, e.g. installation specific file system paths and run-time configuration options.</p> <h3>ClamAV base configuration</h3>
<p>The following ClamAV base configuration information is provided as class methods:</p>
<dl> 
<dt><b>config_dir</b></dt> 
<dd>The base configuration directory of ClamAV.</dd> 
<dt><b>clamd_config_file</b></dt> 
<dd>The absolute file name of the <i>clamd</i> configuration file.</dd>
</dl> <h3>clamd run-time configuration</h3>
<p>The following clamd run-time configuration information is provided as class methods:</p>
<dl> 
<dt><b>clamd_config</b></dt> 
<dd>Returns all clamd run-time configuration options as a hash reference.</dd> 
<dt><b>clamd_option($option)</b></dt> 
<dd>Returns the value of the specified clamd run-time configuration option.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For AVAILABILITY, SUPPORT, and LICENSE information, see ClamAV::Client.</p> <h2>AUTHOR</h2>
<p>Julian Mehnle &lt;julian@mehnle.net&gt;</p>
