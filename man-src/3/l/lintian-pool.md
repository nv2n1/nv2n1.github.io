---
title: "Lintian::Pool(3)"
name: "lintian-pool"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-pool/"
description: "Lintian::Pool – Pool of processables"
---

<p>Lintian::Pool -- Pool of processables</p> <h2>SYNOPSIS</h2>
<pre><code> use Lintian::Pool;
 
 my $pool = Lintian::Pool-&gt;new;
 $pool-&gt;add_file('foo.changes');
 $pool-&gt;add_file('bar.dsc');
 $pool-&gt;add_file('baz.deb');
 $pool-&gt;add_file('qux.buildinfo');
 foreach my $gname ($pool-&gt;get_group_names){
    my $group = $pool-&gt;get_group($gname);
    process($gname, $group);
 }</code></pre><h2>METHODS</h2>
<dl> 
<dt>$pool-&gt;groups</dt> 
<dd>Returns a hash reference to the list of processable groups that are currently in the pool. The key is a unique identifier based on name and version.</dd> 
<dt>&quot;savedir&quot;</dt> 
 
<dt>$pool-&gt;basedir</dt> 
<dd>Returns the base directory for the pool. Most likely it's a temporary directory.</dd> 
<dt>$pool-&gt;add_group($group)</dt> 
<dd>Adds a group to the pool.</dd> 
<dt>$pool-&gt;process</dt> 
<dd>Process the pool.</dd> 
<dt>quantity</dt> 
 
<dt>$pool-&gt;get_group_names</dt> 
<dd>Returns the name of all the groups in this pool. <p>Do not modify the list nor its contents.</p> </dd> 
<dt>$pool-&gt;get_group($name)</dt> 
<dd>Returns the group called $name or &quot;undef&quot; if there is no group called $name.</dd> 
<dt>$pool-&gt;empty</dt> 
<dd>Returns true if the pool is empty.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Niels Thykier &lt;niels@thykier.net&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
<p>Lintian::Processable</p>
<p>Lintian::Group</p>
