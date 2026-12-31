---
title: "httpd_selinux(8)"
name: "httpd_selinux"
section: "8"
letter: "h"
url: "/docs/linux/man/8-httpd_selinux/"
description: "httpd_selinux – Security Enhanced Linux Policy for the httpd daemon"
---

<p>httpd_selinux – Security Enhanced Linux Policy for the httpd daemon</p> <h2>DESCRIPTION</h2>
<p>Security-Enhanced Linux secures the httpd server via flexible mandatory access control.</p> <h2>FILE_CONTEXTS</h2>
<p>SELinux requires files to have an extended attribute to define the file type. Policy governs the access daemons have to these files. SELinux httpd policy is very flexible allowing users to setup their web services in as secure a method as possible.</p>
<p>The following file contexts types are defined for httpd:</p>
<pre>httpd_sys_content_t
</pre><p>- Set files with httpd_sys_content_t if you want httpd_sys_script_exec_t scripts and the daemon to read the file, and disallow other non sys scripts from access.</p><pre>httpd_sys_script_exec_t
</pre><p>- Set cgi scripts with httpd_sys_script_exec_t to allow them to run with access to all sys types.</p><pre>httpd_sys_content_rw_t
</pre><p>- Set files with httpd_sys_content_rw_t if you want httpd_sys_script_exec_t scripts and the daemon to read/write the data, and disallow other non sys scripts from access.</p><pre>httpd_sys_content_ra_t
</pre><p>- Set files with httpd_sys_content_ra_t if you want httpd_sys_script_exec_t scripts and the daemon to read/append to the file, and disallow other non sys scripts from access.</p><pre>httpd_unconfined_script_exec_t
</pre><p>- Set cgi scripts with httpd_unconfined_script_exec_t to allow them to run without any SELinux protection. This should only be used for a very complex httpd scripts, after exhausting all other options. It is better to use this script rather than turning off SELinux protection for httpd.</p> <h2>NOTE</h2>
<p>With certain policies you can define additional file contexts based on roles like user or staff. httpd_user_script_exec_t can be defined where it would only have access to &quot;user&quot; contexts.</p>
 <h2>SHARING FILES</h2>
<p>If you want to share files with multiple domains (Apache, FTP, rsync, Samba), you can set a file context of public_content_t and public_content_rw_t. These context allow any of the above domains to read the content. If you want a particular domain to write to the public_content_rw_t domain, you must set the appropriate boolean. allow_DOMAIN_anon_write. So for httpd you would execute:</p>

<pre>setsebool -P allow_httpd_anon_write=1
</pre>
<p>or</p>

<pre>setsebool -P allow_httpd_sys_script_anon_write=1
</pre>
 <h2>BOOLEANS</h2>
<p>SELinux policy is customizable based on least access required. SELinux can be setup to prevent certain http scripts from working. httpd policy is extremely flexible and has several booleans that allow you to manipulate the policy and run httpd with the tightest access possible.</p>
<p>httpd can be setup to allow cgi scripts to be executed, set httpd_enable_cgi to allow this</p>

<pre>setsebool -P httpd_enable_cgi 1
</pre>

<p>SELinux policy for httpd can be setup to not allowed to access users home directories. If you want to allow access to users home directories you need to set the httpd_enable_homedirs boolean and change the context of the files that you want people to access off the home dir.</p>

<pre>setsebool -P httpd_enable_homedirs 1
chcon -R -t httpd_sys_content_t ~user/public_html
</pre>

<p>SELinux policy for httpd can be setup to not allow access to the controlling terminal. In most cases this is preferred, because an intruder might be able to use the access to the terminal to gain privileges. But in certain situations httpd needs to prompt for a password to open a certificate file, in these cases, terminal access is required. Set the httpd_tty_comm boolean to allow terminal access.</p>

<pre>setsebool -P httpd_tty_comm 1
</pre>

<p>httpd can be configured to not differentiate file controls based on context, i.e. all files labeled as httpd context can be read/write/execute. Setting this boolean to false allows you to setup the security policy such that one httpd service can not interfere with another.</p>

<pre>setsebool -P httpd_unified 0
</pre>

<p>SELinux policy for httpd can be configured to turn on sending email. This is a security feature, since it would prevent a vulnerability in http from causing a spam attack. I certain situations, you may want http modules to send mail. You can turn on the httpd_send_mail boolean.</p>

<pre>setsebool -P httpd_can_sendmail 1</pre>
<pre>httpd can be configured to turn off internal scripting (PHP).  PHP and other
loadable modules run under the same context as httpd. Therefore several policy rules allow httpd greater access to the system then is needed if you only use external cgi scripts.
setsebool -P httpd_builtin_scripting 0
</pre>

<p>SELinux policy can be setup such that httpd scripts are not allowed to connect out to the network. This would prevent a hacker from breaking into you httpd server and attacking other machines. If you need scripts to be able to connect you can set the httpd_can_network_connect boolean on.</p>

<pre>setsebool -P httpd_can_network_connect 1
</pre>

<p>system-config-selinux is a GUI tool available to customize SELinux policy settings.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/8-httpd/">httpd</a>(8), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
