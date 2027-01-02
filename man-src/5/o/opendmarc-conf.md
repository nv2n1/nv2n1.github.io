---
title: "opendmarc.conf(5)"
name: "opendmarc-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-opendmarc-conf/"
description: "opendmarc.conf – Configuration file for opendmarc"
---

<p><b>opendmarc.conf</b> - Configuration file for opendmarc</p>
 <h2>LOCATION</h2>
<p><i>/etc/opendmarc.conf</i></p>
 <h2>DESCRIPTION</h2>
<p><i>opendmarc(8)</i> implements the proposed <b>DMARC</b> specification for message authentication, policy enforcement, and reporting. This file is its configuration file.</p>
<p>Blank lines are ignored. Lines containing a hash (&quot;#&quot;) character are truncated at the hash character to allow for comments in the file.</p>
<p>Other content should be the name of a parameter, followed by white space, followed by the value of that parameter, each on a separate line.</p>
<p>For parameters that are Boolean in nature, only the first byte of the value is processed. For positive values, the following are accepted: &quot;T&quot;, &quot;t&quot;, &quot;Y&quot;, &quot;y&quot;, &quot;1&quot;. For negative values, the following are accepted: &quot;F&quot;, &quot;f&quot;, &quot;N&quot;, &quot;n&quot;, &quot;0&quot;.</p>
<p>Some, but not all, of these parameters are also available as command line options to <i>opendmarc(8).</i> However, new parameters are generally not added as command line options so the complete set of options is available here, and thus use of the configuration file is encouraged. In some future release, the set of available command line options is likely to get trimmed.</p>
<p>See the <i>opendmarc(8)</i> man page for details about how and when the configuration file contents are reloaded.</p>
<p>Unless otherwise stated, Boolean values default to &quot;false&quot;, integer values default to 0, and string and dataset values default to being undefined.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>AuthservID (string)</i></dt> 
<dd>Sets the &quot;authserv-id&quot; to use when generating the Authentication-Results: header field after verifying a message. The default is to use the name of the MTA processing the message. If the string &quot;HOSTNAME&quot; is provided, the name of the host running the filter (as returned by the <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> function) will be used.  </dd> 
<dt><i>AuthservIDWithJobID (Boolean)</i></dt> 
<dd>If &quot;true&quot;, requests that the authserv-id portion of the added Authentication-Results: header fields contain the job ID of the message being evaluated.  </dd> 
<dt><i>AutoRestart (Boolean)</i></dt> 
<dd>Automatically re-start on failures. Use with caution; if the filter fails instantly after it starts, this can cause a tight <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i> loop.  </dd> 
<dt><i>AutoRestartCount (integer)</i></dt> 
<dd>Sets the maximum automatic restart count. After this number of automatic restarts, the filter will give up and terminate. A value of 0 implies no limit; this is the default.  </dd> 
<dt><i>AutoRestartRate (string)</i></dt> 
<dd>Sets the maximum automatic restart rate. If the filter begins restarting faster than the rate defined here, it will give up and terminate. This is a string of the form <i>n/t[u]</i> where <i>n</i> is an integer limiting the count of restarts in the given interval and <i>t[u]</i> defines the time interval through which the rate is calculated; <i>t</i> is an integer and <i>u</i> defines the units thus represented (&quot;s&quot; or &quot;S&quot; for seconds, the default; &quot;m&quot; or &quot;M&quot; for minutes; &quot;h&quot; or &quot;H&quot; for hours; &quot;d&quot; or &quot;D&quot; for days). For example, a value of &quot;10/1h&quot; limits the restarts to 10 in one hour. There is no default, meaning restart rate is not limited.  </dd> 
<dt><i>Background (Boolean)</i></dt> 
<dd>Causes <i>opendmarc</i> to fork and exits immediately, leaving the service running in the background. The default is &quot;true&quot;.  </dd> 
<dt><i>BaseDirectory (string)</i></dt> 
<dd>If set, instructs the filter to change to the specified directory using <i><a href="/docs/linux/man/2-chdir/">chdir</a>(2)</i> before doing anything else. This means any files referenced elsewhere in the configuration file can be specified relative to this directory. It's also useful for arranging that any crash dumps will be saved to a specific location.  </dd> 
<dt><i>ChangeRootDirectory (string)</i></dt> 
<dd>Requests that the operating system change the effective root directory of the process to the one specified here prior to beginning execution. <b>chroot (2)</b> requires superuser access. A warning will be generated if <i>UserID</i> is not also set.  </dd> 
<dt><i>CopyFailuresTo (string)</i></dt> 
<dd>Adds the specified recipient to the message's envelope if it fails the DMARC evaluation.  </dd> 
<dt><i>DomainWhitelist (string)</i></dt> 
<dd>A brief list of whitelisted domains for which ARC signature headers are trusted as determined by evaluating entries in the &quot;arc.chain&quot; field found in a locally generated Authentication-Results header. <p>This list will be concatenated with DomainWhitelistFile (if provided).</p>  </dd> 
<dt><i>DomainWhitelistFile (string)</i></dt> 
<dd>A comprehensive list of whitelisted domains for which ARC signature headers are trusted as determined by evaluating entries in the &quot;arc.chain&quot; field found in a locally generated Authentication-Results header. <p>This list will be concatenated with DomainWhitelist (if provided).</p>  </dd> 
<dt><i>DomainWhitelistSize (integer)</i></dt> 
<dd>Sets the capacity of the whitelisted domains data structure. The value specifies the maximum number of entries including domains listed in the DomainWhitelist configuration parameter and the domains listed in the DomainWhiteListFile. The final size will be increased by approximately 20% to increase the efficiency of the hashing algorithm.  </dd> 
<dt><i>DNSTimeout (integer)</i></dt> 
<dd>Sets the DNS timeout in seconds. A value of 0 causes an infinite wait. The default is 5. Ignored if not using an asynchronous resolver package.  </dd> 
<dt><i>EnableCoredumps (Boolean)</i></dt> 
<dd>On systems that have such support, make an explicit request to the kernel to dump cores when the filter crashes for some reason. Some modern UNIX systems suppress core dumps during crashes for security reasons if the user ID has changed during the lifetime of the process. Currently only supported on Linux.  </dd> 
<dt><i>FailureReports (Boolean)</i></dt> 
<dd>Enables generation of failure reports when the DMARC test fails and the purported sender of the message has requested such reports. Reports are formatted per RFC6591.  </dd> 
<dt><i>FailureReportsBcc (string)</i></dt> 
<dd>When failure reports are enabled and one is to be generated, always send one to the address(es) specified here. If a failure report is requested by the domain owner, the address(es) are added in a Bcc: field. If no request is made, they address(es) are used in a To: field. There is no default.  </dd> 
<dt><i>FailureReportsOnNone (Boolean)</i></dt> 
<dd>Supplementary to the previous setting, enables generation of failure reports for sending domains that publish a &quot;none&quot; policy.  </dd> 
<dt><i>FailureReportsSentBy (string)</i></dt> 
<dd>Sets the value of the From: field to be used when sending failure reports (see above). The default is to use the userid of the user executing the filter and the local host name to construct an email address.  </dd> 
<dt><i>HistoryFile (string)</i></dt> 
<dd>If set, specifies the location of a text file to which records are written that can be used to generate DMARC aggregate reports. Records are batches of rows containing information about a single received message, and include all relevant information needed to generate a DMARC aggregate report. It is expected that this will not be used in its raw form, but rather periodically imported into a relational database from which the aggregate reports can be extracted using <b>opendmarc-importstats(8).</b>  </dd> 
<dt><i>HoldQuarantinedMessages (Boolean)</i></dt> 
<dd>If set, the milter will signal to the mta that messages with p=quarantine, which fail dmarc authentication, should be held in the MTA's &quot;Hold&quot; or &quot;Quarantine&quot; queue. The name varies by MTA. If false, messages will be accepted and passed along with the regular mail flow, and the quarantine will be left up to downstream MTA/MDA/MUA filters, if any, to handle by re-evaluating the headers, including the Authentication-Results header added by this filter. The default is &quot;false&quot;.  </dd> 
<dt><i>IgnoreAuthenticatedClients (Boolean)</i></dt> 
<dd>If set, causes mail from authenticated clients (i.e., those that used SMTP AUTH) to be ignored by the filter. The default is &quot;false&quot;.  </dd> 
<dt><i>IgnoreHosts (string)</i></dt> 
<dd>Specifies the path to a file that contains a list of hostnames, IP addresses, and/or CIDR expressions identifying hosts whose SMTP connections are to be ignored by the filter. If not specified, defaults to &quot;127.0.0.1&quot; only.  </dd> 
<dt><i>IgnoreMailFrom (string)</i></dt> 
<dd>Gives a list of domain names whose mail (based on the From: domain) is to be ignored by the filter. The list should be comma-separated. Matching against this list is case-insensitive. The default is an empty list, meaning no mail is ignored.  </dd> 
<dt><i>IgnoreMailTo (string)</i></dt> 
<dd>Gives a list of mail addresses which aren't entered into the history file. This is useful to prevent exchanging mutual message reports. The list should be comma-separated. Matching against this list is case-insensitive. The default is an empty list, meaning no mail is ignored.  </dd> 
<dt><i>MilterDebug (integer)</i></dt> 
<dd>Sets the debug level to be requested from the milter library. The default is 0.  </dd> 
<dt><i>PidFile (string)</i></dt> 
<dd>Specifies the path to a file that should be created at process start containing the process ID.  </dd> 
<dt><i>PublicSuffixList (string)</i></dt> 
<dd>Specifies the path to a file that contains top-level domains (TLDs) that will be used to compute the Organizational Domain for a given domain name, as described in the DMARC specification. If not provided, the filter will not be able to determine the Organizational Domain and only the presented domain will be evaluated. This file should be periodically updated. One location to retrieve the file from is https://publicsuffix.org/list/  </dd> 
<dt><i>RecordAllMessages (Boolean)</i></dt> 
<dd>If set and <i>HistoryFile</i> is in use, all received messages are recorded to the history file. If not set (the default), only messages for which the From: domain published a DMARC record will be recorded in the history file.  </dd> 
<dt><i>RejectFailures (Boolean)</i></dt> 
<dd>If set, messages will be rejected if they fail the DMARC evaluation, or temp-failed if evaluation could not be completed. By default, no message will be rejected or temp-failed regardless of the outcome of the DMARC evaluation of the message. Instead, an Authentication-Results header field will be added. The default is &quot;false&quot;.  </dd> 
<dt><i>RejectMultiValueFrom (Boolean)</i></dt> 
<dd>If set, messages with multiple addresses in the From: field of the message will be rejected unless all domain names in that field are the same. They will otherwise be ignored by the filter (the default).  </dd> 
<dt><i>RejectString (string)</i></dt> 
<dd>This string describes the reason of reject at SMTP level. The message MUST contain the word &quot;%s&quot; once, which will be replaced by the RFC5322.From domain. The default is &quot;rejected by DMARC policy for %s&quot;  </dd> 
<dt><i>ReportCommand (string)</i></dt> 
<dd>Indicates the shell command to which failure reports should be passed for delivery when <i>FailureReports</i> is enabled. Defaults to <i>/usr/sbin/sendmail.</i>  </dd> 
<dt><i>RequiredHeaders (Boolean)</i></dt> 
<dd>If set, the filter will ensure the header of the message conforms to the basic header field count restrictions laid out in RFC5322, Section 3.6. Messages failing this test are rejected without further processing. A From: field from which no domain name could be extracted will also be rejected.  </dd> 
<dt><i>Socket (string)</i></dt> 
<dd>Specifies the socket that should be established by the filter to receive connections from <i>sendmail(8)</i> in order to provide service. <i>socketspec</i> is in one of two forms: <i>local:path,</i> which creates a UNIX domain socket at the specified <i>path,</i> or <i>inet:port[@host]</i> or <i>inet6:port[@host]</i> which creates a TCP socket on the specified <i>port</i> for the appropriate protocol family. If the <i>host</i> is not given as either a hostname or an IP address, the socket will be listening on all interfaces. This option is mandatory either in the configuration file or on the command line. If an IP address is used, it must be enclosed in square brackets.  </dd> 
<dt><i>SoftwareHeader (Boolean)</i></dt> 
<dd>Causes <i>opendmarc</i> to add a &quot;DMARC-Filter&quot; header field indicating the presence of this filter in the path of the message from injection to delivery. The product's name, version, and the job ID are included in the header field's contents.  </dd> 
<dt><i>SPFIgnoreResults (Boolean)</i></dt> 
<dd>Causes the filter to ignore any SPF results in the header of the message. This is useful if you want the filter to perform SPF checks itself, or because you don't trust the arriving header. The default is &quot;false&quot;.  </dd> 
<dt><i>SPFSelfValidate (Boolean)</i></dt> 
<dd>Causes the filter to perform a fallback SPF check itself when it can find no SPF results in the message header. If SPFIgnoreResults is also set, it never looks for SPF results in headers and always performs the SPF check itself when this is set. The default is &quot;false&quot;.  </dd> 
<dt><i>Syslog (Boolean)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> any interesting activity.  </dd> 
<dt><i>SyslogFacility (string)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> using the named facility. The facility names are the same as the ones allowed in <i>syslog.conf(5).</i> The default is &quot;mail&quot;.  </dd> 
<dt><i>TrustedAuthservIDs (string)</i></dt> 
<dd>Provides a list of authserv-ids that are to be used to identify Authentication-Results header fields whose contents are to be assumed as valid input for the DMARC assessment. To provide a list, separate values by commas. If the string &quot;HOSTNAME&quot; is provided, the name of the host running the filter (as returned by the <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> function) will be used. Matching against this list is case-insensitive. The default is to use the value of <i>AuthservID.</i>  </dd> 
<dt><i>UMask (integer)</i></dt> 
<dd>Requests a specific permissions mask to be used for file creation. This only really applies to creation of the socket when <i>Socket</i> specifies a UNIX domain socket, and to the <i>PidFile</i> (if any); temporary files are created by the <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</i> function that enforces a specific file mode on creation regardless of the process umask. See <i><a href="/docs/linux/man/2-umask/">umask</a>(2)</i> for more information.  </dd> 
<dt><i>UserID (string)</i></dt> 
<dd>Attempts to become the specified userid before starting operations. The value is of the form <i>userid[:group].</i> The process will be assigned all of the groups and primary group ID of the named <i>userid</i> unless an alternate <i>group</i> is specified.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/opendmarc.conf</i></dt> 
<dd>Default location of this file.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers version 1.4.2 of <i>opendmarc.</i></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2012-2015, 2018, 2021, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendmarc(8), opendmarc-importstats(8), sendmail(8)</i></p>
<p>RFC4408 - Sender Policy Framework</p>
<p>RFC5451 - Message Header Field for Indicating Message Authentication Status</p>
<p>RFC5965 - An Extensible Format for Email Feedback Reports</p>
<p>RFC6376 - DomainKeys Identified Mail</p>
<p>RFC6591 - Authentication Failure Reporting Using the Abuse Reporting Format</p>
