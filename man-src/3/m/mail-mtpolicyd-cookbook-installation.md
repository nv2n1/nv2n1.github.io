---
title: "Mail::MtPolicyd::Cookbook::Installation(3)"
name: "mail-mtpolicyd-cookbook-installation"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mtpolicyd-cookbook-installation/"
description: "Mail::MtPolicyd::Cookbook::Installation – How to install mtpolicyd"
---

<p>Mail::MtPolicyd::Cookbook::Installation – How to install mtpolicyd</p> <h2>VERSION</h2>
<p>version 2.05</p> <h2>GET STARTED WITH BASIC MTPOLICYD INSTALLATION</h2> <h3>INSTALL MEMCACHED</h3>
<p>memcached is required for mtpolicyd. A package of memcached should come with your os distribution. On Debian based distributions it can be installed by:</p>

<pre>  apt-get install memcached
</pre>
<p>Check /etc/default/memcached if the service is enabled:</p>

<pre>  ENABLE_MEMCACHED=yes
</pre>
<p>Start the memcached service</p>

<pre>  /etc/init.d/memcached start
</pre> <h3>INSTALL MTPOLICYD</h3>
<p><i>FROM PACKAGE</i></p>
<p>Packages for mtpolicyd are included in the Debian package repositories.</p>
<p><i>FROM SOURCE/CPAN</i></p>
<p>Since mtpolicyd source is shipped as a perl/CPAN package it could be installed from CPAN. To install the Mail::Mtpolicyd package with all dependencies required make sure you have installed cpanminus:</p>

<pre>  apt-get install cpanminus
</pre>
<p>Then install the Mail::Mtpolicyd distribution with:</p>

<pre>  cpanm Mail::MtPolicyd
</pre>
<p>It is recommended to create an system user and group for the daemon.</p>
<p>You can get a default configuration file etc/mtpolicyd.conf from the tarball.</p>
<p>The init scripts for the debian packages are located at debian/mtpolicyd.init and for redhat systems at rpm/mtpolicyd.init within the tarball.</p> <h3>TEST MTPOLICYD</h3>
<p>Now the daemon should be up:</p>

<pre>  $ ps -u mtpolicyd f
    PID TTY      STAT   TIME COMMAND
   2566 ?        Ss     0:12 /usr/bin/mtpolicyd (master)
   2731 ?        S      0:28  \_ /usr/bin/mtpolicyd (idle)
  19464 ?        S      0:26  \_ /usr/bin/mtpolicyd (idle)
  28858 ?        S      0:26  \_ /usr/bin/mtpolicyd (idle)
  32372 ?        S      0:24  \_ /usr/bin/mtpolicyd (idle)
</pre>
<p>And it should be listening on localhost:12345:</p>

<pre>  $ netstat -aenpt | grep :12345
  tcp        0      0 127.0.0.1:12345         0.0.0.0:*               LISTEN      0          17333578    -
</pre>
<p>Now test it with a simple query:</p>

<pre>  $ policyd-client -h localhost:12345
</pre>
<p>Paste the following request to the command:</p>

<pre>  reverse_client_name=smtp.google.com
  sender=bob@gmail.com
  client_address=192.168.1.1
  recipient=ich@markusbenning.de
  helo_name=smtp.google.com
</pre>
<p>Terminate the request by a blank line. Just press enter.</p>
<p>The mtpolicyd should respond with a action like:</p>

<pre>  PREPEND X-MtScore: NO score
</pre> <h3>ADD A MTPOLICYD QUERY TO YOUR POSTFIX SMTPD</h3>
<p>Open you postfix main.cf configuration file in a text editor. It should be located below /etc/postfix.</p>
<p>Add a 'check_policyd_service inet:127.0.0.1:12345' check to your smtpd_recipient_restrictions. It should look like this one:</p>

<pre>  smtpd_recipient_restrictions = permit_mynetworks, permit_sasl_authenticated, reject_unauth_destination, check_policy_service inet:127.0.0.1:12345
</pre>
<p>Now restart postfix. Now follow your maillog as new mails arrive. There should be a mtpolicyd line for every query.</p> <h3>CONGRATULATIONS</h3>
<p>Your mtpolicyd is now configured and running with the default configuration.</p>
<p>You may now want to continue with reading Mail::MtPolicyd::Cookbook::DefaultConfig which explains what the default configuration does.</p> <h2>AUTHOR</h2>
<p>Markus Benning &lt;ich@markusbenning.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Markus Benning &lt;ich@markusbenning.de&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 2, June 1991
</pre>
