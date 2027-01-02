---
title: "ch-run-oci(1)"
name: "ch-run-oci"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch-run-oci/"
description: "ch-run-oci – OCI wrapper for \"ch-run\""
---

<p>ch-run-oci – OCI wrapper for &quot;ch-run&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>$ ch-run-oci OPERATION [ARG ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b></p> <p>This command is experimental. Features may be incomplete and/or buggy. The quality of code is not yet up to the usual Charliecloud standards, and error handling is poor. Please report any issues you find, so we can fix them!</p><p>Open Containers Initiative (OCI) wrapper for <b>ch-run(1)</b>. You probably don’t want to run this command directly; it is intended to interface with other software that expects an OCI runtime. The current goal is to support completely unprivileged image building (e.g. <b>buildah</b> <b>--runtime=ch-run-oci</b>) rather than general OCI container running.</p>
<p><i>Support of the OCI runtime specification is only partial.</i> This is for two reasons. First, it’s an experimental and incomplete feature. More importantly, the philosophy and goals of OCI differ significantly from those of Charliecloud. Key differences include:</p> <ul> <li>OCI is designed to run services, while Charliecloud is designed to run scientific applications.</li> <li>OCI containers are persistent things with a complex lifecycle, while Charliecloud containers are simply UNIX processes.</li> <li>OCI expects support for a variety of namespaces, while Charliecloud supports user and mount, no more and no less.</li> <li>OCI expects runtimes to maintain a supervisor process in addition to user processes; Charliecloud has no need for this.</li> <li>OCI expects runtimes to maintain state throughout the container lifecycle in a location independent from the caller.</li>
</ul>
<p>For these reasons, <b>ch-run-oci</b> is a bit of a kludge, and much of what it does is provide scaffolding to satisfy OCI requirements.</p>
<p>Which OCI features are and are not supported is provided in the rest of this man page, and technical analysis and discussion are in the Contributor’s Guide.</p>
<p>This command supports OCI version 1.0.0 only and fails with an error if other versions are offered.</p> <h2>OPERATIONS</h2>
<p>All OCI operations are accepted, but some are no-ops or merely scaffolding to satisfy the caller. For comparison, see also:</p> <ul> <li>OCI runtime and lifecycle spec &lt;https://github.com/opencontainers/runtime-spec/blob/master/runtime.md&gt;</li> <li>The runc man pages &lt;https://github.com/opencontainers/runc/tree/master/man&gt;</li>
</ul><h3><b>create</b></h3> 
<pre>$ ch-run-oci create --bundle DIR --pid-file FILE [--no-new-keyring] CONTAINER_ID
</pre>
<p>Create a container. Charliecloud does not have separate create and start phases, so this operation only sets up OCI-related scaffolding.</p>
<p>Arguments:</p> <dl> 
<dt><b><b>--bundle DIR</b></b></dt> 
<dd>Directory containing the OCI bundle. This must be <b>/tmp/buildahYYY</b>, where <b>YYY</b> matches <b>CONTAINER_ID</b> below.</dd> 
<dt><b><b>--pid-file FILE</b></b></dt> 
<dd>Filename to write the “container” process PID to. Note that for Charliecloud, the process given is fake; see above. This must be <b>DIR/pid</b>, where <b>DIR</b> is given by <b>--bundle</b>.</dd> 
<dt><b><b>--no-new-keyring</b></b></dt> 
<dd>Ignored. (Charliecloud does not implement session keyrings.)</dd> 
<dt><b><b>CONTAINER_ID</b></b></dt> 
<dd>String to use as the container ID. This must be <b>buildah-buildahYYY</b>, where <b>YYY</b> matches <b>DIR</b> above.</dd>
</dl>
<p>Unsupported arguments:</p> <dl> 
<dt><b><b>--console-socket PATH</b></b></dt> 
<dd>UNIX socket to pass pseudoterminal file descriptor. Charliecloud does not support pseudoterminals; fail with an error if this argument is given. For Buildah, redirect its input from <b>/dev/null</b> to prevent it from requesting a pseudoterminal.</dd>
</dl>
<h3><b>delete</b></h3> 
<pre>$ ch-run-oci delete CONTAINER_ID
</pre>
<p>Clean up the OCI-related scaffolding for specified container.</p> <h3><b>kill</b></h3> 
<pre>$ ch-run-oci kill CONTAINER_ID
</pre>
<p>No-op.</p> <h3><b>start</b></h3> 
<pre>$ ch-run-oci start CONTAINER_ID
</pre>
<p>Eexecute the user command specified at create time in a Charliecloud container.</p> <h3><b>state</b></h3> 
<pre>$ ch-run-oci state CONTAINER_ID
</pre>
<p>Print the state of the given container on standard output as an OCI compliant JSON document.</p> <h2>UNSUPPORTED OCI FEATURES</h2>
<p>As noted above, various OCI features are not supported by Charliecloud. We have tried to guess which features would be essential to callers; <b>ch-run-oci</b> fails with an error if these are requested. Otherwise, the request is simply ignored.</p>
<p>We are interested in hearing about scientific-computing use cases for unsupported features, so we can add support for things that are needed.</p>
<p>Our goal is for this man page to be comprehensive: every OCI runtime feature should either work or be listed as unsupported.</p>
<p>Unsupported features that are an error:</p> <ul> <li>Pseudoterminals</li> <li>Hooks (prestart, poststart, and prestop)</li> <li>Annotations</li> <li>Joining existing namespaces</li> <li>Intel Resource Director Technology (RDT)</li>
</ul>
<p>Unsupported features that are ignored:</p> <ul> <li>Mounts other than the root filesystem</li> <li>User/group mappings beyond one user mapped to EUID and one group mapped to EGID</li> <li>Disabling <b>prctl(PR_SET_NO_NEW_PRIVS)</b></li> <li>Root filesystem propagation mode</li> <li><b>sysctl</b> directives</li> <li>masked and read-only paths (remaining unprivileged protects you)</li> <li>Capabilities</li> <li>rlimits</li> <li>Devices (all devices are inherited from the host)</li> <li>cgroups</li> <li>seccomp</li> <li>SELinux</li> <li>AppArmor</li> <li>Container hostname setting</li>
</ul>
<h2>ENVIRONMENT VARIABLES</h2> <dl> 
<dt><b><b>CH_LOG_FILE</b></b></dt> 
<dd>If set, append log chatter to this file, rather than standard error. This is useful for debugging situations where standard error is consumed or lost. <p>Also sets verbose mode if not already set (equivalent to <b>--verbose</b>).</p> </dd> 
<dt><b><b>CH_LOG_FESTOON</b></b></dt> 
<dd>If set, prepend PID and timestamp to logged chatter.</dd> 
<dt><b><b>CH_XATTRS</b></b></dt> 
<dd>If set, save xattrs in the build cache and restore them when rebuilding from the cache (equivalent to <b>--xattrs</b>).</dd>
</dl><p><b>CH_RUN_OCI_HANG</b></p> <p>If set to the name of a command (e.g., <b>create</b>), sleep indefinitely when that command is invoked. The purpose here is to halt a build so it can be examined and debugged.</p><h2>REPORTING BUGS</h2>
<p>If Charliecloud was obtained from your Linux distribution, use your distribution’s bug reporting procedures.</p>
<p>Otherwise, report bugs to: &lt;https://github.com/hpc/charliecloud/issues&gt;</p> <h2>SEE ALSO</h2>
<p>charliecloud(7)</p>
<p>Full documentation at: &lt;&lt;https://hpc.github.io/charliecloud&gt;&gt;</p> <h2>Copyright</h2>
<p>contributors to the Charliecloud project, which has been established as “Charliecloud a Series of LF Projects, LLC”. For web site terms of use, trademark policy, and related information, please see: https://lfprojects.org.</p>
