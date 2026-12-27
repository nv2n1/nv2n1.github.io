---
title: "kswitch.mit(1)"
name: "kswitch-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kswitch-mit/"
description: "kswitch – switch primary ticket cache"
---

<p>kswitch – switch primary ticket cache</p> <h2>SYNOPSIS</h2>
<pre><code>kswitch {-c cachename|-p principal}</code></pre><h2>DESCRIPTION</h2>
<p>kswitch makes the specified credential cache the primary cache for the collection, if a cache collection is available.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-c</b> <i>cachename</i></dt> 
<dd>Directly specifies the credential cache to be made primary.</dd> 
<dt><b>-p</b> <i>principal</i></dt> 
<dd>Causes the cache collection to be searched for a cache containing credentials for <i>principal</i>. If one is found, that collection is made primary.</dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>FILES</h2> <dl> 
<dt><b><b>FILE:/tmp/krb5cc_%{uid}</b></b></dt> 
<dd>Default location of Kerberos 5 credentials cache</dd>
</dl><h2>SEE ALSO</h2>
<p><i>kinit</i>, <i>kdestroy</i>, <i>klist</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
