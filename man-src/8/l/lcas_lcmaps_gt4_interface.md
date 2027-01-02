---
title: "lcas_lcmaps_gt4_interface(8)"
name: "lcas_lcmaps_gt4_interface"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lcas_lcmaps_gt4_interface/"
description: "lcas_lcmaps_gt_interface – A Globus GSI-AuthZ plug-in to run LCAS and LCMAPS"
---

<p>lcas_lcmaps_gt_interface – A Globus GSI-AuthZ plug-in to run LCAS and LCMAPS</p> <h2>SYNOPSIS</h2>
<p>lcas_lcmaps_gt_interface.so</p><p>lcas_lcmaps_gt4_interface.so</p><h2>DESCRIPTION</h2>
<p>This is a plug-in to be loaded from a GSI-AuthZ capable Globus service. The feature was introduced in Globus GT4 and is available for GT5 and GT6. The purpose of this call-out is to authorize a user by optionally running the LCAS framework and subsequently running the LCMAPS framework to map the user credentials to a Unix account. Both LCAS and LCMAPS are plug-in frameworks, where the plug-ins to do the real work.</p>
<p>Some of these plug-ins are capable of imposing a certain policy on the user credentials, others are capable of off-loading the decision to a centralized service to make the decision or even provide an account mapping in the process.</p>
<p>This plug-in is dynamically loaded during each interaction that requires an account mapping in the GSI-AuthZ interface of a Globus service. It has no configuration file for itself, it is configured via environment variables and the LCAS and LCMAPS configuration files. It can be enabled for use in the GSI-AuthZ interface using the <i>gsi-authz.conf</i> file, by configuring it to call the function <i>lcmaps_callout()</i>, which can be done using <b>gt4-interface-install</b>(8).</p>
 <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>LLGT_LOG_FILE</b></dt> 
<dd>When this variable is set and it can be opened as file, log output will go to the given file instead of to syslog. When either $LCAS_LOG_FILE or $LCMAPS_LOG_FILE is unset, it will also be set to this same file.</dd> 
<dt><b>LLGT_LOG_FACILITY</b></dt> 
<dd>Change the default logging facility with the $LLGT_LOG_FACILITY environment variable. Use the name of (standard syslog) facility names. Example: LOG_DAEMON, LOG_LOCAL1, etc.</dd> 
<dt><b>LLGT_LOG_IDENT</b></dt> 
<dd>The $LLGT_LOG_IDENT can (optionally) be set as the syslog ident value. This will be the identifying string in syslog for the current process. Not using this option will let syslog (or one of the GT services) to set these options. By default the syslog ident will be set to the executable name.</dd> 
<dt><b>LLGT_RUN_LCAS</b></dt> 
<dd>Set the environment variable $LLGT_RUN_LCAS to &quot;no&quot;, &quot;disabled&quot; or &quot;disable&quot; to avoid LCAS to run prior to the LCMAPS. <p>There is a matching ./configure option &quot;--enable-lcas&quot; which can be used to change the default behaviour to run LCAS or not. The $LLGT_RUN_LCAS environment variable can still influence the LCAS run.</p> </dd> 
<dt><b>LLGT_LIFT_PRIVILEGED_PROTECTION</b></dt> 
<dd>Normally the callout, after LCMAPS has finished, checks whether it is (still) running with root privileges (uid, euid, gid or egid) and fails if that is the case. This is to prevent erroneous configurations to silently result in a root-account mapping in services that do not have their own checks for this. <p>When the environment variable $LLGT_LIFT_PRIVILEGED_PROTECTION is set, this check is disabled. This is NEEDED for services that:</p> <p>1.) don't user switch, and run as root.</p> <p>2.) services that expect only a username to be returned and perform the user switch themselves, e.g. the Globus GSI-OpenSSHd.</p> </dd> 
<dt><b>LLGT_CACHE_CALLOUT</b></dt> 
<dd>Set the environment variable $LLGT_CACHE_CALLOUT to &quot;no&quot;, &quot;disabled&quot; or &quot;disable&quot; to disable reusing the result of the `localname' callout for the `userok' callout. This results in calling the LCAS/LCMAPS authorization twice for e.g. gsisshd.</dd> 
<dt><b>LLGT_DLCLOSE_LCMAPS</b></dt> 
<dd>Set the environment variable $LLGT_DLCLOSE_LCMAPS to &quot;no&quot;, &quot;disabled&quot; or &quot;disable&quot; to prevent calling <i>dlclose()</i> on the LCMAPS library. This might be needed as a workaround on RH5-based systems in an installation for gsisshd, when the use of PAM is enabled (&quot;UsePAM Yes&quot; in the <i>/etc/gsissh/sshd_config</i>). The underlying bug is a combination between the OpenSSL, VOMS and PAM libraries, which can trigger a segfault when VOMS is initialized twice.</dd> 
<dt><b>LLGT_DLCLOSE_LCAS</b></dt> 
<dd>Set the environment variable $LLGT_DLCLOSE_LCAS to &quot;no&quot;, &quot;disabled&quot; or &quot;disable&quot; to prevent calling <i>dlclose()</i> on the LCAS library. This might be needed as a workaround on RH5-based systems. The underlying bug is a combination between the OpenSSL, VOMS and Globus libraries, which can trigger a segfault when VOMS is initialized twice, which can happen when LCAS is using a VOMS based plugin. Normally should not be needed as LCAS is now dlclosed and terminated after LCMAPS.</dd> 
<dt><b>LLGT_NO_CHANGE_USER</b><i> (deprecated)</i></dt> 
<dd>Deprecated $LLGT_NO_CHANGE_USER in favour of $LLGT_LIFT_PRIVILEGED_PROTECTION. (Deprecation does not mean non-functional anymore)</dd> 
<dt><b>LLGT4_NO_CHANGE_USER</b><i> (deprecated)</i></dt> 
<dd>Deprecated $LLGT4_NO_CHANGE_USER in favour of $LLGT_LIFT_PRIVILEGED_PROTECTION. (Depreciation does not mean non-functional anymore)</dd> 
<dt><b>LLGT_VOMS_DISABLE_CREDENTIAL_CHECK</b></dt> 
<dd>The VOMS credentials are verified by the LCMAPS framework before further processing is done in the plug-ins. The LCMAPS framework has an API to enable or disable the verification of the VOMS credentials and this option will <b>disable</b> the verification of the VOMS credentials. A vanilla LCMAPS build will verify the VOMS credentials by default.</dd> 
<dt><b>LLGT_VOMS_ENABLE_CREDENTIAL_CHECK</b></dt> 
<dd>Similar to the $LLGT_VOMS_DISABLE_CREDENTIAL_CHECK environment variable, this setting will <b>enable</b> the verification of the VOMS credentials, overriding the LCMAPS default setting to have the verification of VOMS credentials to be disabled. A vanilla LCMAPS build will verify the VOMS credentials by default, the OSG build has is disabled by default.</dd> 
<dt><b>LLGT_LCAS_LIBDIR</b></dt> 
<dd>Support for an alternative LCAS_LIBDIR as a run-time setting by exporting such as $LLGT_LCAS_LIBDIR=&quot;/usr/lib/aarch64-linux-gnu/liblcas.so&quot;</dd> 
<dt><b>LLGT_LCAS_MODULEDIR_SFX</b></dt> 
<dd>When set, used as suffix instead of the default /lcas when setting the $LCAS_MODULES_DIR variable based on the $LLGT_LCAS_LIBDIR variable. Default /lcas. <b>NOTE</b>: current versions of LCAS do not yet use the $LCAS_MODULES_DIR variable.</dd> 
<dt><b>LLGT_LCMAPS_LIBDIR</b></dt> 
<dd>Support for an alternative LCMAPS_LIBDIR as a run-time setting by exporting such as $LLGT_LCMAPS_LIBDIR=&quot;/usr/lib/aarch64-linux-gnu/liblcmaps.so&quot;. Must be an absolute path. Setting this variable will also set the LCMAPS variable $LCMAPS_MODULES_DIR to the given libdir followed by either the default /lcmaps or the value of $LLGT_LCMAPS_MODULEDIR_SFX.</dd> 
<dt><b>LLGT_LCMAPS_MODULEDIR_SFX</b></dt> 
<dd>When set, used as suffix instead of the default /lcmaps when setting the $LCMAPS_MODULES_DIR variable based on the $LLGT_LCMAPS_LIBDIR variable. Default /lcmaps.</dd> 
<dt><b>LLGT_ENABLE_DEBUG</b></dt> 
<dd>If the $LLGT_ENABLE_DEBUG environment variable is set, then the debugging message logged at level LOG_DEBUG are passed to the log. The scope of this setting is only within the LCAS-LCMAPS-GT-interface  </dd>
</dl> <h2>INTERNAL ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>GATEKEEPER_JM_ID</b></dt> 
<dd>An environment variable that is internally set to uniquely identify this gatekeeper and the job manager.</dd> 
<dt><b>JOB_REPOSITORY_ID</b></dt> 
<dd>Similar to the $GATEKEEPER_JM_ID value, but its purpose is for the LCMAPS job repository plug-in.  </dd>
</dl> <h2>LCAS ENVIRONMENT VARIABLES</h2>
<p>The following list of LCAS environment variables are handled specially by the interface.</p>
<dl> 
<dt><b>LCAS_MODULES_DIR</b></dt> 
<dd>Default directory for LCAS to look for in plug-ins (not yet supported by LCAS). Will be set based on the values of $LLGT_LCAS_LIBDIR and $LLGT_LCAS_MODULEDIR_SFX or their defaults.</dd> 
<dt><b>LCAS_LOG_FILE</b></dt> 
<dd>When set, LCAS will log there instead of syslog. When unset, it will get the value of $LLGT_LOG_FILE when that one is set. When compiled with LCAS_LCMAPS_FORCE_LOG_TO_FILE defined, it will get set to /var/log/gt_lcas_lcmaps.log.</dd> 
<dt><b>LCAS_DEBUG_LEVEL</b></dt> 
<dd>LCAS log level. Default: 3.</dd> 
<dt><b>LCAS_DB_FILE</b></dt> 
<dd>Location of the LCAS configuration file. Default for the interface: /etc/lcas/lcas.db  </dd>
</dl> <h2>LCMAPS ENVIRONMENT VARIABLES</h2>
<p>The following list of LCMAPS environment variables are handled specially by the interface.</p>
<dl> 
<dt><b>LCMAPS_MODULES_DIR</b></dt> 
<dd>Default directory for LCMAPS to look for in plug-ins. Will be set based on the values of $LLGT_LCMAPS_LIBDIR and $LLGT_LCMAPS_MODULEDIR_SFX or their defaults.</dd> 
<dt><b>LCMAPS_LOG_FILE</b></dt> 
<dd>When set, LCMAPS will log there instead of syslog. When unset, it will get the value of $LLGT_LOG_FILE when that one is set. When compiled with LCAS_LCMAPS_FORCE_LOG_TO_FILE defined, it will get set to /var/log/gt_lcas_lcmaps.log.</dd> 
<dt><b>LCMAPS_DEBUG_LEVEL</b></dt> 
<dd>For LCMAPS 1.5.0 (and newer) the value &quot;5&quot; corresponds to syslog LOG_DEBUG, &quot;4&quot; corresponds to LOG_INFO, &quot;3&quot; to LOG_NOTICE and so on. The LCMAPS default is to log up to LOG_INFO.</dd> 
<dt><b>LCMAPS_DB_FILE</b></dt> 
<dd>Location of the LCMAPS configuration file. Default for the interface: /etc/lcmaps/lcmaps.db   </dd>
</dl> <h2>RETURN VALUES</h2>
<dl> 
<dt><b>True</b></dt> 
<dd>The user is authorized and a local Unix account was procured.</dd> 
<dt><b>False</b></dt> 
<dd>No mapping was possible.</dd>
</dl> <h2>NOTES</h2>
<p>From version 0.3.1 onwards, the interface supports the 'sharing' service: it then expects an additional argument, (a PEM string) containing the credential on which the mapping should be based.</p>
<p>From version 0.3.0 onwards, the interface tries to forward the requested username to LCMAPS (for version 1.6.0 and up). The mapping plugins can use this to support multiple username entries in the grid-mapfile, or enforcing pool account mappings to a specific pool account.</p> <h2>BUGS</h2>
<p>Please report any errors to the Nikhef Grid Middleware Security Team &lt;grid-mw-security-support@nikhef.nl&gt;.</p> <h2>SEE ALSO</h2>
<p><b>gt4-interface-install</b>(8), <b>lcas.db</b>(5), <b>lcas</b>(3), <b>lcmaps.db</b>(5), <b><a href="/docs/linux/man/3-lcmaps/">lcmaps</a></b>(3).</p> <h2>AUTHORS</h2>
<p>LCMAPS and the LCMAPS plug-ins were written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
