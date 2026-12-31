---
title: "sssctl(8)"
name: "sssctl"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sssctl/"
description: "sssctl – SSSD control and status utility"
---

<p>sssctl – SSSD control and status utility</p> <h2>SYNOPSIS</h2>
<pre><code>sssctl COMMAND [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>sssctl</b> provides a simple and unified way to obtain information about SSSD status, such as active server, auto-discovered servers, domains and cached objects. In addition, it can manage SSSD data files for troubleshooting in such a way that is safe to manipulate while SSSD is running.</p> <h2>AVAILABLE COMMANDS</h2>
<p>To list all available commands run <b>sssctl</b> without any parameters. To print help for selected command run <b>sssctl COMMAND --help</b>.</p> <h2>COMMON OPTIONS</h2>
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
