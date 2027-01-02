---
title: "debsecan(1)"
name: "debsecan"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debsecan/"
description: "debsecan – Debian Security Analyzer"
---

<p>debsecan – Debian Security Analyzer</p> <h2>SYNOPSIS</h2>
<pre><code>debsecan options...</code></pre><h2>DESCRIPTION</h2>
<p><b>debsecan</b> analyzes the list of installed packages on the current host and reports vulnerabilities found on the system.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--suite <i>count</i></b></dt> 
<dd>Choose a specific suite. <b>debsecan</b> produces more informative output (including obsolete packages) if the correct suite is specified. The release code name has to be used (&quot;sid&quot;), not the temporal name (&quot;unstable&quot;).</dd> 
<dt><b>--whitelist <i>file</i></b></dt> 
<dd>Change the name of the whitelist file.</dd> 
<dt><b>--add-whitelist</b>, <b>--remove-whitelist</b>, <b>--show-whitelist</b></dt> 
<dd>Add or remove entries from the whitelist, or print the whitelist to standard output. See the <small>CHANGING THE WHITELIST</small> section below.</dd> 
<dt><b>--source <i>url</i></b></dt> 
<dd>Override the default download URL for vulnerability data.</dd> 
<dt><b>--status <i>file</i></b></dt> 
<dd>Evaluate a different <b>dpkg</b> status file.</dd> 
<dt><b>--format <i>format</i></b></dt> 
<dd>Change the output format. If <i>format</i> is <b>summary</b> (the default), a short summary for each vulnerability is printed. The <b>simple</b> format is like the <b>summary</b> format, except that only the bug packages names are printed. For <b>bugs</b> and <b>packages</b>, <b>debsecan</b> lists the names of vulnerabilities and binary packages, respectively. <b>--format detail</b> requests a verbose output format, showing all available data. The <b>report</b> format is used for email reports.</dd> 
<dt><b>--line-length <i>characters</i></b></dt> 
<dd>Specifies the line length in report mode. The default is 72.</dd> 
<dt><b>--mailto <i>mailbox</i></b></dt> 
<dd>The <b>--mailto</b> option instructions <b>debsecan</b> to the send the report to the email address <i>mailbox</i>. No report is sent if there where no changes since the last invocation with <b>--update-history</b>. This option requires the <b>--format report</b> output format. The option value may contain macros, see the section <small>CONFIGURATION FILE MACROS</small> below.</dd> 
<dt><b>--only-fixed</b></dt> 
<dd>Only list vulnerabilities for which a fix is available in the archive. Note that it can happen that a fix is listed, although the package has not been built for the system's architecture and is not yet available for download. (If you use this option, you also must specify the correct suite using <b>--suite</b>.)</dd> 
<dt><b>--no-obsolete</b></dt> 
<dd>Do not list any obsolete packages (see below). Using this option is not recommended because it hides real vulnerabilities on some systems, not just false positives.</dd> 
<dt><b>--history <i>file</i></b></dt> 
<dd>Change the name of the history file used by <b>--format report</b>.</dd> 
<dt><b>--disable-https-check</b></dt> 
<dd>Turn off certificate validation for HTTPS.</dd> 
<dt><b>--update-history</b></dt> 
<dd>Update the vulnerability status information after reporting it using <b>--format report</b>.</dd> 
<dt><b>--cron</b></dt> 
<dd>Internal option used for invocations from <b>cron</b>. Checks if the vulnerability data has already been downloaded today. In this case, further processing is skipped. See <b>debsecan-create-cron</b>(8) for instructions how to create a suitable cron entry.</dd> 
<dt><b>--config <i>file</i></b></dt> 
<dd>Sets the location of the configuration file.</dd> 
<dt><b>--help</b></dt> 
<dd>Display a short help message and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file contains the following variables. It follows <i>name</i>=<i>value</i> shell syntax. If <i>value</i> contains white space, it must be surrounded by double quotes. Some variables may contain macros; see the section <small>CONFIGURATION FILE MACROS</small> below.</p>
<dl> 
<dt><b>MAILTO</b></dt> 
<dd>Sets the email address to which reports are sent in <b>--cron</b> mode. May contain macros.</dd> 
<dt><b>REPORT</b></dt> 
<dd>Controls whether <b>debsecan</b> does any processing whatsoever in <b>--cron</b> mode. (Permitted values: <b>true</b> and <b>false</b>.)</dd> 
<dt><b>SOURCE</b></dt> 
<dd>Controls the URL from which vulnerability information is fetched. If empty, the built-in default is used.</dd> 
<dt><b>SUITE</b></dt> 
<dd>Sets the default value of the <b>--suite</b> option (see there).</dd> 
<dt><b>SUBJECT</b></dt> 
<dd>Changes the subject line of reports. May contain macros.</dd> 
<dt><b>DISABLE_HTTPS_CHECK</b></dt> 
<dd>Disables HTTPS certificate checking, just like the <b>--disable-https-check</b> command line option.</dd>
</dl> <h2>CONFIGURATION FILE MACROS</h2>
<p>Macro processing replaces strings of the form <b>%s(</b><i>key</i><b>)s</b> with system-dependent values. Support keys are:</p>
<dl> 
<dt><b>hostname</b></dt> 
<dd>The host name on which <b>debsecan</b> runs, without the domain name part.</dd> 
<dt><b>fqdn</b></dt> 
<dd>The fully-qualified domain name of the host on which <b>debsecan</b> runs.</dd> 
<dt><b>ip</b></dt> 
<dd>The IP address of the host on which <b>debsecan</b> runs. This may be inaccurate on multi-homed systems.</dd>
</dl> <h2>CHANGING THE WHITELIST</h2>
<p>You can use the <b>--add-whitelist</b> and <b>--remove-whitelist</b> options to change the whitelist. Whitelisted vulnerabilities are not included in the reports. For example,</p>
<dl> 
 
<dd><b>debsecan --add-whitelist CVE-2005-4601</b></dd>
</dl>
<p>ignores the vulnerability CVE-2005-4601 completely, while</p>
<dl> 
 
<dd><b>debsecan --add-whitelist CVE-2005-4601 perlmagick</b></dd>
</dl>
<p>ignores it only as far as the perlmagick is concerned. (This is the same format that is produced by the <b>--format simple</b> option.) To remove all whitelist entries for the CVE-2005-4601 vulnerability, use:</p>
<dl> 
 
<dd><b>debsecan --remove-whitelist CVE-2005-4601</b></dd>
</dl>
<p>If you want to remove an entry for a specific vulnerability/package pair, list the package name explicitly, as in:</p>
<dl> 
 
<dd><b>debsecan --remove-whitelist CVE-2005-4601 imagemagick</b></dd>
</dl>
<p>You can list multiple vulnerability and packages. For example,</p>
<dl> 
 
<dd><b>debsecan --add-whitelist CVE-2005-4601 \</b></dd> 
 
<dd><b>CVE-2006-0082 imagemagick perlmagick</b></dd>
</dl>
<p>whitelists CVE-2005-4601 for all packages, and CVE-2006-0082 for the imagemagick and perlmagick packages only.</p> <h2>CAVEATS</h2>
<p>Much like the official Debian security advisories, <b>debsecan</b>'s vulnerability tracking is mostly based on source packages. This can be confusing because tools like <b>dpkg</b> only display binary package names. Therefore, <b>debsecan</b> displays the more familiar binary package names. This has the unfortunate effect that all binary packages (including packages containing only documentation, for example) are flagged as vulnerable, and not only those packages which actually contain the vulnerable code.</p>
<p>If the correct <b>--suite</b> option is specified, <b>debsecan</b> may mark some packages as <b>obsolete</b>. This means that the binary package in question has been removed from the archive. In this case, you need to update all the packages depending on the obsolete package, and subsequently remove the obsolete package.</p>
<p>For certain architectures, build daemons may lag considerably. In such case, <b>debsecan</b> may incorrectly mark a package as fixed, even if an update is not yet available in the Debian archive.</p>
<p>Note that <b>debsecan</b> version uses the <b>--suite</b> option only to determine the availability of corrected packages and to detect obsolete packages. If you specify the wrong suite, only the information on available security updates and obsolete packages is wrong, but the list of vulnerabilities is correct.</p>
<p>Mixing packages from different Debian releases is supported, as long as the packages still carry their official version numbers. Unknown package versions (from backported packages, for example) are compared to the version in Debian unstable only, which may lead to incorrect reports.</p> <h2>EXAMPLES</h2>
<p>This command prints all package names for which security fixes are available:</p>
<dl> 
 
<dd><b>debsecan --suite</b> <i>suite</i> <b>--format packages --only-fixed</b></dd>
</dl>
<p>If you pass this output to <b>apt-get</b>, you can download new packages which contain security fixes. For example, if you are running sid:</p>
<dl> 
 
<dd><b>apt-get install \</b></dd> 
 
<dd><b>$(debsecan --suite sid --format packages --only-fixed)</b></dd>
</dl>
<p>The following command can be invoked periodically, to get notifications of new security issues:</p>
<dl> 
 
<dd><b>debsecan --suite</b> <i>suite</i> <b>--format report \</b></dd> 
 
<dd><b>--update-history --mailto root</b></dd>
</dl>
<p>See <b>debsecan-create-cron</b>(8) for a tool which creates a suitable cron entry.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>https_proxy</b></dt> 
<dd>This environment variable instructs <b>debsecan</b> to use a proxy server to fetch the vulnerability data. It must be of the form <b>http://proxy.example.net:8080/</b> (mimicking a URL).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/default/debsecan</i></dt> 
<dd>Built-in location of the configuration file.</dd> 
<dt><i>/var/lib/dpkg/status</i></dt> 
<dd>File from which the package information is fetched by default.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>debsecan</b> was written by Florian Weimer.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b>debsecan-create-cron</b>(8), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8)</p>
