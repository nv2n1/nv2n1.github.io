---
title: "kconfig-qconf(1)"
name: "kconfig-qconf"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kconfig-qconf/"
description: "kconfig-qconf – Standalone implementation of the Linux Kconfig parser"
---

<p>kconfig-qconf – Standalone implementation of the Linux Kconfig parser</p>

 <h2>SYNOPSIS</h2>
<pre><code>kconfig-qconf [options] &lt;KConfig_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The kconfig toolkit support the Kconfig language and implement the parser and the configuration support associated to the KConfig files respecting the Linux kernel KConfig convention.</p>

<p>At configuration time:</p>
<ul> <li>kconfig-mconf is based on ncurses (menuconfig)</li> <li>kconfig-conf is based on dialog (config)</li> <li>kconfig-gconf is based on GTK+ (gconfig)</li> <li>kconfig-qconf is based on QT (qconfig)  </li>
</ul>
<p>Associated tools:</p>
<dl> 
<dt>•</dt> 
<dd>kconfig-diff displays symbols diff between .config files   </dd>
</dl> <h2>OPTIONS</h2>
<p><b>--silentoldconfig</b> Only for kconfig-conf, reload a given .config and regenerate header and command files accordingly.</p>

<p><b>--allnoconfig</b> Set all boolean configuration to no.</p>

<p><b>--allyesconfig</b> Set all boolean configuration to yes.</p>

<p><b>--randconfig</b> Generates a random configuration.</p>

  <h2>Environment variables for '*config'</h2>
<p><b>KCONFIG_CONFIG</b></p>

<p>This environment variable can be used to specify a default kernel config file name to override the default name of &quot;.config&quot;.</p>

<p><b>KCONFIG_OVERWRITECONFIG</b></p>

<p>If you set KCONFIG_OVERWRITECONFIG in the environment, Kconfig will not break symlinks when .config is a symlink to somewhere else.</p>

<p><b>CONFIG_</b></p>

<p>If you set CONFIG_ in the environment, Kconfig will prefix all symbols with its value when saving the configuration, instead of using the default, &quot;CONFIG_&quot;.</p>
 <h2>Environment variables for '{allyes/allmod/allno/rand}config'</h2>
<p><b>KCONFIG_ALLCONFIG</b></p>

<p>The allyesconfig/allmodconfig/allnoconfig/randconfig variants can also use the environment variable KCONFIG_ALLCONFIG as a flag or a filename that contains config symbols that the user requires to be set to a specific value. If KCONFIG_ALLCONFIG is used without a filename where KCONFIG_ALLCONFIG == &quot;&quot; or KCONFIG_ALLCONFIG == &quot;1&quot;, &quot;make *config&quot; checks for a file named &quot;all{yes/mod/no/def/random}.config&quot; (corresponding to the *config command that was used) for symbol values that are to be forced. If this file is not found, it checks for a file named &quot;all.config&quot; to contain forced values.</p>

<p>This enables you to create &quot;miniature&quot; config (miniconfig) or custom config files containing just the config symbols that you are interested in. Then the kernel config system generates the full .config file, including symbols of your miniconfig file.</p>

<p>This 'KCONFIG_ALLCONFIG' file is a config file which contains (usually a subset of all) preset config symbols. These variable settings are still subject to normal dependency checks.</p>

<p>Examples: <br/> KCONFIG_ALLCONFIG=custom-notebook.config make allnoconfig or <br/> KCONFIG_ALLCONFIG=mini.config make allnoconfig or <br/> make KCONFIG_ALLCONFIG=mini.config allnoconfig</p>

<p>These examples will disable most options (allnoconfig) but enable or disable the options that are explicitly listed in the specified mini-config files.</p>
 <h2>Environment variables for 'randconfig'</h2>
<p><b>KCONFIG_SEED</b></p>

<p>You can set this to the integer value used to seed the RNG, if you want to somehow debug the behaviour of the kconfig parser/frontends. If not set, the current time will be used.</p>

<p><b>KCONFIG_PROBABILITY</b></p>

<p>This variable can be used to skew the probabilities. See /usr/share/doc/kconfig-frontends/kconfig.txt.gz.</p>

<p>Environment variables for 'silentoldconfig'</p>

<p><b>KCONFIG_NOSILENTUPDATE</b></p>

<p>If this variable has a non-blank value, it prevents silent kernel config updates (requires explicit updates).</p>

<p><b>KCONFIG_AUTOCONFIG</b></p>

<p>This environment variable can be set to specify the path name of the &quot;auto.conf&quot; file. Its default value is &quot;include/config/auto.conf&quot;.</p>

<p><b>KCONFIG_TRISTATE</b></p>

<p>This environment variable can be set to specify the path name of the &quot;tristate.conf&quot; file. Its default value is &quot;include/config/tristate.conf&quot;.</p>

<p><b>KCONFIG_AUTOHEADER</b></p>

<p>This environment variable can be set to specify the path name of the &quot;autoconf.h&quot; (header) file. Its default value is &quot;include/generated/autoconf.h&quot;.</p>

 <h2>HISTORY</h2>
<p>June 2017, Man page originally compiled by Philippe Thierry (phil at reseau-libre dot com)</p>
