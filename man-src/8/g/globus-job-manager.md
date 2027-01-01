---
title: "globus-job-manager(8)"
name: "globus-job-manager"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-job-manager/"
description: "globus-job-manager – Execute and monitor jobs"
---

<p>globus-job-manager – Execute and monitor jobs</p> <h2>SYNOPSIS</h2>
<pre><code>globus-job-manager -type LRM [-conf CONFIG_PATH] [-help] [-globus-host-manufacturer MANUFACTURER] [-globus-host-cputype CPUTYPE] [-globus-host-osname OSNAME] [-globus-host-osversion OSVERSION] [-globus-gatekeeper-host HOST] [-globus-gatekeeper-port PORT] [-globus-gatekeeper-subject SUBJECT] [-home GLOBUS_LOCATION] [-target-globus-location TARGET_GLOBUS_LOCATION] [-condor-arch ARCH] [-condor-os OS] [-history HISTORY_DIRECTORY] [-scratch-dir-base SCRATCH_DIRECTORY] [-enable-syslog] [-stdio-log LOG_DIRECTORY] [-log-pattern PATTERN] [-log-levels LEVELS] [-state-file-dir STATE_DIRECTORY] [-globus-tcp-port-range PORT_RANGE] [-globus-tcp-source-range SOURCE_RANGE] [-x509-cert-dir TRUSTED_CERTIFICATE_DIRECTORY] [-cache-location GASS_CACHE_DIRECTORY] [-k] [-extra-envvars VAR=VAL,...] [-seg-module SEG_MODULE] [-audit-directory AUDIT_DIRECTORY] [-globus-toolkit-version TOOLKIT_VERSION] [-disable-streaming] [-service-tag SERVICE_TAG]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-job-manager</b> program is a servivce which starts and controls GRAM jobs which are executed by a local resource management system, such as LSF or Condor. The <b>globus-job-manager</b> program is typically started by the <b>globus-gatekeeper</b> program and not directly by a user. It runs until all jobs it is managing have terminated or its delegated credentials have expired.</p>
<p>Typically, users interact with the <b>globus-job-manager</b> program via client applications such as <b>globusrun</b>, <b>globus-job-submit</b>, or tools such as CoG jglobus or Condor-G.</p>
<p>The full set of command-line options to <b>globus-job-manager</b> consists of:</p>
<p><b>-help</b></p>
<p>Display a help message to standard error and exit</p>
<p><b>-type </b><b></b><i>LRM</i></p>
<p>Execute jobs using the local resource manager named <i>LRM</i>.</p>
<p><b>-conf </b><b></b><i>CONFIG_PATH</i></p>
<p>Read additional command-line arguments from the file <i>CONFIG_PATH</i>. If present, this must be the first command-line argument to the <b>globus-job-manager</b> program.</p>
<p><b>-globus-host-manufacturer </b><b></b><i>MANUFACTURER</i></p>
<p>Indicate the manufacturer of the system which the jobs will execute on. This parameter sets the value of the $(GLOBUS_HOST_MANUFACTURER) RSL substitution to <i>MANUFACTURER</i></p>
<p><b>-globus-host-cputype </b><b></b><i>CPUTYPE</i></p>
<p>Indicate the CPU type of the system which the jobs will execute on. This parameter sets the value of the $(GLOBUS_HOST_CPUTYPE) RSL substitution to <i>CPUTYPE</i></p>
<p><b>-globus-host-osname </b><b></b><i>OSNAME</i></p>
<p>Indicate the operating system type of the system which the jobs will execute on. This parameter sets the value of the $(GLOBUS_HOST_OSNAME) RSL substitution to <i>OSNAME</i></p>
<p><b>-globus-host-osversion </b><b></b><i>OSVERSION</i></p>
<p>Indicate the operating system version of the system which the jobs will execute on. This parameter sets the value of the $(GLOBUS_HOST_OSVERSION) RSL substitution to <i>OSVERSION</i></p>
<p><b>-globus-gatekeeper-host </b><b></b><i>HOST</i></p>
<p>Indicate the host name of the machine which the job was submitted to. This parameter sets the value of the $(GLOBUS_GATEKEEPER_HOST) RSL substitution to <i>HOST</i></p>
<p><b>-globus-gatekeeper-port </b><b></b><i>PORT</i></p>
<p>Indicate the TCP port number of gatekeeper to which jobs are submitted to. This parameter sets the value of the $(GLOBUS_GATEKEEPER_PORT) RSL substitution to <i>PORT</i></p>
<p><b>-globus-gatekeeper-subject </b><b></b><i>SUBJECT</i></p>
<p>Indicate the X.509 identity of the gatekeeper to which jobs are submitted to. This parameter sets the value of the $(GLOBUS_GATEKEEPER_SUBJECT) RSL substitution to <i>SUBJECT</i></p>
<p><b>-home </b><b></b><i>GLOBUS_LOCATION</i></p>
<p>Indicate the path where the Grid Community Toolkit(r) is installed on the service node. This is used by the job manager to locate its support and configuration files.</p>
<p><b>-target-globus-location </b><b></b><i>TARGET_GLOBUS_LOCATION</i></p>
<p>Indicate the path where the Grid Community Toolkit(r) is installed on the execution host. If this is omitted, the value specified as a parameter to <i>-home</i> is used. This parameter sets the value of the $(GLOBUS_LOCATION) RSL substitution to <i>TARGET_GLOBUS_LOCATION</i></p>
<p><b>-history </b><b></b><i>HISTORY_DIRECTORY</i></p>
<p>Configure the job manager to write job history files to <i>HISTORY_DIRECTORY</i>. These files are described in the FILES section below.</p>
<p><b>-scratch-dir-base </b><b></b><i>SCRATCH_DIRECTORY</i></p>
<p>Configure the job manager to use <i>SCRATCH_DIRECTORY</i> as the default scratch directory root if a relative path is specified in the job RSL’s scratch_dir attribute.</p>
<p><b>-enable-syslog</b></p>
<p>Configure the job manager to write log messages via syslog. Logging is further controlled by the argument to the <i>-log-levels</i> parameter described below.</p>
<p><b>-log-pattern </b><b></b><i>PATTERN</i></p>
<p>Configure the job manager to write log messages to files named by the string <i>PATTERN</i>. The <i>PATTERN</i> string may contain job-independent RSL substitutions such as $(HOME), $(LOGNAME), etc, as well as the special RSL substition $(DATE) which will be resolved at log time to the date in YYYYMMDD form.</p>
<p><b>-stdio-log </b><b></b><i>LOG_DIRECTORY</i></p>
<p>Configure the job manager to write log messages to files in the <i>LOG_DIRECTORY</i> directory. This is a backward-compatible parameter, equivalent to '-log-pattern '.</p>
<p><b>-log-levels </b><b></b><i>LEVELS</i></p>
<p>Configure the job manager to write log messages of certain levels to syslog and/or log files. The available log levels are FATAL, ERROR, WARN, INFO, DEBUG, and TRACE. Multiple values can be combined with the | character. The default value of logging when enabled is FATAL|ERROR.</p>
<p><b>-state-file-dir </b><b></b><i>STATE_DIRECTORY</i></p>
<p>Configure the job manager to write state files to <i>STATE_DIRECTORY</i>. If not specified, the job manager uses the default of $GLOBUS_LOCATION/tmp/gram_job_state/. This directory must be writable by all users and be on a file system which supports POSIX advisory file locks. . This directory must be writable by all users and be on a file system which supports POSIX advisory file locks.</p>
<p><b>-globus-tcp-port-range </b><b></b><i>PORT_RANGE</i></p>
<p>Configure the job manager to restrict its TCP/IP communication to use ports in the range described by <i>PORT_RANGE</i>. This value is also made available in the job environment via the GLOBUS_TCP_PORT_RANGE environment variable.</p>
<p><b>-globus-tcp-source-range </b><b></b><i>SOURCE_RANGE</i></p>
<p>Configure the job manager to restrict its TCP/IP communication to use source ports in the range described by <i>SOURCE_RANGE</i>. This value is also made available in the job environment via the GLOBUS_TCP_SOURCE_RANGE environment variable.</p>
<p><b>-x509-cert-dir </b><b></b><i>TRUSTED_CERTIFICATE_DIRECTORY</i></p>
<p>Configure the job manager to search <i>TRUSTED_CERTIFICATE_DIRECTORY</i> for its list of trusted CA certificates and their signing policies. This value is also made available in the job environment via the X509_CERT_DIR environment variable.</p>
<p><b>-cache-location </b><b></b><i>GASS_CACHE_DIRECTORY</i></p>
<p>Configure the job manager to use the path <i>GASS_CACHE_DIRECTORY</i> for its temporary GASS-cache files. This value is also made available in the job environment via the GLOBUS_GASS_CACHE_DEFAULT environment variable.</p>
<p><b>-k</b></p>
<p>Configure the job manager to assume it is using Kerberos for authentication instead of X.509 certificates. This disables some certificate-specific processing in the job manager.</p>
<p><b>-extra-envvars </b><b></b><i>VAR=VAL,...</i></p>
<p>Configure the job manager to define a set of environment variables in the job environment beyond those defined in the base job environment. The format of the parameter to this argument is a comma-separated sequence of VAR=VAL pairs, where VAR is the variable name and VAL is the variable’s value. If the value is not specified, then the value of the variable in the job manager’s environment is used. This option may be present multiple times on the command-line or the job manager configuration file to append multiple environment settings.</p>
<p><b>-seg-module </b><b></b><i>SEG_MODULE</i></p>
<p>Configure the job manager to use the schedule event generator module named by <i>SEG_MODULE</i> to detect job state changes events from the local resource manager, in place of the less efficient polling operations used in GT2. To use this, one instance of the <b>globus-job-manager-event-generator</b> must be running to process events for the LRM into a generic format that the job manager can parse.</p>
<p><b>-audit-directory </b><b></b><i>AUDIT_DIRECTORY</i></p>
<p>Configure the job manager to write audit records to the directory named by <i>AUDIT_DIRECTORY</i>. This records can be loaded into a database using the <b>globus-gram-audit</b> program.</p>
<p><b>-globus-toolkit-version </b><b></b><i>TOOLKIT_VERSION</i></p>
<p>Configure the job manager to use <i>TOOLKIT_VERSION</i> as the version for audit and usage stats records.</p>
<p><b>-service-tag </b><b></b><i>SERVICE_TAG</i></p>
<p>Configure the job manager to use <i>SERVICE_TAG</i> as a unique identifier to allow multiple GRAM instances to use the same job state directories without interfering with each other’s jobs. If not set, the value untagged will be used.</p>
<p><b>-disable-streaming</b></p>
<p>Configure the job manager to disable file streaming. This is propagated to the LRM script interface but has no effect in GRAM5.</p>
<p><b>-condor-arch </b><b></b><i>ARCH</i></p>
<p>Set the architecture specification for condor jobs to be <i>ARCH</i> in job classified ads generated by the GRAM5 codnor LRM script. This is required for the condor LRM but ignored for all others.</p>
<p><b>-condor-os </b><b></b><i>OS</i></p>
<p>Set the operating system specification for condor jobs to be <i>OS</i> in job classified ads generated by the GRAM5 codnor LRM script. This is required for the condor LRM but ignored for all others.</p> <h2>ENVIRONMENT</h2>
<p>If the following variables affect the execution of <b>globus-job-manager</b></p>
<p><b>HOME</b></p>
<p>User’s home directory.</p>
<p><b>LOGNAME</b></p>
<p>User’s name.</p>
<p><b>JOBMANAGER_SYSLOG_ID</b></p>
<p>String to prepend to syslog audit messages.</p>
<p><b>JOBMANAGER_SYSLOG_FAC</b></p>
<p>Facility to log syslog audit messages as.</p>
<p><b>JOBMANAGER_SYSLOG_LVL</b></p>
<p>Priority level to use for syslog audit messages.</p>
<p><b>GATEKEEPER_JM_ID</b></p>
<p>Job manager ID to be used in syslog audit records.</p>
<p><b>GATEKEEPER_PEER</b></p>
<p>Peer information to be used in syslog audit records</p>
<p><b>GLOBUS_ID</b></p>
<p>Credential information to be used in syslog audit records</p>
<p><b>GLOBUS_JOB_MANAGER_SLEEP</b></p>
<p>Time (in seconds) to sleep when the job manager is started. [For debugging purposes only]</p>
<p><b>GRID_SECURITY_HTTP_BODY_FD</b></p>
<p>File descriptor of an open file which contains the initial job request and to which the initial job reply should be sent. This file descriptor is inherited from the <b>globus-gatekeeper</b>.</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to the X.509 user proxy which was delegated by the client to the <b>globus-gatekeeper</b> program to be used by the job manager.</p>
<p><b>GRID_SECURITY_CONTEXT_FD</b></p>
<p>File descriptor containing an exported security context that the job manager should use to reply to the client which submitted the job.</p>
<p><b>GLOBUS_TCP_PORT_RANGE</b></p>
<p>Default range of allowed TCP ports to listen on. The <i>-globus-tcp-port-range</i> command-line option overrides this.</p>
<p><b>GLOBUS_TCP_SOURCE_RANGE</b></p>
<p>Default range of allowed TCP ports to bind to. The <i>-globus-tcp-source-range</i> command-line option overrides this.</p> <h2>FILES</h2>
<p><b>$HOME/.globus/job/HOSTNAME/LRM.TAG.red</b></p>
<p>Job manager delegated user credential.</p>
<p><b>$HOME/.globus/job/HOSTNAME/LRM.TAG.lock</b></p>
<p>Job manager state lock file.</p>
<p><b>$HOME/.globus/job/HOSTNAME/LRM.TAG.pid</b></p>
<p>Job manager pid file.</p>
<p><b>$HOME/.globus/job/HOSTNAME/LRM.TAG.sock</b></p>
<p>Job manager socket for inter-job manager communications.</p>
<p><b>$HOME/.globus/job/HOSTNAME/JOB_ID/</b></p>
<p>Job-specific state directory.</p>
<p><b>$HOME/.globus/job/HOSTNAME/JOB_ID/stdin</b></p>
<p>Standard input which has been staged from a remote URL.</p>
<p><b>$HOME/.globus/job/HOSTNAME/JOB_ID/stdout</b></p>
<p>Standard output which will be staged from a remote URL.</p>
<p><b>$HOME/.globus/job/HOSTNAME/JOB_ID/stderr</b></p>
<p>Standard error which will be staged from a remote URL.</p>
<p><b>$HOME/.globus/job/HOSTNAME/JOB_ID/x509_user_proxy</b></p>
<p>Job-specific delegated credential.</p>
<p><b>$GLOBUS_LOCATION/tmp/gram_job_state/job.HOSTNAME.JOB_ID</b></p>
<p>Job state file.</p>
<p><b>$GLOBUS_LOCATION/tmp/gram_job_state/job.HOSTNAME.JOB_ID.lock</b></p>
<p>Job state lock file. In most cases this will be a symlink to the job manager lock file.</p>
<p><b>$GLOBUS_LOCATION/etc/globus-job-manager.conf</b></p>
<p>Default location of the global job manager configuration file.</p>
<p><b>$GLOBUS_LOCATION/etc/grid-services/jobmanager-LRM</b></p>
<p>Default location of the LRM-specific gatekeeper configuration file.</p>
<p><b>$GLOBUS_LOCATION/etc/globus/gram/job—manager.rvf</b></p>
<p>Default location of the site-specific job manager RSL validation file.</p>
<p><b>$GLOBUS_LOCATION/etc/globus/gram/lrm.rvf</b></p>
<p>Default location of the site-specific job manager RSL validation file for the named lrm.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-globusrun/">globusrun</a>(1), <a href="/docs/linux/man/8-globus-gatekeeper/">globus-gatekeeper</a>(8), <a href="/docs/linux/man/1-globus-personal-gatekeeper/">globus-personal-gatekeeper</a>(1), <a href="/docs/linux/man/8-globus-gram-audit/">globus-gram-audit</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
