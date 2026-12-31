---
title: "sss_override(8)"
name: "sss_override"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sss_override/"
description: "sss_override – create local overrides of user and group attributes"
---

<p>sss_override – create local overrides of user and group attributes</p> <h2>SYNOPSIS</h2>
<pre><code>sss_override COMMAND [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sss_override</b> enables to create a client-side view and allows to change selected values of specific user and groups. This change takes effect only on local machine.</p>
<p>Overrides data are stored in the SSSD cache. If the cache is deleted, all local overrides are lost. Please note that after the first override is created using any of the following <i>user-add</i>, <i>group-add</i>, <i>user-import</i> or <i>group-import</i> command. SSSD needs to be restarted to take effect. <i>sss_override</i> prints message when a restart is required.</p>
<p><i>NOTE:</i> The options provided in this man page only work with “ldap” and “AD” “ id_provider”. IPA overrides can be managed centrally on the IPA server.</p> <h2>AVAILABLE COMMANDS</h2>
<p>Argument <i>NAME</i> is the name of original object in all commands. It is not possible to override <i>uid</i> or <i>gid</i> to 0.</p>
<p><b>user-add</b> <i>NAME</i> [<b>-n,--name</b> NAME] [<b>-u,--uid</b> UID] [<b>-g,--gid</b> GID] [<b>-h,--home</b> HOME] [<b>-s,--shell</b> SHELL] [<b>-c,--gecos</b> GECOS] [<b>-x,--certificate</b> BASE64 ENCODED CERTIFICATE]</p>
<p>Override attributes of an user. Please be aware that calling this command will replace any previous override for the (NAMEd) user.</p>
<p><b>user-del</b> <i>NAME</i></p>
<p>Remove user overrides. However be aware that overridden attributes might be returned from memory cache. Please see SSSD option <i>memcache_timeout</i> for more details.</p>
<p><b>user-find</b> [<b>-d,--domain</b> DOMAIN]</p>
<p>List all users with set overrides. If <i>DOMAIN</i> parameter is set, only users from the domain are listed.</p>
<p><b>user-show</b> <i>NAME</i></p>
<p>Show user overrides.</p>
<p><b>user-import</b> <i>FILE</i></p>
<p>Import user overrides from <i>FILE</i>. Data format is similar to standard passwd file. The format is:</p><p>original_name:name:uid:gid:gecos:home:shell:base64_encoded_certificate</p>
<p>where original_name is original name of the user whose attributes should be overridden. The rest of fields correspond to new values. You can omit a value simply by leaving corresponding field empty.</p>
<p>Examples:</p>
<p>ckent:superman::::::</p>
<p>ckent@krypton.com::501:501:Superman:/home/earth:/bin/bash:</p> <p><b>user-export</b> <i>FILE</i></p>
<p>Export all overridden attributes and store them in <i>FILE</i>. See <i>user-import</i> for data format.</p>
<p><b>group-add</b> <i>NAME</i> [<b>-n,--name</b> NAME] [<b>-g,--gid</b> GID]</p>
<p>Override attributes of a group. Please be aware that calling this command will replace any previous override for the (NAMEd) group.</p>
<p><b>group-del</b> <i>NAME</i></p>
<p>Remove group overrides. However be aware that overridden attributes might be returned from memory cache. Please see SSSD option <i>memcache_timeout</i> for more details.</p>
<p><b>group-find</b> [<b>-d,--domain</b> DOMAIN]</p>
<p>List all groups with set overrides. If <i>DOMAIN</i> parameter is set, only groups from the domain are listed.</p>
<p><b>group-show</b> <i>NAME</i></p>
<p>Show group overrides.</p>
<p><b>group-import</b> <i>FILE</i></p>
<p>Import group overrides from <i>FILE</i>. Data format is similar to standard group file. The format is:</p><p>original_name:name:gid</p>
<p>where original_name is original name of the group whose attributes should be overridden. The rest of fields correspond to new values. You can omit a value simply by leaving corresponding field empty.</p>
<p>Examples:</p>
<p>admins:administrators:</p>
<p>Domain Users:Users:501</p> <p><b>group-export</b> <i>FILE</i></p>
<p>Export all overridden attributes and store them in <i>FILE</i>. See <i>group-import</i> for data format.</p> <h2>COMMON OPTIONS</h2>
<p>Those options are available with all commands.</p>
<p><b>--debug</b> <i>LEVEL</i></p>
<p>SSSD supports two representations for specifying the debug level. The simplest is to specify a decimal value from 0-9, which represents enabling that level and all lower-level debug messages. The more comprehensive option is to specify a hexadecimal bitmask to enable or disable specific levels (such as if you wish to suppress a level).</p><p>Currently supported debug levels:</p>
<p><i>0</i>, <i>0x0010</i>: Fatal failures. Anything that would prevent SSSD from starting up or causes it to cease running.</p>
<p><i>1</i>, <i>0x0020</i>: Critical failures. An error that doesn't kill SSSD, but one that indicates that at least one major feature is not going to work properly.</p>
<p><i>2</i>, <i>0x0040</i>: Serious failures. An error announcing that a particular request or operation has failed.</p>
<p><i>3</i>, <i>0x0080</i>: Minor failures. These are the errors that would percolate down to cause the operation failure of 2.</p>
<p><i>4</i>, <i>0x0100</i>: Configuration settings.</p>
<p><i>5</i>, <i>0x0200</i>: Function data.</p>
<p><i>6</i>, <i>0x0400</i>: Trace messages for operation functions.</p>
<p><i>7</i>, <i>0x1000</i>: Trace messages for internal control functions.</p>
<p><i>8</i>, <i>0x2000</i>: Contents of function-internal variables that may be interesting.</p>
<p><i>9</i>, <i>0x4000</i>: Extremely low-level tracing information.</p>
<p><i>10</i>, <i>0x10000</i>: Even more low-level libldb tracing information. Almost never really required.</p>
<p>To log required bitmask debug levels, simply add their numbers together as shown in following examples:</p>
<p><i>Example</i>: To log fatal failures, critical failures, serious failures and function data use 0x0270.</p>
<p><i>Example</i>: To log fatal failures, configuration settings, function data, trace messages for internal control functions use 0x1310.</p>
<p><i>Note</i>: The bitmask format of debug levels was introduced in 1.7.0.</p>
<p><i>Default</i>: 0x0070 (i.e. fatal, critical and serious failures; corresponds to setting 2 in decimal notation)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sssd/">sssd</a></b>(8), <b><a href="/docs/linux/man/5-sssd-conf/">sssd.conf</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ldap/">sssd-ldap</a></b>(5), <b>sssd-ldap-attributes</b>(5), <b><a href="/docs/linux/man/5-sssd-krb5/">sssd-krb5</a></b>(5), <b><a href="/docs/linux/man/5-sssd-simple/">sssd-simple</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ipa/">sssd-ipa</a></b>(5), <b><a href="/docs/linux/man/5-sssd-ad/">sssd-ad</a></b>(5), <b>sssd-idp</b>(5), <b><a href="/docs/linux/man/5-sssd-sudo/">sssd-sudo</a></b>(5), <b>sssd-session-recording</b>(5), <b><a href="/docs/linux/man/8-sss_cache/">sss_cache</a></b>(8), <b><a href="/docs/linux/man/8-sss_debuglevel/">sss_debuglevel</a></b>(8), <b><a href="/docs/linux/man/8-sss_obfuscate/">sss_obfuscate</a></b>(8), <b><a href="/docs/linux/man/8-sss_seed/">sss_seed</a></b>(8), <b><a href="/docs/linux/man/8-sssd_krb5_locator_plugin/">sssd_krb5_locator_plugin</a></b>(8), <b><a href="/docs/linux/man/1-sss_ssh_authorizedkeys/">sss_ssh_authorizedkeys</a></b>(1), <b>sss_ssh_knownhosts</b>(1), <b><a href="/docs/linux/man/5-sssd-ifp/">sssd-ifp</a></b>(5), <b><a href="/docs/linux/man/8-pam_sss/">pam_sss</a></b>(8). <b><a href="/docs/linux/man/5-sss_rpcidmapd/">sss_rpcidmapd</a></b>(5) <b>sssd-systemtap</b>(5)</p> <h2>AUTHORS</h2>
<p><b>The SSSD upstream - https://github.com/SSSD/sssd/</b></p>
