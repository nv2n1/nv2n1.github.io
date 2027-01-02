---
title: "dnf5-needs-restarting(8)"
name: "dnf5-needs-restarting"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-needs-restarting/"
description: "dnf5-needs-restarting – Needs-restarting Command"
---

<p>dnf5-needs-restarting – Needs-restarting Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 needs-restarting [-p | --processes [-e | --exclude-services]] [-s | --services] [-r | --reboothint] [--json]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>needs-restarting</b> command determines whether the system should be rebooted to fully apply changes from package installations and upgrades. Without any options, <b>dnf5 needs-restarting</b> will report whether any important packages were installed or upgraded since boot. This set of important packages includes the kernel, systemd, each package listed here: &lt;https://access.redhat.com/solutions/27943&gt;, and any package marked with a <b>reboot_suggested</b> advisory.</p>
<p>The <b>needs-restarting</b> command will exit with code 1 if a reboot is recommended, or, when invoked with <b>--services</b>, if any systemd service needs restarting. If no action is recommended, <b>needs-restarting</b> will exit with code 0.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-p, --processes</b></b></dt> 
<dd> <pre>List processes that need restarting. If the package that provides the executable running, or any of its dependencies, have been updated since the process started, then restarting the process will be recommended.</pre>  </dd> 
<dt><b><b>-e, --exclude-services</b></b></dt> 
<dd> <pre>Used with the <b>-p, --processes</b> option and will filter out any processes that are handled by systemd services.</pre>  </dd> 
<dt><b><b>-s, --services</b></b></dt> 
<dd> <pre>List systemd services that need restarting. If the package that provides the service, or any of its dependencies, have been updated since the service started, then restarting the service will be recommended. Note that this approach is quite aggressive to recommend a restart when one may not be strictly necessary.</pre>  </dd> 
<dt><b><b>-r, --reboothint</b></b></dt> 
<dd> <pre>Has no effect, kept for compatibility with DNF 4. &quot;dnf4 needs-restarting -r&quot; provides the same functionality as &quot;dnf5 needs-restarting&quot;.</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format for machine-readable results.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2> <dl> 
<dt>•</dt> 
<dd><b>dnf5 needs-restarting --json</b></dd>
</dl><p>The command returns a JSON array containing a single object with the reboot hint information. The object contains the following fields:</p> <ul> <li><b>type</b> (string) - Type of output, always &quot;reboot&quot;.</li> <li><b>reboot_required</b> (boolean) - Whether a reboot is required.</li> <li><b>packages</b> (array of strings) - List of packages that were updated since boot-up.</li> <li><b>documentation</b> (string) - Link to documentation explaining the reboot requirement.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>dnf5 needs-restarting --services --json</b></dd>
</dl><p>The command returns a JSON array of objects, each describing a systemd service that needs restarting. Each object contains the following fields:</p> <ul> <li><b>type</b> (string) - Type of output, always &quot;unit&quot;.</li> <li><b>unit</b> (string) - Name of the systemd service.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>dnf5 needs-restarting --processes --json</b></dd>
</dl><p>The command returns a JSON array of objects, each describing a running process that needs restarting. Each object contains the following fields:</p> <ul> <li><b>type</b> (string) - Type of output, always &quot;process&quot;.</li> <li><b>pid</b> (integer) - Process ID.</li> <li><b>cmdline</b> (array of strings) - Command line of the process.</li> <li><b>package</b> (string) - Package providing the executable.</li>
</ul>
<p>The <b>--json</b> option can be combined with <b>--exclude-services</b> when using <b>--processes</b> to filter out processes managed by systemd services (e.g. <b>dnf5 needs-restarting --processes --exclude-services --json</b>).</p>
<p>For empty results for services or processes, the commands return <b>[]</b>. For reboot hints, even if no reboot is recommended, the command returns a JSON array containing a single object with <b>reboot_required</b> set to false, an empty array of <b>packages</b>, and the <b>documentation</b> link.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
