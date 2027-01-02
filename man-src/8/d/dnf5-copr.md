---
title: "dnf5-copr(8)"
name: "dnf5-copr"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-copr/"
description: "dnf5-copr – Copr Command"
---

<p>dnf5-copr – Copr Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 copr &lt;subcommand&gt; [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>copr</b> command in <b>DNF5</b> is used to manage Copr repositories (add-ons provided by users/community/third-party) on the local system.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List Copr repositories.</pre>  </dd> 
<dt><b><b>enable &lt;project-spec&gt; [&lt;chroot&gt;]</b></b></dt> 
<dd> <pre>Download the repository info from a Copr server and install it as a <i>/etc/yum.repos.d/*.repo</i> file.</pre>  </dd> 
<dt><b><b>disable &lt;project-spec&gt;</b></b></dt> 
<dd> <pre>Disable specified Copr repository (if exists), keep <i>/etc/yum.repos.d/*.repo</i> file - just set enabled=0.</pre>  </dd> 
<dt><b><b>remove &lt;project-spec&gt;</b></b></dt> 
<dd> <pre>Remove specified Copr repository from the system. Also removes the <i>/etc/yum.repos.d/*.repo</i> file.</pre>  </dd> 
<dt><b><b>debug</b></b></dt> 
<dd> <pre>Print info about the system useful for debugging.</pre>  </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--hub</b></b></dt> 
<dd> <pre>Copr hub (the web-UI/API server) hostname. Defaults to <i>copr.fedorainfracloud.org</i>.</pre>  </dd>
</dl><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;project-spec&gt;</b></b></dt> 
<dd>Copr project ID to enable. Use either a format OWNER/PROJECT or HUB/OWNER/PROJECT. <p>HUB can be either the Copr frontend hostname (e.g. <i>copr.fedorainfracloud.org</i>) or the shortcut (e.g. <i>fedora</i>). If HUB is not specified, the default one, or <i>--hub &lt;ARG&gt;</i>, is used.</p> <p>OWNER is either a username, or a @groupname.</p> <p>PROJECT can be a simple project name, or a &quot;project directory&quot; containing colons, e.g. <i>project:custom:123</i>.</p> <p>Example: <i>fedora/@footeam/coolproject</i>.</p> </dd> 
<dt><b><b>&lt;chroot&gt;</b></b></dt> 
<dd>Chroot specified in the NAME-RELEASE-ARCH format, e.g. <i>fedora-rawhide-ppc64le</i>. When not specified, the <i>dnf copr</i> command attempts to detect it.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 copr enable rhscl/perl516 epel-6-x86_64</b></b></dt> 
<dd> <pre>Enable the rhscl/perl516 Copr repository, using the epel-6-x86_64 chroot.</pre>  </dd> 
<dt><b><b>dnf5 copr disable rhscl/perl516</b></b></dt> 
<dd> <pre>Disable the rhscl/perl516 Copr repository</pre>  </dd> 
<dt><b><b>dnf5 copr list</b></b></dt> 
<dd> <pre>List Copr repositories configured on the system.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
