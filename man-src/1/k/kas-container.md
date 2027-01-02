---
title: "kas-container(1)"
name: "kas-container"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-container/"
description: "kas-container – a setup tool for bitbake based projects"
---

<p>kas-container – a setup tool for bitbake based projects</p> <h2>SYNOPSIS</h2>
<pre><code>kas-container [OPTIONS] { build | shell } [KASOPTIONS] [KASFILE]
kas-container [OPTIONS] { checkout | dump | lock } [KASOPTIONS] [KASFILE]
kas-container [OPTIONS] { diff } [KASOPTIONS] config1 config2
kas-container [OPTIONS] for-all-repos [KASOPTIONS] [KASFILE] COMMAND
kas-container [OPTIONS] { clean | cleansstate | cleanall | purge} [KASFILE]
kas-container [OPTIONS] menu [KCONFIG]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>kas-container</b> script is a wrapper to run <i>kas</i> inside a build container. It gives fine grained control over the data that is mapped into the build and decouples the build environment from the host system. For details, see Environment Variables. The wrapper also takes care of mounting the necessary directories and setting up the environment variables inside the container.</p>
<p><b>Note:</b></p> <p>The <b>kas-container</b> script has limited support for Git worktrees. Regular Git operations on the checked-out repository are supported. However, executing any <b>git worktree ...</b> command inside the container is not allowed.</p><p>By default <b>kas-container</b> uses the official images provided by the kas project: <b>ghcr.io/siemens/kas/kas[-isar]:&lt;version&gt;</b>. To specify your own image set the <b>KAS_CONTAINER_IMAGE</b> environment variable. The <b>kas-container</b> script version should match the kas version inside the container. If kas detects that is was called from <b>kas-container</b> and the versions do not match, a warning is emitted. This limitation might be lessened in the future, once a stable interface between <b>kas-container</b> and kas is introduced.</p>
<p>From version <b>5.0</b> onward, kas offers images built on several base distributions. Select a distribution by setting the environment variable <b>KAS_CONTAINER_IMAGE_DISTRO</b> to the desired value (e.g. <b>debian-bookworm</b> or <b>debian-trixie</b>). The corresponding image tags follow the pattern <b>:&lt;version&gt;-&lt;base-distro&gt;</b> (e.g. <b>:5.0-debian-bookworm</b>). Alternatively, you can adjust <b>KAS_CONTAINER_IMAGE_DISTRO_DEFAULT</b> in the <b>kas-container</b> script if you copy this into your downstream layer already for encoding the supported kas version.</p>
<p>As container backends, Docker and Podman are supported. To force the use of podman over docker, set <b>KAS_CONTAINER_ENGINE=podman</b>. For details, see Environment Variables.</p>
<p>Running under docker in rootless mode &lt;https://docs.docker.com/engine/security/rootless/&gt; is partially supported. It is recommended to use a distinct <b>KAS_WORK_DIR</b> outside of the calling directory (repo-dir), as kas temporarily changes the ownership of the working directory during its operation. All files managed by kas (including the repos) must not be written to from the host. To completely remove all data managed by kas, use <b>kas-container purge</b>. This also restores the directory owners of the dirs passed to kas, so they can be removed from the host.</p>
<p><b>Note:</b></p> <p>The ISAR build system is compatible with rootless execution in <b>isar-rootless</b> mode only. The <b>isar</b> and <b>isar-privileged</b> modes fall back to the system docker or podman instance.</p><h2>KAS-CONTAINER COMMANDS</h2> <dl> 
<dt><b>build</b></dt> 
<dd>Check out repositories and build target.</dd> 
<dt><b>checkout</b></dt> 
<dd>Check out repositories but do not build.</dd> 
<dt><b>diff</b></dt> 
<dd>Compare two kas configurations.</dd> 
<dt><b>dump</b></dt> 
<dd>Check out repositories and write flat version of config to stdout.</dd> 
<dt><b>lock</b></dt> 
<dd>Create and update kas project lockfiles.</dd> 
<dt><b>shell</b></dt> 
<dd>Run a shell in the build environment.</dd> 
<dt><b>for-all-repos</b></dt> 
<dd>Run specified command in each repository.</dd> 
<dt><b>clean</b></dt> 
<dd>Clean build artifacts, keep sstate cache and downloads.</dd> 
<dt><b>cleansstate</b></dt> 
<dd>Clean build artifacts and sstate cache, keep downloads.</dd> 
<dt><b>cleanall</b></dt> 
<dd>Clean build artifacts, sstate cache and downloads.</dd> 
<dt><b>purge</b></dt> 
<dd>Remove all data managed by kas. Run with '--dry-run' to check what would be removed.</dd> 
<dt><b>menu</b></dt> 
<dd>Provide configuration menu and trigger configured build.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>--isar-privileged</b></dt> 
<dd>Run an Isar build in privileged mode. To force the use</dd> 
<dt><b>--isar-rootless</b></dt> 
<dd>Run an Isar build in rootless mode.</dd> 
<dt><b>--runtime-args</b></dt> 
<dd>Additional arguments to pass to the container runtime.</dd> 
<dt><b>-l<b>,</b><b> --log-level</b></b></dt> 
<dd>Set log level (default=info).</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version.</dd> 
<dt><b>--ssh-dir</b></dt> 
<dd>Directory containing SSH configurations.</dd> 
<dt><b>--ssh-agent</b></dt> 
<dd>Forward ssh-agent socket to the container.</dd> 
<dt><b>--aws-dir</b></dt> 
<dd>Directory containing AWScli configuration.</dd> 
<dt><b>--git-credential-store</b></dt> 
<dd>File path to the git credential store.</dd> 
<dt><b>--git-credential-socket</b></dt> 
<dd>Path to the git credential cache socket.</dd> 
<dt><b>--no-proxy-from-env</b></dt> 
<dd>Do not inherit proxy settings from environment.</dd> 
<dt><b>--repo-ro</b></dt> 
<dd>Mount current repository read-only</dd> 
<dt><b>--repo-rw</b></dt> 
<dd>Mount current repository writable</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show this help message and exit.</dd>
</dl><h2>SEE ALSO</h2>
<p><b>kas(1)</b>,</p> <h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
