---

title: "repoclosure(1)"
name: "repoclosure"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repoclosure/"
description: "repoclosure – redirecting to DNF repoclosure Plugin"
---

<p>repoclosure – redirecting to DNF repoclosure Plugin</p>
<p>Display a list of unresolved dependencies for repositories.</p> <h2>SYNOPSIS</h2>
<pre><code>dnf repoclosure [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>repoclosure</i> is a program that reads package metadata from one or more repositories, checks all dependencies, and displays a list of packages with unresolved dependencies.</p> <h3>Options</h3>
<p>All general DNF options are accepted, see <i>Options</i> in <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for details.</p> <dl> 
<dt><b><b>--arch &lt;arch&gt;</b></b></dt> 
<dd>Query only packages for specified architecture, can be specified multiple times (default is all compatible architectures with your system). To run repoclosure for arch incompatible with your system use <b>--forcearch=&lt;arch&gt;</b> option to change basearch.</dd> 
<dt><b><b>--best</b></b></dt> 
<dd>Check only the newest packages per arch.</dd> 
<dt><b><b>--check &lt;repoid&gt;</b></b></dt> 
<dd>Specify repo ids to check, can be specified multiple times (default is all enabled).</dd> 
<dt><b><b>--newest</b></b></dt> 
<dd>Check only the newest packages in the repos.</dd> 
<dt><b><b>--pkg &lt;pkg-spec&gt;</b></b></dt> 
<dd>Check closure for this package only.</dd> 
<dt><b><b>--repo &lt;repoid&gt;</b></b></dt> 
<dd>Specify repo ids to query, can be specified multiple times (default is all enabled).</dd>
</dl><h2>EXAMPLES</h2>
<p>Display list of unresolved dependencies for all enabled repositories:</p> 
<pre>dnf repoclosure
</pre>
<p>Display list of unresolved dependencies for rawhide repository and packages with architecture noarch and x86_64:</p> 
<pre>dnf repoclosure --repo rawhide --arch noarch --arch x86_64
</pre>
<p>Display list of unresolved dependencies for zmap package from rawhide repository:</p> 
<pre>dnf repoclosure --repo rawhide --pkg zmap
</pre>
<p>Display list of unresolved dependencies for myrepo, an add-on for the rawhide repository:</p> 
<pre>dnf repoclosure --repo rawhide --check myrepo
</pre>
<h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
