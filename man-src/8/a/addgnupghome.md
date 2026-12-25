---
title: "addgnupghome(8)"
name: "addgnupghome"
section: "8"
letter: "a"
url: "/docs/linux/man/8-addgnupghome/"
description: "addgnupghome – Create .gnupg home directories"
---

<p><b>addgnupghome</b> - Create .gnupg home directories</p> <h2>SYNOPSIS</h2>
<pre><code>addgnupghome account_1
    account_2...account_n</code></pre><h2>DESCRIPTION</h2>
<p>If GnuPG is installed on a system with existing user accounts, it is sometimes required to populate the GnuPG home directory with existing files. Especially a ‘<i>trustlist.txt</i>’ and a keybox with some initial certificates are often desired. This script helps to do this by copying all files from ‘<i>/etc/skel/.gnupg</i>’ to the home directories of the accounts given on the command line. It takes care not to overwrite existing GnuPG home directories.</p>

<p><b>addgnupghome</b> is invoked by root as:</p>
 <pre>addgnupghome account1 account2 ... accountn</pre>
