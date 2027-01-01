---

title: "lcmaps(3)"
name: "lcmaps"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lcmaps/"
description: "lcmaps – The Local Credential MAPping Service"
---

<p>lcmaps – The Local Credential MAPping Service</p> <h2>SYNOPSIS</h2>
<pre><code>lcmaps</code></pre><h2>DESCRIPTION</h2>
<p>The LCMAPS framework is designed to take various credentials as input, e.g. a certificate and/or VOMS credentials, and map them to Unix credentials as output. Unix credentials are the basic POSIX credentials, i.e. User ID, Group ID and Secondary Group IDs. LCMAPS is a framework that can load and run one or more 'credential mapping' plugins. The framework will load and run plugins to perform the identity mapping. Site and organizations can create their own new functionality by creating new plugins. The LCMAPS framework exposes various APIs to push credentials into the framework and to get the account mapping results in return. The <b>lcmaps.db</b> configuration file configures the LCMAPS plugins and configures the order in which the plugins are launch. Some practical examples are shown below.</p>
<p>LCMAPS is used by <b>gLExec</b>, the <b>lcas-lcmaps-gt(4)-interface</b> to interface with a Globus GT4 and GT5 Gatekeeper, GridFTP daemon and GSI-OpenSSHd, in StoRM and somewhere in XRootD.</p>

 <h2>INVOCATION</h2>
<p>When an application initializes LCMAPS the plugins will be loaded based on the <b>lcmaps.db</b> configuration file. The application can use one of the APIs to provide credentials as input. The loaded plugins will be executed in the sequence described in the same <b>lcmaps.db</b> configuration file.</p>
<p>During a plugin's execution it has access to the credential data in the LCMAPS core memory. The plugin is also capable of writing credential mapping results in LCMAPS. The plugins can each resolve a part of the mapping and they can also perform actions based on these (intermediate) results, e.g. run setuid, setgid and setgroup calls or interact with an LDAP service.</p>
<p>The plugins are executed in a state machine. When a plugin finishes successfully it can execute a different next plugin then when it failed. This allows LCMAPS to pass different plugins to resolve a credential mapping.</p>

 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GATEKEEPER_JM_ID</b></dt> 
<dd>Extra Gatekeeper log message to be able to more easily track a Job Manager ID.</dd> 
<dt><b>GLOBUSID</b></dt> 
<dd>See $GATEKEEPER_JM_ID.</dd> 
<dt><b>JOB_REPOSITORY_ID</b></dt> 
<dd>See $GATEKEEPER_JM_ID, but explicitly for the purpose of the LCMAPS Job Repository plugin.</dd> 
<dt><b>LCMAPS_DB_FILE</b></dt> 
<dd>Override the build-in default filename for the <b>lcmaps.db</b> configuration file with the value of this environment variable.</dd> 
<dt><b>LCMAPS_DEBUG_LEVEL</b></dt> 
<dd>Tune the logging output cut off level. The numbers resemble the numbers as used in previous released in the range [1-5]. However, since LCMAPS version 1.5.0 these numbers resemble a numerically shifted Syslog number.</dd>
</dl> <dl> 
<dt><b>0</b></dt> 
<dd>Silent logging, <b>no messages</b> will be written to file or Syslog.</dd> 
<dt><b>1</b></dt> 
<dd>All messages with a priority of <b>LOG_ERR</b> are written to file or Syslog. More severe error messages are squashed down to the LOG_ERR priority. This is to prevent Syslog from blocking on default configurations and to prevent Syslog from broadcasting LCMAPS related messages on the connected TTYs when old plug-ins are used.</dd> 
<dt><b>2</b></dt> 
<dd>All messages with a priority of <b>LOG_WARNING</b> or more severe, i.e. LOG_ERR, are written to file and/or Syslog.</dd> 
<dt><b>3</b></dt> 
<dd>All messages with a priority of <b>LOG_NOTICE</b> or more severe, i.e. LOG_ERR or LOG_WARNING, are written to file and/or Syslog. This is the default advertised setting for the <b>lcas-lcmaps-gt-interface</b> and <b>glexec</b>. The &quot;FINAL CRED&quot; messages are written on LOG_NOTICE and indicate the resulting LCMAPS mapping from an X.509 and/or VOMS credential to a Unix/POSIX credential.</dd> 
<dt><b>4</b></dt> 
<dd>All messages with a priority of <b>LOG_INFO</b> or more severe, i.e. all messages between (and including) LOG_ERR and LOG_INFO, are written to file and/or Syslog. This value is the <b>build-in default</b>. The success or failures of plug-ins are written on LOG_INFO. To see the flow of plug-ins this log level is the advised log level to set.</dd> 
<dt><b>5</b></dt> 
<dd>All messages with a priority of <b>LOG_DEBUG</b> or more severe, i.e. all messages between (and including) LOG_ERR and LOG_DEBUG, are written to file and/or Syslog. This is the most verbose mode and should be used carefully as the amount of information flowing from here might hinder normal operation performance if the syslogd isn't able to keep up.</dd>
</dl> 
<dl> 
<dt><b>LCMAPS_DIR</b></dt> 
<dd>The base directory of the $LCMAPS_DB_FILE parameter. This variable is concatenated with the $LCMAPS_DB_FILE</dd> 
<dt><b>LCMAPS_ETC_DIR</b></dt> 
<dd>See $LCMAPS_DIR</dd> 
<dt><b>LCMAPS_LOG_FILE</b></dt> 
<dd>Overrides the build-in default file path to log the output to. When set, the logging will not go to Syslog.</dd> 
<dt><b>LCMAPS_LOG_STRING</b></dt> 
<dd>Prepend all log output messages with value of this environment variable</dd> 
<dt><b>LCMAPS_MODULES_DIR</b></dt> 
<dd>Directory to search for the LCMAPS plugins (or modules). Same as the <b>path</b> option in the <b>lcmaps.db</b> file..</dd> 
<dt><b>LCMAPS_POLICY_NAME</b></dt> 
<dd>A colon separated list of LCMAPS plugin execution policies. When this environment variable is present, only the listed execution policies will be executed. They will be executed in the order as written in the <b>lcmaps.db</b> file (from top to bottom).</dd> 
<dt><b>LCMAPS_VERIFY_TYPE</b></dt> 
<dd>Deprecated</dd> 
<dt><b>LCMAPS_VOMS_EXTRACT</b></dt> 
<dd>Deprecated</dd> 
<dt><b>LCMAPS_X509_CERT_DIR</b></dt> 
<dd>Specific setting equal to the $X509_CERT_DIR environment variable</dd> 
<dt><b>LCMAPS_X509_VOMS_DIR</b></dt> 
<dd>Specific setting equal to the $X509_VOMS_DIR environment variable</dd> 
<dt><b>X509_CERT_DIR</b></dt> 
<dd>The directory where all the CA files, e.g. CA certificate and CRL files, are located. The default location is: /etc/grid-security/certificates/.</dd> 
<dt><b>X509_VOMS_DIR</b></dt> 
<dd>This VOMS directory will hold the VOMS .lsc files and/or PEM files to authenticate the VOMS Attributes Certificates. Subdirectories are named by the VO name and scope the .lsc and PEM files in their authentication to one particular VO. The default location is: /etc/grid-security/vomsdir/.   </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>LCMAPS_SUCCESS</b></dt> 
<dd>Success.</dd> 
<dt><b>LCMAPS_FAIL</b></dt> 
<dd>Failure.  </dd>
</dl> <h2>NOTES</h2>
<p>For an API specification, please use <b>make doc</b> to make the apidoc.</p>
 <h2>BUGS</h2>
<p>The apidoc is not complete. It has most interfaces, but needs to be checked for completeness.</p>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>lcmaps.db</b>(5), <b>lcas_lcmaps_gt4_interface</b>(8), <b>lcas_lcmaps_gt_interface</b>(8), <b>lcmaps_dummy_bad.mod</b>(8), <b>lcmaps_dummy_good.mod</b>(8), <b>lcmaps_ldap_enf.mod</b>(8), <b>lcmaps_localaccount.mod</b>(8), <b>lcmaps-plugins-c-pep</b>(8), <b>lcmaps_plugins_scas_client</b>(8), <b>lcmaps_poolaccount.mod</b>(8), <b>lcmaps_posix_enf.mod</b>(8), <b>lcmaps_tracking_groupid.mod</b>(8), <b>lcmaps_verify_proxy.mod</b>(8), <b>scas</b>(8), <b>scas.conf</b>(5), <b>glexec</b>(1), <b>glexec.conf</b>(5), <b>ees</b>(1), <b>ees.conf</b>(5)</p>

 <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
