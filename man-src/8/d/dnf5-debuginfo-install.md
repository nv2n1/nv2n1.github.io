---
title: "dnf5-debuginfo-install(8)"
name: "dnf5-debuginfo-install"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-debuginfo-install/"
description: "dnf5-debuginfo-install – Debuginfo-Install Command"
---

<p>dnf5-debuginfo-install – Debuginfo-Install Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 debuginfo-install [options] &lt;package-spec-NPFB&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Install the associated debuginfo packages for a given package specification. The command temporary enables corresponding debug repository for each enabled repository using following algorithm. When enabled repository ID has suffix <i>-rpm</i> then it enables &lt;ID&gt;-debug-rpms. When enabled repository does not have suffix <i>-rpm</i> it enables repository using pattern &lt;ID&gt;-debuginfo.</p>
<p>When regular upgrade of debuginfo packages is expected, then it requires enabling of debug repository permanently using <i>config-manager</i> command.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not available in repositories. All available packages will be installed.</pre>  </dd>
</dl><dl> 
<dt><b><b>--offline</b></b></dt> 
<dd> <pre>Store the transaction to be performed offline. See offline command, <b>dnf5-offline(8)</b>.</pre>  </dd>
</dl><dl> 
<dt><b><b>--transient</b></b></dt> 
<dd>Applicable only on bootc (bootable containers) systems. Perform transactions using a transient overlay which will be lost on the next reboot. See also the persistence configuration option.</dd> 
<dt><b><b>--store=PATH</b></b></dt> 
<dd> <pre>Store the current transaction in a directory at the specified <b>PATH</b> instead of running it.
The stored transaction can be performed by the replay command, <b>dnf5-replay(8)</b>.
Note that repository ids in the stored transaction are mangled to <b>@stored_transaction(repo_id)</b> this is required
because during replaying the stored repositories are recreated and they might collide with already present repositories
(this doesn't apply to the special @System repository).</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf debuginfo-install foobar</b></b></dt> 
<dd>Install the debuginfo packages for the foobar package.</dd> 
<dt><b><b>dnf upgrade --enablerepo=*-debuginfo &lt;package-name&gt;-debuginfo</b></b></dt> 
<dd>Upgrade debuginfo package of a &lt;package-name&gt;.</dd> 
<dt><b><b>dnf upgrade --enablerepo=*-debuginfo &quot;*-debuginfo&quot;</b></b></dt> 
<dd>Upgrade all debuginfo packages.</dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
