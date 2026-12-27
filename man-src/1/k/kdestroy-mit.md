---
title: "kdestroy.mit(1)"
name: "kdestroy-mit"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kdestroy-mit/"
description: "kdestroy – destroy Kerberos tickets"
---

<p>kdestroy – destroy Kerberos tickets</p> <h2>SYNOPSIS</h2>
<pre><code>kdestroy [-A] [-q] [-c cache_name] [-p princ_name]</code></pre><h2>DESCRIPTION</h2>
<p>The kdestroy utility destroys the user's active Kerberos authorization tickets by overwriting and deleting the credentials cache that contains them. If the credentials cache is not specified, the default credentials cache is destroyed.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-A</b></dt> 
<dd>Destroys all caches in the collection, if a cache collection is available. May be used with the <b>-c</b> option to specify the collection to be destroyed.</dd> 
<dt><b>-q</b></dt> 
<dd>Run quietly. Normally kdestroy beeps if it fails to destroy the user's tickets. The <b>-q</b> flag suppresses this behavior.</dd> 
<dt><b>-c</b> <i>cache_name</i></dt> 
<dd>Use <i>cache_name</i> as the credentials (ticket) cache name and location; if this option is not used, the default cache name and location are used. <p>The default credentials cache may vary between systems. If the <b>KRB5CCNAME</b> environment variable is set, its value is used to name the default ticket cache.</p> </dd> 
<dt><b>-p</b> <i>princ_name</i></dt> 
<dd>If a cache collection is available, destroy the cache for <i>princ_name</i> instead of the primary cache. May be used with the <b>-c</b> option to specify the collection to be searched.</dd>
</dl><h2>NOTE</h2>
<p>Most installations recommend that you place the kdestroy command in your .logout file, so that your tickets are destroyed automatically when you log out.</p> <h2>ENVIRONMENT</h2>
<p>See <i>kerberos</i> for a description of Kerberos environment variables.</p> <h2>FILES</h2> <dl> 
<dt><b><b>FILE:/tmp/krb5cc_%{uid}</b></b></dt> 
<dd>Default location of Kerberos 5 credentials cache</dd>
</dl><h2>SEE ALSO</h2>
<p><i>kinit</i>, <i>klist</i>, <i>kerberos</i></p> <h2>AUTHOR</h2>
<p>MIT</p> <h2>COPYRIGHT</h2>
<p>1985-2025, MIT</p>
