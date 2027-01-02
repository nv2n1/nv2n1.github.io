---
title: "pam-tmpdir-helper(8)"
name: "pam-tmpdir-helper"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam-tmpdir-helper/"
description: "pam-tmpdir-helper – create safe temporary directory"
---

<p><b>pam-tmpdir-helper</b> - create safe temporary directory</p> <h2>SYNOPSIS</h2>
<pre><code>&lt;not invoked manually&gt;</code></pre><h2>DESCRIPTION</h2>
<p>A helper binary for the pam_tmpdir module, pam-tmpdir-helper is invoked to create a secure temporary directory for the invoking user. It is quite simple and is called on behalf on the user by the session component of the pam_tmpdir module. It is not harmful to call it by hand, but will not give out any diagnostics, nor error messages, apart from its return value. It logs to syslog.</p>
 <h2>USAGE</h2>
<p>This program is not intended to be called directly by users and will log to syslog if it is called improperly (i.e., by some one trying exploit it).</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2012 Tollef Fog Heen &lt;tfheen@err.no&gt;. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
