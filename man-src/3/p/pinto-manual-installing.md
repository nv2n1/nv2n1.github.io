---
title: "Pinto::Manual::Installing(3)"
name: "pinto-manual-installing"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-manual-installing/"
description: "Pinto::Manual::Installing – Tips for installing Pinto"
---

<p>Pinto::Manual::Installing – Tips for installing Pinto</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<p>For the impatient...</p><pre><code>  curl -L http://getpinto.stratopan.com | bash
  source ~/opt/local/pinto/etc/bashrc</code></pre><p>And then possibly...</p><pre><code>  echo source ~/opt/local/pinto/etc/bashrc &gt;&gt; ~/.bashrc</code></pre><h2>APPLICATION VERSUS LIBRARY VERSUS SERVER</h2>
<p>For most situations, Pinto is more like an <i>application</i> than a <i>library</i>. It is a tool that you use to develop and manage your code, but Pinto itself is not <i>part of</i> your code. Pinto also has a lot of dependencies, some of which may conflict with or complicate your code.</p>
<p>Pinto can also serve as the backend supporting a daemonized Starman server exposed to the wilds of the internet. Doing so opens the door to many additional security concerns. We suggest below some practices we hope will serve to minimize the risks of doing so.</p> <h2>INSTALLING AS AN APPLICATION</h2>
<p>For the reasons above, I recommend installing Pinto as a stand-alone application in its own sandbox. That way, it doesn't pollute your environment with its dependencies. Nor will you pollute Pinto with changes to your environment, so Pinto will function even when your other environment dependencies are broken. And hopefully, you can use Pinto to help fix whatever broke!</p> <h3>Step 1: Run the pinto installer script</h3>
<p>The installer script at &lt;http://getpinto.stratopan.com&gt; is mostly just a wrapper around cpanm, which installs pinto in a self-contained directory:</p>

<pre>   # If you use curl...
   curl -L http://getpinto.stratopan.com | bash
   # If you use wget...
   wget -O - http://getpinto.stratopan.com | bash
</pre>
<p>All the dependent modules will come from a curated repository on Stratopan &lt;http://stratopan.com&gt;. These aren't always the latest versions of things, but they are versions that I know will work.</p> <h3>Step 2: Set up the pinto environment</h3>
<p>The pinto installer generates a setup script for you. By default, it is located at <i>~/opt/local/pinto/etc/bashrc</i>. To load that setup into your current shell, just give this command:</p>

<pre>  source ~/opt/local/pinto/etc/bashrc
</pre>
<p>To make these settings part of your everyday shell environment, just add that last command to your <i>~/.profile</i> or <i>~/.bashrc</i> or whatever setup file is appropriate for your shell.</p>
<p>If you wish to customize any of the other environment variables that pinto uses, you can place those commands in <i>~/.pintorc</i>. If that file exists, the setup script will source them as well. See pinto for a list of the relevant environment variables.</p> <h2>INSTALLING AS A SERVER</h2>
<p>If you will be running the pintod daemon exposed to the internet, it is suggested that you assume root privileges and proceed as follows:</p>
<p>(1) create a pinto user like so:</p>

<pre>    adduser --system --home /opt/local/pinto --shell /bin/false \ 
        --disabled-login --group pinto
</pre>
<p>(2) set some environmental variables:</p>

<pre>    export PINTO_HOME=/opt/local/pinto
    export PINTO_REPOSITORY_ROOT=/var/pinto
</pre>
<p>check that the exports took with `env`.</p>
<p>(3) run the installer as described above, and source the environmental variables to facilitate the steps of setting up the repository.</p>
<p>(4) choose an authentication backend and install it like so:</p>

<pre>    cpanm -L $PINTO_HOME Authen::Simple::Kerberos
</pre>
<p>to review your options see Authen::Simple.</p>
<p>(5) choose an appropriate startup script and install it:</p>

<pre>    cp $PINTO_HOME/etc/init.d/pintod.debian /etc/init.d/pintod 
    update-rc.d pintod start 50 2 3 4 5 . stop 20 0 1 6 .
</pre> <h3>AN IMPORTANT NOTE ABOUT SECURITY</h3>
<p>Currently daemonizing the pintod server will run the starman workers as root. We hope to soon have the pintod daemon drop its privileges after initiating the master and before spawning the workers, so that the workers will run as the pinto user. Until that feature is in place, pinto repository administrators are urged to keep their installations safely behind firewalls, protected from the potentially hostile user.</p> <h2>INSTALLING AS A LIBRARY</h2>
<p>If you're going to be hacking on Pinto itself, or want to try building on the API directly, then you can install Pinto straight into your development environment, just like you would do for any other module.</p>
<p>Just beware that Pinto has lots of dependencies. And if you subsequently upgrade any of those dependencies to something that breaks Pinto, then you might find yourself in a pickle. The whole point of Pinto is to help you manage your dependencies, so if you break Pinto, it won't be able to help you.</p> <h2>OTHER INSTALLATION OPTIONS</h2>
<p>Naturally, installation procedures will vary from one environment to another. If this procedure doesn't work for you, or if you'd like to suggest a procedure for a different environment (e.g. Windows, Perlbrew, Strawberry Perl, etc.), then please contact me. Your contributions would be greatly appreciated.</p> <h2>SEE ALSO</h2>
<p>Pinto::Manual::QuickStart</p>
<p>Pinto::Manual::Tutorial</p>
<p>Pinto (the library)</p>
<p>pinto (the command)</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
