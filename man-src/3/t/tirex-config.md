---
title: "Tirex::Config(3)"
name: "tirex-config"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-config/"
description: "Tirex::Config – Configuration"
---

<p>Tirex::Config – Configuration</p> <h2>SYNOPSIS</h2>
<pre><code> my $config_dir = $opts{'config'} || $Tirex::TIREX_CONFIGDIR;
 my $config_file = $config_dir . '/' . $Tirex::TIREX_CONFIGFILENAME;
 Tirex::Config::init($config_file);
 Tirex::Config::dump_to_syslog();
 my $some_var = Tirex::Config::get('some_option', $Tirex::SOME_OPTION);</code></pre><h2>DESCRIPTION</h2>
<p>Methods for reading the main Tirex configuration file (usually /etc/tirex/tirex.conf) and accessing the config options.</p> <h2>METHODS</h2> <h3>init($configfilename [,$prefix])</h3>
<p>Loads the given config file. Dies on failure. If $prefix is given, all keys are prepended with $prefix and a dot. Does not overwrite already loaded data.</p> <h3><b>dump_to_syslog()</b></h3>
<p>Dump config to syslog.</p> <h3>get($key [,$default [, $pattern]])</h3>
<p>Returns the value of config key $key, or $default if the value is unset.</p>
<p>If $pattern is available the value is checked against it. Will croak if it doesn't match.</p> <h3>get_int($key [,$default])</h3>
<p>Returns the value of config key $key as integer, or $default if the value is unset.</p>
