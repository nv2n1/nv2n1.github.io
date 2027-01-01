---
title: "update-crypto-policies(8)"
name: "update-crypto-policies"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-crypto-policies/"
description: "update-crypto-policies – manage the policies available to the various cryptographic back-ends."
---

<p>update-crypto-policies – manage the policies available to the various cryptographic back-ends.</p> <h2>SYNOPSIS</h2>
<pre><code>update-crypto-policies [COMMAND]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/8-update-crypto-policies/">update-crypto-policies</a>(8)</b> is used to set the policy applicable for the various cryptographic back-ends, such as SSL/TLS libraries. The policy aims to control the back-end default algorithm selections unless the application user configures them otherwise.</p>
<p>The available policies are described in the <b>crypto-policies(7)</b> manual page.</p>
<p>The desired system policy is selected in /etc/crypto-policies/config and this tool will generate the individual policy requirements for all back-ends that support such configuration. After this tool is called and all the affected applications are restarted, the administrator is assured that any application that utilizes the supported back-ends will follow the specified policy.</p>
<p>Note that the above assurance does apply to the extent that applications are configured to follow the default policy (the details vary on the back-end, see below for more information).</p>
<p>The generated back-end policies will be placed in /etc/crypto-policies/back-ends. Currently the supported back-ends (and directive scopes they respect) are:</p>

<p>•OpenSSL library (OpenSSL, SSL, TLS)</p>

<p>•Libkrb5 (krb5, kerberos)</p>

<p>•OpenSSH (OpenSSH, SSH)</p>

<p>•libssh (libssh, SSH)</p>
<p>Applications and languages which rely on any of these back-ends will follow the system policies as well. Examples are apache httpd, nginx, php, and others.</p>
<p>In general after changing the system crypto policies with the update-crypto-policies --set command it is recommended to restart the system for the effect to fully take place as the policy configuration files are loaded on application start-up. Otherwise applications started before the command was run need to be restarted to load the updated configuration.</p> <h2>COMMANDS</h2>
<p>The following commands are available in update-crypto-policies tool.</p>

<p>•--set: Sets the current policy and overwrites the config file.</p>

<p>•--show: Shows the currently applied crypto policy.</p>

<p>•--is-applied: Returns success if the currently configured policy in the config file was applied by running the update-crypto-policies.</p>

<p>•--check: Returns success if freshly generated configuration files match the current policy. The check will return failure if there is a manual modification of the back-end configuration files or a newer version of crypto-policies package is installed without running update-crypto-policies. This should not happen with system updates because update-crypto-policies is run implicitly there.</p> <h2>OPTIONS</h2>
<p>The following options are available in update-crypto-policies tool.</p>

<p>•--no-reload: By default this tool causes some running applications to reload the configured policy. This option skips the reloading.</p> <h2>APPLICATION SUPPORT</h2>
<p>Applications in the operating system that provide a default configuration file that includes a cryptographic policy string will be modified gradually to support these policies.</p>
<p>When an application provides a configuration file, the changes needed to utilize the system-wide policy are the following.</p>

<p>•Applications using OpenSSL: If an application allows the configuration of ciphersuite string, the special cipher string &quot;PROFILE=SYSTEM&quot; should replace any other cipher string. Applications which use the default library settings automatically adhere to the policy. Applications following the policy inherit the settings for cipher suite preference. By default the OpenSSL library reads a configuration file when it is initialized. If the application does not override loading of the configuration file, the policy also sets the minimum TLS protocol version and default cipher suite preference via this file. If the application is long-running such as the httpd server it has to be restarted to reload the configuration file after policy is changed. Otherwise the changed policy cannot take effect.</p>

<p>•Applications using libkrb5: No special treatment is required. Applications will follow the crypto policies by default. These applications inherit the settings for the permitted encryption types for tickets as well as the cryptographic key limits for the PKINIT protocol. A system-wide opt-out is available by deleting the /etc/krb5.conf.d/crypto-policies link.</p>

<p>•OpenSSH: Both server and client application inherits the cipher preferences, the key exchange algorithms as well as the GSSAPI key exchange algorithms. To opt-out from the policy for client, override the global ssh_config with a user-specific configuration in ~/.ssh/config. See <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5) for more information. To override some configuration option in server, use a drop-in directory /etc/ssh/sshd_config.d/ to create a file lexicographically preceding 05-redhat.conf which is currently including crypto policies configuration file.</p>

<p>•Applications using libssh: Both client and server applications using libssh will load the crypto policies by default. They inherit the ciphers, key exchange, message authentication, and signature algorithms preferences.</p> <h2>POLICY CONFIGURATION</h2>
<p>One of the supported policies should be set in /etc/crypto-policies/config and this script should be run afterwards.</p>
<p>In case of a parsing error no policies will be updated.</p> <h2>CUSTOM POLICIES</h2>
<p>The custom policies can take two forms. First form is a full custom policy file which is supported by the update-crypto-policies tool in the same way as the policies shipped along the tool in the package.</p>
<p>The second form can be called a subpolicy or policy modifier. This form modifies aspects of any base policy file by removing or adding algorithms or protocols. The subpolicies can be appended on the update-crypto-policies --set command line to the base policy separated by the : character. There can be multiple subpolicies appended. The resulting configuration is the same as if the policy and subpolicies were concatenated together.</p>
<p>Let’s suppose we have subpolicy NO-SHA1 that drops support for SHA1 hash and subpolicy GOST that enables support for the various algorithms specified in Russian GOST standards. You can set the DEFAULT policy with disabled SHA1 support and enabled GOST support by running the following command:</p>
<p>update-crypto-policies --set DEFAULT:NO-SHA1:GOST</p>
<p>This command generates and applies configuration that will be modification of the DEFAULT policy with changes specified in the NO-SHA1 and GOST subpolicies.</p> <h2>FILES</h2>
<p>/etc/crypto-policies/config</p>
<p>The file contains the system policy to be applied when update-crypto-policies is run without any arguments. It should contain a string of one of the policies listed in the <b>crypto-policies(7)</b> page (e.g., DEFAULT) or any custom policy name with subpolicies separated by the : character. The file is overwritten when update-crypto-policies --set is executed.</p>
<p>/etc/crypto-policies/back-ends</p>
<p>Contains the generated policies in separated files, and in a format readable by the supported back ends.</p>
<p>/etc/crypto-policies/local.d</p>
<p>Contains additional files to be appended to the generated policy files. The files present must adhere to $app-XXX.config file naming, where XXX is any arbitrary identifier. For example, to append a line to GnuTLS' generated policy, create a gnutls-extra-line.config file in local.d. This will be appended to the generated gnutls.config during update-crypto-policies. Please note that because the mechanism just appends a line to the back-end configuration the effect varies among the back-ends. For some of the back-ends the override fully replaces the original policy and for other back-ends the override might not be effective at all.</p>
<p>/etc/crypto-policies/state/current</p>
<p>The file contains the current system policy name with eventual subpolicies as of the last execution of the update-crypto-policies command.</p>
<p>/etc/crypto-policies/state/CURRENT.pol</p>
<p>The file contains the current system policy definition with all the modifications from eventual subpolicies applied and is written when the update-crypto-policies command is executed.</p> <h2>SEE ALSO</h2>
<p>crypto-policies(7)</p> <h2>AUTHOR</h2>
<p>Written by Nikos Mavrogiannopoulos.</p>
