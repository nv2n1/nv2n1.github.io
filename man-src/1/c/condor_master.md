---

title: "condor_master(1)"
name: "condor_master"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_master/"
description: "condor_master – HTCondor Manual"
---

<p>condor_master – HTCondor Manual</p>
<p>The master HTCondor Daemon</p>

 <h2>SYNOPSIS</h2>
<pre><code>condor_master</code></pre><h2>DESCRIPTION</h2>
<p>This daemon is responsible for keeping all the rest of the HTCondor daemons running on each machine in your pool. It spawns the other daemons, and periodically checks to see if there are new binaries installed for any of them. If there are, the <i>condor_master</i> will restart the affected daemons. In addition, if any daemon crashes, the <i>condor_master</i> will send e-mail to the HTCondor Administrator of your pool and restart the daemon. The <i>condor_master</i> also supports various administrative commands that let you start, stop or reconfigure daemons remotely. The <i>condor_master</i> will run on every machine in your HTCondor pool, regardless of what functions each machine are performing. Additionally, on Linux platforms, if you start the <i>condor_master</i> as root, it will tune (but never decrease) certain kernel parameters important to HTCondor's performance.</p>
<p>The DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt; configuration macro is used by the <i>condor_master</i> to provide a per-machine list of daemons that should be started and kept running. For daemons that are specified in the DC_DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DC_DAEMON_LIST&quot;&gt; configuration macro, the <i>condor_master</i> daemon will spawn them automatically appending a <i>-f</i> argument. For those listed in DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DAEMON_LIST&quot;&gt;, but not in DC_DAEMON_LIST &lt;href=&quot;../admin-manual/configuration/master.html#DC_DAEMON_LIST&quot;&gt;, there will be no <i>-f</i> argument.</p>
<p>The <i>condor_master</i> creates certain directories necessary for its proper functioning on start-up if they don't already exist, using the values of the configuration settings EXECUTE &lt;href=&quot;../admin-manual/configuration/global.html#EXECUTE&quot;&gt;, LOCAL_DIR &lt;href=&quot;../admin-manual/configuration/global.html#LOCAL_DIR&quot;&gt;, <b>LOCAL_DISK_LOCK_DIR</b>, LOCAL_UNIV_EXECUTE &lt;href=&quot;../admin-manual/configuration/schedd.html#LOCAL_UNIV_EXECUTE&quot;&gt;, LOCK &lt;href=&quot;../admin-manual/configuration/global.html#LOCK&quot;&gt;, LOG &lt;href=&quot;../admin-manual/configuration/global.html#LOG&quot;&gt;, RUN &lt;href=&quot;../admin-manual/configuration/global.html#RUN&quot;&gt;, SEC_CREDENTIAL_DIRECTORY_KRB &lt;href=&quot;../admin-manual/configuration/security.html#SEC_CREDENTIAL_DIRECTORY_KRB&quot;&gt;, SEC_CREDENTIAL_DIRECTORY_OAUTH &lt;href=&quot;../admin-manual/configuration/security.html#SEC_CREDENTIAL_DIRECTORY_OAUTH&quot;&gt;, SEC_PASSWORD_DIRECTORY &lt;href=&quot;../admin-manual/configuration/security.html#SEC_PASSWORD_DIRECTORY&quot;&gt;, SEC_TOKEN_SYSTEM_DIRECTORY &lt;href=&quot;../admin-manual/configuration/security.html#SEC_TOKEN_SYSTEM_DIRECTORY&quot;&gt;, and SPOOL &lt;href=&quot;../admin-manual/configuration/global.html#SPOOL&quot;&gt;.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-n</b> <i>name</i></dt> 
<dd>Provides an alternate name for the <i>condor_master</i> to override that given by the MASTER_NAME &lt;href=&quot;../admin-manual/configuration/master.html#MASTER_NAME&quot;&gt; configuration variable.</dd>
</dl>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
