---
title: "apt-forktracer(8)"
name: "apt-forktracer"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-forktracer/"
description: "apt-forktracer – a utility for managing package versions"
---

<p>apt-forktracer – a utility for managing package versions</p>
 <h2>SYNOPSIS</h2>
<pre><code>apt-forktracer [ -v ]</code></pre><h2>DESCRIPTION</h2> <h3>Background</h3>
<p>Maintaining Debian stable systems sometimes requires installation of unofficial versions of packages:</p>
<dl> 
<dt>backporting newer versions</dt> 
<dd>This is necessary, when significant new functionality is required on the system but unavailable in the official version found in the current stable release. In this case, the version string usually sorts as newer than the official stable version string. This means that pinning is not necessary, as APT will select such package version by default.</dd> 
<dt>local changes to the official version</dt> 
<dd>Usually these are small changes, so a minor modification of the package version string is sufficient. There are two ways to do this: <p>Try to invent a version string newer than the current one, but older than the <i>next</i> official one. This way does not require pinning, but is difficult to do reliably. It might turn out, that the next official version string is older than the one invented by you, which would cause the official version to be silently ignored.</p> <p>The other way is to modify the version string in such way that it sorts as older than the official one. The tilde character is very useful here, because dpkg treats it in a special way: it is sufficient to append any string starting with the tilde, to the version string, e.g. <b>1.2</b> → <b>1.2~sl.1</b>. This requires you to &quot;pin&quot; the package to that version, but it is more reliable, because works regardless of what the next official version number will be.</p> </dd>
</dl>
<p>In both cases, there is one major drawback: APT will not warn you when newer versions of official packages (point releases, security updates) will appear in the stable release. This means you may miss some important change.</p>
<p><b>apt-forktracer</b>'s job let you track newer official versions of locally overridden packages.</p>
 <h3>Official package version definition</h3>
<p>Official package version is a version which is available from a source, whose Release file's Origin header value is equal to the system distributor identifier, as indicated by the <b>lsb_release --id</b> command, or by the <b>DISTRIB_ID</b> field in the <i>/etc/lsb-release</i> file.</p>
 <h3>Program operation</h3>
<p><b>apt-forktracer</b> analyzes each installed package separately, reporting on the standard output these packages which are in a &quot;non-standard&quot; state. What &quot;non-standard&quot; means depends on the mode of program operation:</p>
<dl> 
<dt>default (non-verbose) mode</dt> 
<dd>this state means packages in an incorrect state (e.g. no candidate version) or packages whose candidate version is different than the newest available official version.</dd> 
<dt>verbose mode</dt> 
<dd>this state also includes packages whose installed version is different from the candidate version</dd>
</dl>
<p>In the default mode the program also reads configuration files, which let you ignore some of the &quot;non-standard&quot; packages, as long as they meet certain criteria. If there is no configuration for a given package, then a default configuration is used. More information is available in <b>forktracer.conf</b>(5).</p>
 <h3>Message format</h3>
<p>The program outputs messages such as the following:</p>

<pre>    foobar (1.2.3-&gt;1.2.4) [Debian: 1.2.3 1.2.4] [Other origin: 1.2.2]</pre>
<p>Where:</p>
<dl> 
<dt><b>foobar</b></dt> 
<dd>package name</dd> 
<dt><b>1.2.3</b></dt> 
<dd>installed package version</dd> 
<dt><b>1.2.4</b></dt> 
<dd>candidate package version - see <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8).</dd> 
<dt><b>Debian</b></dt> 
<dd>the value of the &quot;Origin&quot; field of one of the package sources. Versions available from this source are listed after a colon.</dd> 
<dt><b>Other origin</b></dt> 
<dd>another source origin  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Turns on the verbose mode.  </dd>
</dl> <h2>FILES</h2>
<p><i>/etc/apt/forktracer.conf</i> <br/> <i>/etc/apt/forktracer.d/*.conf</i></p>
 <h2>SEE ALSO</h2>
<p><b>forktracer.conf</b>(5), <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5), <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8).</p>
