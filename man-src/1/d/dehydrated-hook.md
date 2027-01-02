---
title: "dehydrated-hook(1)"
name: "dehydrated-hook"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dehydrated-hook/"
description: "dehydrated-hook – dehydrated run-parts hook"
---

<p>dehydrated-hook - dehydrated run-parts hook</p> <h2>Synopsis</h2>
<pre><code>dehydrated-hook 'HANDLER'</code></pre><h2>Description</h2>
<p><b>dehydrated</b> is a client for ACME-based Certificate Authorities, such as LetsEncrypt. It can be used to request and obtain TLS certificates from an ACME-based certificate authority.</p>
<p>The <b>dehydrated-hook</b> makes it possible to run multiple scripts in every stage within the process of creating, signing and deploying a certificate.</p>
<p>Scripts need to be placed in /etc/dehydrated/hook.d and need to be prefixed with the name of the handler, e.g. exit_hook.example1 or exit_hook.example2.sh</p> <h2>Handlers</h2>
<p>The following <b>dehydrated</b> handlers are available:</p>
<pre>deploy_challenge
clean_challenge
sync_cert
deploy_cert
deploy_ocsp
unchanged_cert
invalid_challenge
request_failure
generate_csr
startup_hook
exit_hook</pre>
 <h2>Usage</h2> <h3>Installation</h3>
<pre>sudo echo HOOK=&quot;/usr/bin/dehydrated-hook&quot; &gt; /etc/dehydrated/conf.d/zz-hook.sh
sudo mkdir -p /etc/dehydrated/hook.d</pre>
 <h3>Removal</h3>
<pre>sudo rm -f /etc/dehydrated/conf.d/zz-hook.sh
sudo rmdir /etc/dehydrated/hook.d</pre>
 <h2>Files</h2>
<p>The following files are used:</p> <dl> 
<dt><b>/etc/dehydrated/hook.d:</b></dt> 
<dd>directory to place individual hooks.</dd>
</dl><h2>See also</h2>
<pre>dehydrated(1),
dehydrated-cron(1),
dehydrated-nsupdate(1).</pre>
 <h2>Homepage</h2>
<p>More information about dehydrated-tools-extra can be found on the homepage (&lt;https://open-infrastructure.net&gt;).</p> <h2>Contact</h2>
<p>Bug reports, feature requests, help, patches, support and everything else are welcome on &lt;https://git.open-infrastructure.net&gt;.</p>
<p>Debian specific bugs can also be reported in the Debian Bug Tracking System (&lt;https://bugs.debian.org&gt;).</p> <h2>Authors</h2>
<p>dehydrated-tools-extra was written by Daniel Baumann &lt;&lt;daniel@debian.org&gt;&gt;.</p>
