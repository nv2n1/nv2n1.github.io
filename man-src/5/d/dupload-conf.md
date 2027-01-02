---
title: "dupload.conf(5)"
name: "dupload-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dupload-conf/"
description: "dupload.conf – configuration file for dupload"
---

<p>dupload.conf – configuration file for dupload</p> <h2>DESCRIPTION</h2>
<p>The configuration file is rather straight forward Perl code as it is included by the <b>dupload</b> script via &quot;do $config&quot;. <i>The config file</i> <i>is read as Perl code!</i></p>
<p>Any <b>dupload.conf</b> must begin with &quot;package config;&quot; because &quot;config&quot; is the namespace expected by <b>dupload</b>.</p>
<p>For examples of the configuration please refer to the global configuration file <i>/etc/dupload.conf</i>.</p>
<p>It contains associative arrays, each indexed by the nickname (see <b>--to</b> option of <b>dupload</b>), for the following items:</p>
<dl> 
<dt><b>fqdn</b> [required]</dt> 
<dd>The fully qualified domain name (FQDN) of the nickname. <p>For the <b>copy</b> method, this option is ignored and the local FQDN will be used instead.</p> </dd> 
<dt><b>method</b> [optional]</dt> 
<dd>The transfer method. The available methods are:</dd>
</dl> <ul> <li><b>ftp</b> (default)</li> <li><b>http</b> (since 2.9.9)</li> <li><b>https</b> (since 2.9.9)</li> <li><b>scp</b> (since 1.8)</li> <li><b>scpb</b> (since 1.17)</li> <li><b>rsync</b> (over SSH; since 2.4.1)</li> <li><b>copy</b> (local filesystem; since 2.9.0)</li>
</ul> <p>If you are using an upload queue, use <b>ftp</b> because it is fast. If you are using an authenticated host, <b>always</b> use <b>https</b>, or one of <b>scp</b> or <b>rsync</b> via SSH, because <b>ftp</b> transmits the password in clear text.</p>
<p>For <b>scp</b> and <b>rsync</b> to work properly, you have to setup the remote and local host to establish a ssh/slogin connection using <i>.shosts/.rhosts</i> or the files in <i>~/.ssh/</i>. If you do not want or cannot do that, you may find the <b>scpb</b> more convenient since it uploads in batch, reducing the number of password prompts.</p>
<p>The only major caveat of the <b>rsync</b> and <b>scpb</b> options is that the files are processed in a batch mode, i.e. not separately, so in case of an error <b>dupload</b> will not be able to detect which part of the transfer failed, and just delete the <b>.upload</b> file completely.</p> <dl> 
<dt><b>login</b> [optional]</dt> 
<dd>The account name used to log into the remote host. For <b>ftp</b> the default is <b>anonymous</b>, which should work with firewall logins too. For <b>scp</b>, <b>scpb</b> and <b>rsync</b> the default is delegated to SSH and its own configuration. For <b>http</b> and <b>https</b> there is no default.</dd> 
<dt><b>passwordcmd</b> [optional] (since 2.9.9)</dt> 
<dd>The command to retrieve a password. It is expected to output the password on stdout. <p>If this option has not been specified, and the <b>secret-tool</b> program is installed, the following command will be used to retrieve the password from a system secrets store via the Secret Service interface:</p> <p> <br/> <b>secret-tool lookup host </b><i>host</i><b> user </b><i>user</i><b> service dupload</b></p> <p>If the command fails, then the password will be requested from a prompt.</p> </dd> 
<dt><b>password</b> [optional]</dt> 
<dd>The FTP password for anonymous logins.</dd> 
<dt><b>filemode</b> [optional] (since 2.9.1)</dt> 
<dd>The destination files mode, in octal. If the value is <b>undef</b>, the mode will not be modified. The default is <b>0644</b>.</dd> 
<dt><b>incoming</b> [required]</dt> 
<dd>Incoming directory, the directory we try to upload to.</dd> 
<dt><b>queuedir</b> [optional]</dt> 
<dd>The directory we move the uploaded files to (after successful upload to <i>incoming</i>. Usually necessary only with some special upload queues.</dd> 
<dt><b>keyrings</b> [optional] (since 2.12.0)</dt> 
<dd>The list of OpenPGP keyrings containing OpenPGP certificates that are used to verify signatures allowed for uploads to this host. Used by the OpenPGP verification hook.</dd> 
<dt><b>distallowlist</b> [optional] (since 2.9.6)</dt> 
<dd>The regex of the distributions allowed for this host. This check is done against the <b>Distribution</b> field in the <i>.changes</i> file.</dd> 
<dt><b>distblocklist</b> [optional] (since 2.9.6)</dt> 
<dd>The regex of the distributions blocked for this host. This check is done against the <b>Distribution</b> field in the <i>.changes</i> file.</dd> 
<dt><b>mail</b> [optional] (since 2.9.9)</dt> 
<dd>The email addresses (&quot;to&quot; and &quot;cc&quot;) where the announcement about the upload for the &quot;match&quot; distribution should be sent. <p>This is an array of hashes with the following keys:</p> </dd>
</dl> <dl> 
<dt><b>match</b> [required]</dt> 
<dd>The regex of the distribution that needs to match to send an announcement.</dd> 
<dt><b>to</b> [required]</dt> 
<dd>Email address where the announcement about the packages is sent.</dd> 
<dt><b>cc</b> [optional]</dt> 
<dd>Email address where to send a copy address of the announcement.</dd>
</dl> 
<dl> 
<dt><b>fullname</b> [optional]</dt> 
<dd>Your full name, one that should appear in the announcement. <p>If you leave this setting empty, the default will depend on your mail system. Usually the full name will be copied from the GCOS field in <i>/etc/passwd</i>.</p> </dd> 
<dt><b>visibleuser</b> [optional]</dt> 
<dd>Your username that should appear in the announcement. Defaults to getlogin().</dd> 
<dt><b>visiblename</b> [optional]</dt> 
<dd>The host/domain name that appears as the part to the right of the <b>@</b> character in the <i>from</i>-part of the announcement. Defaults to the value your local MTA likes.</dd> 
<dt><b>passive</b> [optional] (since 2.0)</dt> 
<dd>Set the passive mode for FTP transfers. Since <b>dupload</b> uses Net::FTP, you can also use the environment variable <b>FTP_PASSIVE</b>.</dd> 
<dt><b>options</b> [optional] (since 2.6.3.1)</dt> 
<dd>An array reference containing option strings (since 2.10.2), that will be added verbatim to the command line of any <b>scp</b> or <b>rsync</b> calls done. <p>For backwards compatibility it can also be specified as a scalar string, but this usage is discouraged and will be deprecated in the future.</p> </dd> 
<dt><b>dinstall_runs</b> [optional] (since 2.1)</dt> 
<dd>Tells <b>dupload</b> that the remote host runs dinstall (or equivalent) so that <b>dupload</b> will not send a duplicate announcement mail. The default is 0 (false), set it to 1 to enable it.</dd> 
<dt><b>archive</b> [optional] (since 2.0)</dt> 
<dd>If set to 0 (false), adds a <b>X-No-Archive: yes</b> header in the announcement. The default is 1 (true).</dd>
</dl>
<p>The configuration files also contain the following global variables:</p>
<dl> 
<dt><b>default_host</b> [optional] (since 2.1)</dt> 
<dd>The default host to upload to. The default value of this variable is set depending on the current vendor, but if there is no configuration for that vendor it will be left unset.</dd> 
<dt><b>mta</b> [optional] (since 2.9.8)</dt> 
<dd>The pathname to a <b>sendmail</b> compatible <i>MTA</i>. The MTA specified must support the <b>-f</b> option to set the envelope sender address, and the <b>-F</b> option to set the sender's full name. The default is <i>/usr/sbin/sendmail</i>.</dd> 
<dt><b>no_parentheses_to_fullname</b> [optional] (since 2.1)</dt> 
<dd>Prevents <b>dupload</b> to add parentheses around the full name when making mail announcements. Default is 0 (false), set it to 1 to enable it.</dd>
</dl> <h2>HOOKS</h2>
<p>Hooks are a powerful way to add actions which will be run before or after a dupload (like the preinst and postinst script of <b>dpkg</b>).</p>
<p>You have two sorts of hooks: pre-upload and post-upload. Both are simple shell commands (executed by &quot;sh -c&quot; so you can use any shell tricks). Pre-uploads are always run (even in dry mode) and stop <b>dupload</b> if they fail (failure being measured by the hook's exit status). Post-uploads are only run when you are not in dry mode and only if the uploading succeeded.</p>
<p>Hooks get information about themselves and the nickname acted on through the environment (since 2.10.0), with several matching the configuration options for the current nickname:</p>
<dl> 
<dt>DUPLOAD_HOOK</dt> 
<dd>The hook category.</dd> 
<dt>DUPLOAD_HOST</dt> 
<dd>The host nickname.</dd> 
<dt>DUPLOAD_METHOD</dt> 
<dd>Same as the <b>method</b> option.</dd> 
<dt>DUPLOAD_FQDN</dt> 
<dd>Same as the <b>fqdn</b> option.</dd> 
<dt>DUPLOAD_LOGIN</dt> 
<dd>Same as the <b>login</b> option.</dd> 
<dt>DUPLOAD_INCOMING</dt> 
<dd>Same as the <b>incomingdir</b> option.</dd> 
<dt>DUPLOAD_QUEUEDIR</dt> 
<dd>Same as the <b>queuedir</b> option.</dd> 
<dt>DUPLOAD_KEYRINGS</dt> 
<dd>Same as the <b>keyrings</b> option.</dd> 
<dt>DUPLOAD_SSH_OPTIONS</dt> 
<dd>Same as the <b>options</b> option.</dd> 
<dt>DUPLOAD_FTP_PASSIVE</dt> 
<dd>Same as the <b>queuedir</b> option.</dd>
</dl>
<p>Both sorts of hooks are run for a given category: <b>changes</b>, <b>sourcepackage</b>, <b>package</b>, <b>file</b>, <b>deb</b> and <b>host</b>.</p>
<dl> 
<dt>changes</dt> 
<dd>This hook is run once per <i>changes</i> file (given as an argument to <b>dupload</b>) with the filename as its parameter.</dd> 
<dt>sourcepackage</dt> 
<dd>This hook is run once per <i>changes</i> file with the source package name and its version as its two parameters.</dd> 
<dt>package</dt> 
<dd>This hook is run once per binary package (a <i>deb</i> file) with the package name and its version as its two parameters.</dd> 
<dt>file</dt> 
<dd>This hook is run once per uploaded file, with the file name as its parameter.</dd> 
<dt>deb</dt> 
<dd>This hook is run once per binary package (a <i>deb</i> file) with the filename as its parameter.</dd> 
<dt>host (since 2.10.0)</dt> 
<dd>This hook is run once before any other pre hook and after any post hook, with the host name as its parameter.</dd>
</dl> <h3>Syntax</h3>
<p>Hooks are defined in two Perl hashes, %preupload and %postupload, each indexed by category. In addition to the global hashes, each host entry has two fields with the same names, for the host-specific hooks.</p>
<p>Hooks are defined as array references with each item executed in sequence.</p>
<p>The shell command will be substituted first: %1 will be replace by the first argument, etc.</p> <h3>Per-host or global hooks</h3>
<p>Hooks can be global (for all the hosts) or can be for a specific host. Host specific hooks override the global ones for each category.</p> <h3>Examples</h3>
<p>This one runs <b>lintian</b> before uploading. It is global and guarantees that you will always upload lintian-clean packages (thanks to <b>lintian</b> return status).</p>

<pre>     $preupload{'deb'} = [ 'lintian -v -i %1' ];
</pre>
<p>This one just display the name and versions of successfully uploaded packages.</p>

<pre>     $postupload{'package'} = [ 'echo PACKAGE %1 %2 uploaded' ];
</pre>
<p>Unlike the two others, this one is specific to one host, <i>debian-ssh</i>, and overrides the default global hook in charge of checking the OpenPGP signatures:</p>

<pre>     $cfg{'debian-ssh'}{preupload}{'changes'} = [ 'echo Uploading %1' ];
</pre> <h2>FILES</h2>
<dl> 
<dt><i>/etc/dupload.conf</i></dt> 
 
<dt><i>~/.dupload.conf</i></dt> 
 
<dt><b>--configfile</b> <i>config-file</i></dt> 
<dd>The configuration files are loaded if available in the order listed, overriding previous files.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FTP_FIREWALL</b></dt> 
 
<dt><b>FTP_PASSIVE</b></dt> 
<dd>Those of Net::FTP for the <b>ftp</b> method.</dd> 
<dt><b>http_proxy</b> or <b>HTTP_PROXY</b></dt> 
 
<dt><b>https_proxy</b> or <b>HTTPS_PROXY</b></dt> 
 
<dt><b>all_proxy</b> or <b>ALL_PROXY</b></dt> 
 
<dt><b>no_proxy</b></dt> 
 
<dt><b>REQUEST_METHOD</b></dt> 
<dd>Those of HTTP::Tiny for the <b>http</b> and <b>https</b> methods.</dd>
</dl>
