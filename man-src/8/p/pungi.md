---
title: "pungi(8)"
name: "pungi"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pungi/"
description: "pungi – anaconda-based installation spin tool"
---

<p>pungi &#8211; anaconda-based installation spin tool</p>
<h2>Synopsis</h2>
<p><code>pungi</code> [options]</p>
<h2>Description</h2>
<p><code>pungi</code> is a tool to create anaconda-based installation trees or media images given a set of RPM packages. </p>
<h2>Options</h2>
<p><code>pungi</code> is entirely command line oriented. All input to the program is given by command line options. </p>
<dl>
<dt><code>-h, --help</code></dt>
<dd>Display a help message and then quit.</dd>
<dt><code>--version</code></dt>
<dd>Display program&#8217;s version number and then quit.</dd>
<dt><code>--name=string</code></dt>
<dd>Set the name for your distribution (defaults to &quot;Fedora&quot;).</dd>
<dt><code>--ver=string</code></dt>
<dd>Set the version for your distribution (defaults to datestamp, used for $releasever in yum).</dd>
<dt><code>--flavor=string</code></dt>
<dd>Set the flavor of your spin (optional).</dd>
<dt><code>--destdir=pathspec</code></dt>
<dd>Path specifying the destination directory (defaults to current directory).</dd>
<dt><code>--cachedir=pathspec</code></dt>
<dd>Package cache directory (defaults to /var/cache/pungi).</dd>
<dt><code>--bugurl=urlspec</code></dt>
<dd>The URL for your bug reporting system (defaults to <a rel="nofollow" href="http://bugzilla.redhat.com">http://bugzilla.redhat.com</a>).</dd>
<dt><code>--discs=integer</code></dt>
<dd>The number of discs you want to create (defaults to 1).</dd>
<dt><code>--nosource</code></dt>
<dd>Disable gathering of source packages (optional).</dd>
<dt><code>--sourceisos</code></dt>
<dd>Create the source media images (other arch runs must be done).</dd>
<dt><code>--force</code></dt>
<dd>Force reuse of an existing destination directory (will overwrite files).</dd>
<dt><code>-c ksfile, --config=ksfile</code></dt>
<dd>Path to kickstart configuration file.</dd>
<dt><code>--all-stages</code></dt>
<dd>Enable ALL stages.</dd>
<dt><code>-G</code></dt>
<dd>Enable the Gather stage.</dd>
<dt><code>-C</code></dt>
<dd>Enable the Createrepo stage.</dd>
<dt><code>-B</code></dt>
<dd>Enable the BuildInstall stage.</dd>
<dt><code>-I</code></dt>
<dd>Enable the CreateISO stage. </dd>
</dl>
<h2>Examples</h2>
<pre>pungi -c /usr/share/pungi/f8-fedora.ks --destdir=/data/Fedora8 --name Fedora --ver 8</pre>
<h2>See Also</h2>
<pre><a rel="nofollow" href="http://fedoraproject.org/wiki/Releases/FeatureUsePungi">http://fedoraproject.org/wiki/Releases/FeatureUsePungi</a>
<a rel="nofollow" href="https://hosted.fedoraproject.org/projects/pungi/">https://hosted.fedoraproject.org/projects/pungi/</a></pre>
<h2>Authors</h2>
<pre>See the Authors file included with this program.</pre>
<h2>Bugs</h2>
<p>No bugs were harmed in the making of this software. </p>
