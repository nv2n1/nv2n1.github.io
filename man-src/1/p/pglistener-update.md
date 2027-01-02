---
title: "pglistener-update(1)"
name: "pglistener-update"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pglistener-update/"
description: "pglistener-update – postgres listener."
---

<p><b>pglistener-update </b>- postgres listener. <b></b></p> <h2>DESCRIPTION</h2>
<p>pglistener-update is a daemon that generates files from Postgres database.</p>
<p>It is a tool that listens for notifies from a Postgres database and then calls out to a number of hooks which do everything from updating the password database to updating accounts in RT.</p> <h2>USAGE</h2>
<p>Config and hooks live under:</p>

<pre>    /var/lib/pglistener
    /var/lib/pglistener/hooks
    /etc/pglistener
    /etc/pglistener/conf.d
</pre><p>It is fine to restart postgres while pglistener is running.</p><p>If pglistener crashes for whatever reason, it can be restarted as a normal service.</p>
<p>Pglistener can in general be restarted at any time, it's quick to start and there are no interruptions to services or authentication.</p> <h2>SETTING UP</h2>
<p>Install a usable pglistener config in /etc/pglistener/pglistener.conf and should be mode 600, user pglistener.</p>
<p>Make symlinks for databases in /var/lib/misc:</p>

<pre>    cd /var/lib/misc
    ln -s ../pglistener/group.db
    ln -s ../pglistener/passwd.db
    ln -s ../pglistener/shadow.db
</pre><p>If you have ssh keys for everybody on the host, add the following two lines to /etc/ssh/sshd_config:</p>
<pre>    AuthorizedKeysFile /root/%u/.ssh/authorized_keys
    AuthorizedKeysFile2 /var/lib/misc/sshkeys/%u
</pre><p>Make sure pam_mkhomedir is set up, /etc/pam.d/common-session should contain:</p>
<pre>    session required pam_mkhomedir.so
</pre> <h2>AUTHOR</h2>
<p>The pglistener-update was written by Rob Bradford &lt;rob@robster.org.uk&gt;, Robert McQueen &lt;robert.mcqueen@bluelinux.co.uk&gt;, Dafydd Harries &lt;dafydd.harries@collabora.co.uk&gt;, Tollef Fog Heen &lt;tfheen@err.no&gt;, Maxime Buquet &lt;pep@bouah.net&gt;, Jordi Mallach &lt;jordi@debian.org&gt;, Vivek Das Mohapatra &lt;vivek.dasmohapatra@collabora.com&gt; Paulo Henrique de Lima Santana &lt;phls@debian.org&gt; Bruna Pinos de Oliveira &lt;bruna.pinos@collabora.com&gt; Mark Kennedy &lt;mark.kennedy@collabora.com&gt; Stelios Milidonis &lt;stelios.milidonis@collabora.com&gt;</p>
<p>For a complete list of authors, please open AUTHORS file.</p>
<p>This manual page was written by Paulo Henrique de Lima Santana (phls) &lt;phls@debian.org&gt; for the Debian project (but may be used by others).</p>
