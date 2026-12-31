---

title: "condor_update_machine_ad(1)"
name: "condor_update_machine_ad"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_update_machine_ad/"
description: "condor_update_machine_ad – HTCondor Manual"
---

<p>condor_update_machine_ad – HTCondor Manual</p>
<p>update a machine ClassAd</p>
 <h2>SYNOPSIS</h2>
<p>condor_update_machine_ad [-help | -version ]</p><p>condor_update_machine_ad [-pool centralmanagerhostname[:portnumber]] [-name startdname] path/to/update-ad</p><h2>DESCRIPTION</h2>
<p><i>condor_update_machine_ad</i> modifies the specified <i>condor_startd</i> daemon's machine ClassAd. The ClassAd in the file given by <b>path/to/update-ad</b> represents the changed attributes. The changes persists until the <i>condor_startd</i> restarts. If no file is specified on the command line, <i>condor_update_machine_ad</i> reads the update ClassAd from <b>stdin</b>.</p>
<p>Contents of the file or <b>stdin</b> must contain a complete ClassAd. Each line must be terminated by a newline character, including the last line of the file. Lines are of the form</p> 
<pre>&lt;attribute&gt; = &lt;value&gt;
</pre>
<p>Changes to certain ClassAd attributes will cause the <i>condor_startd</i> to regenerate values for other ClassAd attributes. An example of this is setting HasVM &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#HasVM&quot;&gt;. This will cause OfflineUniverses &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#OfflineUniverses&quot;&gt;, VMOfflineTime &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#VMOfflineTime&quot;&gt;, and VMOfflineReason &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#VMOfflineReason&quot;&gt; to change.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information and exit</dd> 
<dt><b>-version</b></dt> 
<dd>Display the HTCondor version and exit</dd> 
<dt><b>-pool</b> <i>centralmanagerhostname[:portnumber]</i></dt> 
<dd>Specify a pool by giving the central manager's host name and an optional port number</dd> 
<dt><b>-name</b> <i>startdname</i></dt> 
<dd>Send the command to a machine identified by <i>startdname</i></dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p>This tool is intended for the use of system administrators when dealing with offline universes.</p> <h2>EXAMPLES</h2>
<p>To re-enable matching with the VM universe jobs, place on <b>stdin</b> a complete ClassAd (including the ending newline character) to change the value of ClassAd attribute HasVM &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#HasVM&quot;&gt;:</p> 
<pre>$ echo &quot;HasVM = True
&quot; | condor_update_machine_ad
</pre>
<p>To prevent vm universe jobs from matching with the machine:</p> 
<pre>$ echo &quot;HasVM = False
&quot; | condor_update_machine_ad
</pre>
<p>To prevent vm universe jobs from matching with the machine and specify a reason:</p> 
<pre>$ echo &quot;HasVM = False
VMOfflineReason = \&quot;Cosmic rays.\&quot;
&quot; | condor_update_machine_ad
</pre>
<p>Note that the quotes around the reason are required by ClassAds, and they must be escaped because of the shell. Using a file instead of <b>stdin</b> may be preferable in these situations, because neither quoting nor escape characters are needed.</p> <h2>EXIT STATUS</h2>
<p><i>condor_update_machine_ad</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
