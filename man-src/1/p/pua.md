---
title: "pua(1)"
name: "pua"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pua/"
description: "pua – command line utility to manipulate users."
---

<p><b>pua </b>- command line utility to manipulate users. <b></b></p> <h2>DESCRIPTION</h2>
<p>Command line interface (cli) used with pglistener and manipulate users.</p> <h2>USAGE</h2>
<p>Start using the tool by typing “pua” on console:</p>
<p>$ pua</p>
<p>To get help, type &quot;?&quot; in the prompt:</p>
<p>cmd &gt;&gt; ?</p>
<p>Options:</p>

<pre>    Create new user:
        new $name [--groupname]
    Edit a particular user:
        enter (part of) the name
    When editing a user, the following commands are available:
        C-d/EOF to exit the current user
        SSH keys:
            ssh list
            ssh add [host $hostname], reads string, waits for C-d
            ssh delete $id
        Setting and getting fields:
            set name $name
            set shell $shell
            set password $md5sum
            set gpg_key $gpg_fingerprint
            show [$field]
            disable
            enable
            revoke [--community]
        Managing group membership
            group list
            group add $group
            group delete $group
        Managing email addresses
            email list
            email add $email [--customary]
            email delete $email
</pre> <h2>AUTHOR</h2>
<p>The pua was written by Rob Bradford &lt;rob@robster.org.uk&gt;, Robert McQueen &lt;robert.mcqueen@bluelinux.co.uk&gt; and Dafydd Harries &lt;dafydd.harries@collabora.co.uk&gt;</p>
<p>For a complete list of authors, please open AUTHORS file.</p>
<p>This manual page was written by Paulo Henrique de Lima Santana (phls) &lt;phls@debian.org&gt; for the Debian project (but may be used by others).</p>
