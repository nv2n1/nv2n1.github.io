---
title: "getuduser(3)"
name: "getuduser"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getuduser/"
description: "getuduser – return user database entry of Unidata user"
---

<p>getuduser – return user database entry of Unidata user</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
const struct passwd *getudent(void);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns the user database entry for the Unidata user -- or NULL if no such user exists. It tries the UNIX function `<b>getpwnam()</b>' with a series of user names and stops at the first valid entry. The first name tried is the value of the environment variable <b>UDLOGNAME</b>, if it exists. The remaining names are, in order, &quot;unidata&quot;, &quot;ldm4&quot;, and &quot;ldm&quot;.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>UDLOGNAME</dt> 
<dd>Contains the name of the Unidata user.</dd>
</dl>
