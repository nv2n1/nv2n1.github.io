---

title: "sa-update(1)"
name: "sa-update"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sa-update/"
description: "sa-update – automate SpamAssassin rule updates"
---

<p>sa-update – automate SpamAssassin rule updates</p> <h2>SYNOPSIS</h2>
<p>sa-update [options]</p><p>Options:</p><pre><code>  --channel channel       Retrieve updates from this channel
                          Use multiple times for multiple channels
  --channelfile file      Retrieve updates from the channels in the file
  --checkonly             Check for update availability, do not install
  --install file          Install updates directly from this file. Signature
                          verification will use "file.asc", or "file.sha512"
                          or "file.sha256".
  --allowplugins          Allow updates to load plugin code (DANGEROUS)
  --gpgkey key            Trust the key id to sign releases
                          Use multiple times for multiple keys
  --gpgkeyfile file       Trust the key ids in the file to sign releases
  --gpghomedir path       Store the GPG keyring in this directory
  --gpg and --nogpg       Use (or do not use) GPG to verify updates
                          (--gpg is assumed by use of the above
                          --gpgkey and --gpgkeyfile options)
  --import file           Import GPG key(s) from file into sa-update's
                          keyring. Use multiple times for multiple files
  --updatedir path        Directory to place updates, defaults to the
                          SpamAssassin site rules directory
                          (default: /var/lib/spamassassin/4.000003)
  --refreshmirrors        Force the MIRRORED.BY file to be updated
  --forcemirror url       Use a specific mirror instead of downloading from
                          official mirrors
  --httputil util         Force used download tool. By default first found
                          from these is used: curl, wget, fetch, lwp
  --score-multiplier x.x  Adjust all scores from update channel, multiply
                          with given value (integer or float).
  --score-limit x.x       Adjust all scores from update channel, limit
                          to given value (integer or float). Limiting
                          is done after possible multiply operation.
  -D, --debug [area=n,...]  Print debugging messages
  -v, --verbose           Be verbose, like print updated channel names;
                          For more verbosity specify multiple times
  -V, --version           Print version
  -h, --help              Print usage message
  -4                      Force using the inet protocol (IPv4), not inet6
  -6                      Force using the inet6 protocol (IPv6), not inet</code></pre><h2>DESCRIPTION</h2>
<p>sa-update automates the process of downloading and installing new rules and configuration, based on channels. The default channel is <i>updates.spamassassin.org</i>, which has updated rules since the previous release.</p>
<p>NOTE: channel names are domain names, but DO NOT typically have any DNS records other than (maybe) NS records. There is a tree of records below that name which denote the SpamAssassin version and resolve that name to the version number of the latest rules, e.g. to find the latest update version number for SpamAssassin v4.0.0:</p>

<pre>  $ host -t txt 0.0.4.updates.spamassassin.org 
  0.0.4.updates.spamassassin.org is an alias for 3.3.3.updates.spamassassin.org.
  3.3.3.updates.spamassassin.org descriptive text &quot;1907730&quot;
</pre>
<p>That also illuminates the fact that the current ruleset is supposed to be backward-compatible to v3.3.3.</p>
<p>Update archives are verified using GPG signatures by default. If GPG is disabled (not recommended), file integrity is checked with SHA512 or SHA256 checksums.</p>
<p>Note that &quot;sa-update&quot; will not restart &quot;spamd&quot; or otherwise cause a scanner to reload the now-updated ruleset automatically. Instead, &quot;sa-update&quot; is typically used in something like the following manner:</p>

<pre>        sa-update &amp;&amp; /etc/init.d/spamassassin reload
</pre>
<p>This works because &quot;sa-update&quot; only returns an exit status of 0 if it has successfully downloaded and installed an updated ruleset.</p>
<p>The program sa-update uses the underlying operating system umask for the updated rule files it installs. You may wish to run sa-update from a script that sets the umask prior to calling sa-update. For example:</p>

<pre>        #!/bin/sh
        umask 022
        sa-update
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--channel</b></dt> 
<dd>sa-update can update multiple channels at the same time. By default, it will only access &quot;updates.spamassassin.org&quot;, but more channels can be specified via this option. If there are multiple additional channels, use the option multiple times, once per channel. i.e.:  <pre>        sa-update --channel foo.example.com --channel bar.example.com
    </pre> </dd> 
<dt><b>--channelfile</b></dt> 
<dd>Similar to the <b>--channel</b> option, except specify the additional channels in a file instead of on the commandline. This is useful when there are a lot of additional channels.</dd> 
<dt><b>--checkonly</b></dt> 
<dd>Only check if an update is available, don't actually download and install it. The exit code will be 0 or 1 as described below.</dd> 
<dt><b>--install</b></dt> 
<dd>Install updates &quot;offline&quot;, from the named tar.gz file, instead of performing DNS lookups and HTTP invocations. <p>Files named <b>file</b>.asc, <b>file</b>.sha512, or <b>file</b>.sha256 will be used for GPG signature, and the SHA256 and SHA512 checksums, respectively. The filename provided must contain a version number of at least 3 digits, which will be used as the channel's update version number.</p> <p>Multiple <b>--channel</b> switches cannot be used with <b>--install</b>. To install multiple channels from tarballs, run &quot;sa-update&quot; multiple times with different <b>--channel</b> and <b>--install</b> switches, e.g.:</p>  <pre>        sa-update --channel foo.example.com --install foo-34958.tgz
        sa-update --channel bar.example.com --install bar-938455.tgz
    </pre> </dd> 
<dt><b>--allowplugins</b></dt> 
<dd>Allow downloaded updates to activate plugins. The default is not to activate plugins; any &quot;loadplugin&quot; or &quot;tryplugin&quot; lines will be commented in the downloaded update rules files. <p>You should never enable this for 3rd party update channels, since plugins can execute unrestricted code on your system, even possibly as root! This includes spamassassin official updates, which have no need to include running code.</p> <p>Use --reallyallowplugins option to bypass warnings and make it work.</p> </dd> 
<dt><b>--gpg</b>, <b>--nogpg</b></dt> 
<dd>sa-update by default will verify update archives by use of GPG signature. <p>If you wish to skip GPG verification (very unsafe), you can use the <b>--nogpg</b> option to disable its use. Use of the following gpgkey-related options will override <b>--nogpg</b> and keep GPG verification enabled.</p> <p>If GPG is disabled, only SHA512 or SHA256 checksums are used to verify whether or not the downloaded archive has been corrupted, but it does not offer any form of security regarding whether or not the downloaded archive is legitimate (aka: non-modifed by evildoers).</p> <p>Note: Only GnuPG is supported (ie: not any other PGP software).</p> </dd> 
<dt><b>--gpgkey</b></dt> 
<dd>sa-update has the concept of &quot;release trusted&quot; GPG keys. When an archive is downloaded and the signature verified, sa-update requires that the signature be from one of these &quot;release trusted&quot; keys or else verification fails. This prevents third parties from manipulating the files on a mirror, for instance, and signing with their own key. <p>By default, sa-update trusts key ids &quot;24F434CE&quot; and &quot;5244EC45&quot;, which are the standard SpamAssassin release key and its sub-key. Use this option to trust additional keys. See the <b>--import</b> option for how to add keys to sa-update's keyring. For sa-update to use a key it must be in sa-update's keyring and trusted.</p> <p>For multiple keys, use the option multiple times. i.e.:</p>  <pre>        sa-update --gpgkey E580B363 --gpgkey 298BC7D0
    </pre> <p>Note: use of this option automatically enables GPG verification.</p> </dd> 
<dt><b>--gpgkeyfile</b></dt> 
<dd>Similar to the <b>--gpgkey</b> option, except specify the additional keys in a file instead of on the commandline. This is extremely useful when there are a lot of additional keys that you wish to trust.</dd> 
<dt><b>--gpghomedir</b></dt> 
<dd>Specify a directory path to use as a storage area for the &quot;sa-update&quot; GPG keyring. By default, this is  <pre>        /etc/spamassassin/sa-update-keys
    </pre> </dd> 
<dt><b>--import</b></dt> 
<dd>Use to import GPG key(s) from a file into the sa-update keyring which is located in the directory specified by <b>--gpghomedir</b>. Before using channels from third party sources, you should use this option to import the GPG key(s) used by those channels. You must still use the <b>--gpgkey</b> or <b>--gpgkeyfile</b> options above to get sa-update to trust imported keys. <p>To import multiple keys, use the option multiple times. i.e.:</p>  <pre>        sa-update --import channel1-GPG.KEY --import channel2-GPG.KEY
    </pre> <p>Note: use of this option automatically enables GPG verification.</p> </dd> 
<dt><b>--refreshmirrors</b></dt> 
<dd>Force the list of sa-update mirrors for each channel, stored in the MIRRORED.BY file, to be updated. By default, the MIRRORED.BY file will be cached for up to 7 days after each time it is downloaded.</dd> 
<dt><b>--forcemirror</b></dt> 
<dd>Force the download from a specific host instead of relying on mirrors listed in MIRRORED.BY.</dd> 
<dt><b>--updatedir</b></dt> 
<dd>By default, &quot;sa-update&quot; will use the system-wide rules update directory:  <pre>        /var/lib/spamassassin/4.000003
    </pre> <p>If the updates should be stored in another location, specify it here.</p> <p>Note that use of this option is not recommended; if you're just using sa-update to download updated rulesets for a scanner, and sa-update is placing updates in the wrong directory, you probably need to rebuild SpamAssassin with different &quot;Makefile.PL&quot; arguments, instead of overriding sa-update's runtime behaviour.</p> </dd> 
<dt><b>-D</b> [<i>area,...</i>], <b>--debug</b> [<i>area,...</i>]</dt> 
<dd>Produce debugging output. If no areas are listed, all debugging information is printed. Diagnostic output can also be enabled for each area individually; <i>area</i> is the area of the code to instrument. For example, to produce diagnostic output on channel, gpg, and http, use:  <pre>        sa-update -D channel,gpg,http
    </pre> <p>For more information about which areas (also known as channels) are available, please see the documentation at &lt;https://wiki.apache.org/spamassassin/DebugChannels&gt;.</p> </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print sa-update version and exit.</dd>
</dl> <h2>EXIT CODES</h2>
<p>In absence of a --checkonly option, an exit code of 0 means: an update was available, and was downloaded and installed successfully. If --checkonly was specified, an exit code of 0 means: an update was available.</p>
<p>An exit code of 1 means no fresh updates were available.</p>
<p>An exit code of 2 means that at least one update is available but that a lint check of the site pre files failed. The site pre files must pass a lint check before any updates are attempted.</p>
<p>An exit code of 3 means that at least one update succeeded while other channels failed. If using sa-compile, you should proceed with it.</p>
<p>An exit code of 4 or higher, indicates that errors occurred while attempting to download and extract updates, and no channels were updated.</p> <h2>SEE ALSO</h2>
<p><b>Mail::SpamAssassin</b>(3) <b>Mail::SpamAssassin::Conf</b>(3) <b><a href="/docs/linux/man/1-spamassassin/">spamassassin</a></b>(1) <b><a href="/docs/linux/man/1-spamd/">spamd</a></b>(1) &lt;https://wiki.apache.org/spamassassin/RuleUpdates&gt;</p> <h2>PREREQUISITES</h2>
<p>&quot;Mail::SpamAssassin&quot;</p> <h2>BUGS</h2>
<p>See &lt;https://bz.apache.org/SpamAssassin/&gt;</p> <h2>AUTHORS</h2>
<p>The Apache SpamAssassin(tm) Project &lt;https://spamassassin.apache.org/&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>SpamAssassin is distributed under the Apache License, Version 2.0, as described in the file &quot;LICENSE&quot; included with the distribution.</p>
<p>Copyright (C) 2015 The Apache Software Foundation</p>
