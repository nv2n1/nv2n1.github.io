---

title: "osinfo-install-script(1)"
name: "osinfo-install-script"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osinfo-install-script/"
description: "osinfo-install-script – generate a script for automated installation"
---

<p>osinfo-install-script – generate a script for automated installation</p> <h2>SYNOPSIS</h2>
<pre><code>osinfo-install-script [OPTIONS...] MEDIA-FILE|OS-ID</code></pre><h2>DESCRIPTION</h2>
<p>Generate a script suitable for performing an automated installation of &quot;MEDIA_FILE&quot; or &quot;OS-ID&quot;. &quot;MEDIA_FILE&quot; should be a path to an installer or live media (typically an ISO file). &quot;OS-ID&quot; should be a URI identifying the operating system, or its short ID.</p>
<p>By default a script will be generated for a &quot;JEOS&quot; style install.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--profile=NAME</b></dt> 
<dd>Choose the installation script profile. Defaults to &quot;jeos&quot;, but can also be &quot;desktop&quot;, or a site specific profile name</dd> 
<dt><b>--installation-source=NAME</b></dt> 
<dd>Set the installation source to be used with the installation script. Defaults to &quot;media&quot;, but can also be &quot;network&quot;.</dd> 
<dt><b>--config=key=value</b></dt> 
<dd>Set the configuration parameter &quot;key&quot; to &quot;value&quot;.</dd> 
<dt><b>--config-file=config-file</b></dt> 
<dd>Set the configurations parameters according to the config-file passed. <p>Note that use of <b>--config-file</b> is strongly recommended if the user or admin passwords need to be set. Providing passwords directly using <b>--config=</b> is insecure as the password is visible to all processes and users on the same host.</p> </dd>
</dl> <h2>CONFIGURATION KEYS</h2>
<p>The following configuration keys are available</p>
<dl> 
<dt>&quot;hardware-arch&quot;</dt> 
<dd>The hardware architecture</dd> 
<dt>&quot;l10n-timezone&quot;</dt> 
<dd>The local timezone</dd> 
<dt>&quot;l10n-keyboard&quot;</dt> 
<dd>The local keyboard layout</dd> 
<dt>&quot;l10n-language&quot;</dt> 
<dd>The local language</dd> 
<dt>&quot;admin-password&quot;</dt> 
<dd>The administrator password This option has been deprecated, use <b>--config-file</b> for setting the admin password.</dd> 
<dt>&quot;user-password&quot;</dt> 
<dd>The user password This option has been deprecated, use <b>--config-file</b> for setting the user password.</dd> 
<dt>&quot;user-login&quot;</dt> 
<dd>The user login name</dd> 
<dt>&quot;user-realname&quot;</dt> 
<dd>The user real name</dd> 
<dt>&quot;user-autologin&quot;</dt> 
<dd>Whether to automatically login the user</dd> 
<dt>&quot;user-admin&quot;</dt> 
<dd>Whether to give the user administrative privileges</dd> 
<dt>&quot;reg-product-key&quot;</dt> 
<dd>The software registration key</dd> 
<dt>&quot;reg-login&quot;</dt> 
<dd>The software registration user login</dd> 
<dt>&quot;reg-password&quot;</dt> 
<dd>The software registration user password</dd>
</dl> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The configuration file must consist in a file which contains a &quot;install-script&quot; group and, under this group, &quot;key&quot;=&quot;value&quot; pairs, as shown below:</p>

<pre>  [install-script]
  l10n-timezone=GMT
  l10n-keyboard=uk
  l10n-language=en_GB
  admin-password=123456
  user-login=berrange
  user-password=123456
  user-realname=&quot;Daniel P Berrange&quot;
</pre> <h2>EXAMPLE USAGE</h2>
<p>The following usages generate a Fedora 30 kickstart script:</p>

<pre>  # osinfo-install-script \
         --profile jeos \
         --config-file /path/to/config/file \
         fedora30
  # osinfo-install-script \
         --profile jeos \
         --config l10n-timezone=GMT \
         --config l10n-keyboard=uk \
         --config l10n-language=en_GB \
         --config admin-password=123456 \
         --config user-login=berrange \
         --config user-password=123456 \
         --config user-realname=&quot;Daniel P Berrange&quot; \
         fedora30
</pre> <h2>EXIT STATUS</h2>
<p>The exit status will be 0 if an install script is generated, or 1 on error</p> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012 Red Hat, Inc.</p> <h2>LICENSE</h2>
<p>&quot;osinfo-install-script&quot; is distributed under the termsof the GNU LGPL v2 license. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p>
