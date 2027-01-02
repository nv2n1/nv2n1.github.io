---
title: "certbot(7)"
name: "certbot"
section: "7"
letter: "c"
url: "/docs/linux/man/7-certbot/"
description: "certbot – Certbot Documentation"
---

<p>certbot – Certbot Documentation</p> <h2>INTRODUCTION</h2>
<p><b>Note:</b></p> <p>To get started quickly, use the interactive installation guide &lt;https://certbot.eff.org&gt;.</p><p>Certbot is part of EFF’s effort to encrypt the entire Internet. Secure communication over the Web relies on HTTPS, which requires the use of a digital certificate that lets browsers verify the identity of web servers (e.g., is that really google.com?). Web servers obtain their certificates from trusted third parties called certificate authorities (CAs). Certbot is an easy-to-use client that fetches a certificate from Let’s Encrypt—an open certificate authority launched by the EFF, Mozilla, and others—and deploys it to a web server.</p>
<p>Anyone who has gone through the trouble of setting up a secure website knows what a hassle getting and maintaining a certificate is. Certbot and Let’s Encrypt can automate away the pain and let you turn on and manage HTTPS with simple commands. Using Certbot and Let's Encrypt is free.</p> <h3>Getting Started</h3>
<p>The best way to get started is to use our interactive guide &lt;https://certbot.eff.org&gt;. It generates instructions based on your configuration settings. In most cases, you’ll need root or administrator access &lt;https://certbot.eff.org/faq/#does-certbot-require-root-administrator-privileges&gt; to your web server to run Certbot.</p>
<p>Certbot is meant to be run directly on your web server on the command line, not on your personal computer. If you’re using a hosted service and don’t have direct access to your web server, you might not be able to use Certbot. Check with your hosting provider for documentation about uploading certificates or using certificates issued by Let’s Encrypt.</p> <h3>Contributing</h3>
<p>If you'd like to contribute to this project please read Developer Guide &lt;https://certbot.eff.org/docs/contributing.html&gt;.</p>
<p>This project is governed by EFF's Public Projects Code of Conduct &lt;https://www.eff.org/pages/eppcode&gt;.</p> <h3>Links</h3>
<p>Documentation: &lt;https://certbot.eff.org/docs&gt;</p>
<p>Software project: &lt;https://github.com/certbot/certbot&gt;</p>
<p>Changelog: &lt;https://github.com/certbot/certbot/blob/main/certbot/CHANGELOG.md&gt;</p>
<p>For Contributors: &lt;https://certbot.eff.org/docs/contributing.html&gt;</p>
<p>For Users: &lt;https://certbot.eff.org/docs/using.html&gt;</p>
<p>Main Website: &lt;https://certbot.eff.org&gt;</p>
<p>Let's Encrypt Website: &lt;https://letsencrypt.org&gt;</p>
<p>Community: &lt;https://community.letsencrypt.org&gt;</p>
<p>ACME spec: RFC 8555 &lt;https://tools.ietf.org/html/rfc8555&gt;</p>
<p>ACME working area in github (archived): &lt;https://github.com/ietf-wg-acme/acme&gt;</p> <h2>WHAT IS A CERTIFICATE?</h2>
<p>A public key or digital <i>certificate</i> (formerly called an SSL certificate) uses a public key and a private key to enable secure communication between a client program (web browser, email client, etc.) and a server over an encrypted SSL (secure socket layer) or TLS (transport layer security) connection. The certificate is used both to encrypt the initial stage of communication (secure key exchange) and to identify the server. The certificate includes information about the key, information about the server identity, and the digital signature of the certificate issuer. If the issuer is trusted by the software that initiates the communication, and the signature is valid, then the key can be used to communicate securely with the server identified by the certificate. Using a certificate is a good way to prevent &quot;man-in-the-middle&quot; attacks, in which someone in between you and the server you think you are talking to is able to insert their own (harmful) content.</p>
<p>You can use Certbot to easily obtain and configure a free certificate from Let's Encrypt, a joint project of EFF, Mozilla, and many other sponsors.</p> <h3>Certificates and Lineages</h3>
<p>Certbot introduces the concept of a <i>lineage,</i> which is a collection of all the versions of a certificate plus Certbot configuration information maintained for that certificate from renewal to renewal. Whenever you renew a certificate, Certbot keeps the same configuration unless you explicitly change it, for example by adding or removing domains. If you add domains, you can either add them to an existing lineage or create a new one.</p>
<p>See also: Re-creating and Updating Existing Certificates</p> <h2>GET CERTBOT</h2> <h3>Table of Contents</h3> <ul> <li>System Requirements</li> <li>Installation</li> <li>Snap (Recommended)</li> <li>Alternative 1: Docker</li> <li>Alternative 2: Pip</li> <li>Alternative 3: Third Party Distributions</li> <li>Certbot-Auto [Deprecated]</li>
</ul><h3>System Requirements</h3> <ul> <li>Linux, macOS, BSD and Windows</li> <li>Recommended root access on Linux/BSD/Required Administrator access on Windows</li> <li>Port 80 Open</li>
</ul><p><b>Note:</b></p> <p>Certbot is most useful when run with root privileges, because it is then able to automatically configure TLS/SSL for Apache and nginx.</p><p><i>Certbot is meant to be run directly on a web server</i>, normally by a system administrator. In most cases, running Certbot on your personal computer is not a useful option. The instructions below relate to installing and running Certbot on a server.</p>
<h3>Installation</h3>
<p>Unless you have very specific requirements, we kindly suggest that you use the installation instructions for your system found at &lt;https://certbot.eff.org/instructions&gt;.</p> <h3>Snap (Recommended)</h3>
<p>Our instructions are the same across all systems that use Snap. You can find instructions for installing Certbot through Snap can be found at &lt;https://certbot.eff.org/instructions&gt; by selecting your server software and then choosing &quot;snapd&quot; in the &quot;System&quot; dropdown menu.</p>
<p>Most modern Linux distributions (basically any that use systemd) can install Certbot packaged as a snap. Snaps are available for x86_64, ARMv7 and ARMv8 architectures. The Certbot snap provides an easy way to ensure you have the latest version of Certbot with features like automated certificate renewal preconfigured.</p>
<p>If you unable to use snaps, you can use an alternate method for installing <b>certbot</b>.</p> <h3>Alternative 1: Docker</h3>
<p>Docker &lt;https://docker.com&gt; is an amazingly simple and quick way to obtain a certificate. However, this mode of operation is unable to install certificates or configure your webserver, because our installer plugins cannot reach your webserver from inside the Docker container.</p>
<p>Most users should use the instructions at certbot.eff.org &lt;https://certbot.eff.org/instructions&gt;. You should only use Docker if you are sure you know what you are doing and have a good reason to do so.</p>
<p>You should definitely read the Where are my certificates? section, in order to know how to manage the certificates manually. Our ciphersuites page &lt;ciphers.html&gt; provides some information about recommended ciphersuites. If none of these make much sense to you, you should definitely use the installation method recommended for your system at certbot.eff.org &lt;https://certbot.eff.org/instructions&gt;, which enables you to use installer plugins that cover both of those hard topics.</p>
<p>If you're still not convinced and have decided to use this method, from the server that the domain you're requesting a certificate for resolves to, install Docker &lt;https://docs.docker.com/engine/installation/&gt;, then issue a command like the one found below. If you are using Certbot with the Standalone plugin, you will need to make the port it uses accessible from outside of the container by including something like <b>-p 80:80</b> or <b>-p 443:443</b> on the command line before <b>certbot/certbot</b>.</p> 
<pre>sudo docker run -it --rm --name certbot \
            -v &quot;/etc/letsencrypt:/etc/letsencrypt&quot; \
            -v &quot;/var/lib/letsencrypt:/var/lib/letsencrypt&quot; \
            certbot/certbot certonly
</pre>
<p>Running Certbot with the <b>certonly</b> command will obtain a certificate and place it in the directory <b>/etc/letsencrypt/live</b> on your system. Because Certonly cannot install the certificate from within Docker, you must install the certificate manually according to the procedure recommended by the provider of your webserver.</p>
<p>There are also Docker images for each of Certbot's DNS plugins available at &lt;https://hub.docker.com/u/certbot&gt; which automate doing domain validation over DNS for popular providers. To use one, just replace <b>certbot/certbot</b> in the command above with the name of the image you want to use. For example, to use Certbot's plugin for Amazon Route 53, you'd use <b>certbot/dns-route53</b>. You may also need to add flags to Certbot and/or mount additional directories to provide access to your DNS API credentials as specified in the DNS plugin documentation.</p>
<p>For more information about the layout of the <b>/etc/letsencrypt</b> directory, see Where are my certificates?.</p> <h3>Alternative 2: Pip</h3>
<p>Installing Certbot through pip is only supported on a best effort basis and when using a virtual environment. Instructions for installing Certbot through pip can be found at &lt;https://certbot.eff.org/instructions&gt; by selecting your server software and then choosing &quot;pip&quot; in the &quot;System&quot; dropdown menu.</p> <h3>Alternative 3: Third Party Distributions</h3>
<p>Third party distributions exist for other specific needs. They often are maintained by these parties outside of Certbot and tend to rapidly fall out of date on LTS-style distributions.</p> <h3>Certbot-Auto [Deprecated]</h3>
<p>We used to have a shell script named <b>certbot-auto</b> to help people install Certbot on UNIX operating systems, however, this script is no longer supported.</p>
<p>Please remove <b>certbot-auto</b>. To do so, you need to do three things:</p> <dl> 
<dt>1.</dt> 
<dd>If you added a cron job or systemd timer to automatically run certbot-auto to renew your certificates, you should delete it. If you did this by following our instructions, you can delete the entry added to <b>/etc/crontab</b> by running a command like <b>sudo sed -i '/certbot-auto/d' /etc/crontab</b>.</dd> 
<dt>2.</dt> 
<dd>Delete the certbot-auto script. If you placed it in <b>/usr/local/bin`</b> like we recommended, you can delete it by running <b>sudo rm /usr/local/bin/certbot-auto</b>.</dd> 
<dt>3.</dt> 
<dd>Delete the Certbot installation created by certbot-auto by running <b>sudo rm -rf /opt/eff.org</b>.</dd>
</dl><h2>USER GUIDE</h2> <h3>Table of Contents</h3> <ul> <li>Certbot Commands</li> <li>Getting certificates (and choosing plugins)</li>
</ul> <ul> <li>Apache</li> <li>Webroot</li> <li>Nginx</li> <li>Standalone</li> <li>DNS Plugins</li> <li>Manual</li> <li>Combining plugins</li> <li>Third-party plugins</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Managing certificates</dd>
</dl> <ul> <li>Re-creating and Updating Existing Certificates</li> <li>Changing a Certificate's Domains</li> <li>RSA and ECDSA keys</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Changing a certificate's key type</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Revoking certificates</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Revoking by account key or certificate private key</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>Deleting certificates</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Safely deleting certificates</dd>
</dl>
<ul> <li>Renewing certificates</li> <li>Renaming certificates</li> <li>Modifying the Renewal Configuration of Existing Certificates</li>
</ul> <ul> <li>Certbot v2.3.0 and newer</li> <li>Certbot v2.2.0 and older</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Automated Renewals</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Setting up automated renewal</dd>
</dl>
<ul> <li>Where are my certificates?</li> <li>Pre and Post Validation Hooks</li> <li>Changing the ACME Server</li> <li>Lock Files</li> <li>Configuration file</li> <li>Log Rotation</li> <li>Certbot command-line options</li> <li>Getting help</li>
</ul><h3>Certbot Commands</h3>
<p>Certbot uses a number of different commands (also referred to as &quot;subcommands&quot;) to request specific actions such as obtaining, renewing, or revoking certificates. The most important and commonly-used commands will be discussed throughout this document; an exhaustive list also appears near the end of the document.</p>
<p>The <b>certbot</b> script on your web server might be named <b>letsencrypt</b> if your system uses an older package. Throughout the docs, whenever you see <b>certbot</b>, swap in the correct name as needed.</p> <h3>Getting certificates (and choosing plugins)</h3>
<p>Certbot helps you achieve two tasks:</p> <dl> 
<dt>1.</dt> 
<dd>Obtaining a certificate: automatically performing the required authentication steps to prove that you control the domain(s), saving the certificate to <b>/etc/letsencrypt/live/</b> and renewing it on a regular schedule.</dd> 
<dt>2.</dt> 
<dd>Optionally, installing that certificate to supported web servers (like Apache or nginx) and other kinds of servers. This is done by automatically modifying the configuration of your server in order to use the certificate.</dd>
</dl><p>To obtain a certificate and also install it, use the <b>certbot run</b> command (or <b>certbot</b>, which is the same).</p>
<p>To just obtain the certificate without installing it anywhere, the <b>certbot certonly</b> (&quot;certificate only&quot;) command can be used.</p>
<p>Some example ways to use Certbot:</p> 
<pre># Obtain and install a certificate:
certbot
# Obtain a certificate but don't install it:
certbot certonly
# You may specify multiple domains with -d and obtain and
# install different certificates by running Certbot multiple times:
certbot certonly -d example.com -d www.example.com
certbot certonly -d app.example.com -d api.example.com
</pre>
<p>To perform these tasks, Certbot will ask you to choose from a selection of authenticator and installer plugins. The appropriate choice of plugins will depend on what kind of server software you are running and plan to use your certificates with.</p>
<p><b>Authenticators</b> are plugins which automatically perform the required steps to prove that you control the domain names you're trying to request a certificate for. An authenticator is always required to obtain a certificate.</p>
<p><b>Installers</b> are plugins which can automatically modify your web server's configuration to serve your website over HTTPS, using the certificates obtained by Certbot. An installer is only required if you want Certbot to install the certificate to your web server.</p>
<p>Some plugins are both authenticators and installers and it is possible to specify a distinct combination of authenticator and plugin.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Plugin</td> <td style="border-right-style: solid;">Auth</td> <td style="border-right-style: solid;">Inst</td> <td style="border-right-style: solid;">Notes</td> <td>Challenge types (and port)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">apache</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Automates obtaining and installing a certificate with Apache.</td> <td>http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (80)</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nginx</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Automates obtaining and installing a certificate with Nginx.</td> <td>http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (80)</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">webroot</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Obtains a certificate by writing to the webroot directory of an already running webserver.</td> <td>http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (80)</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">standalone</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Uses a &quot;standalone&quot; webserver to obtain a certificate. Requires port 80 to be available. This is useful on systems with no webserver, or when direct integration with the local webserver is not supported or not desired.</td> <td>http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (80)</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DNS plugins</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">This category of plugins automates obtaining a certificate by modifying DNS records to prove you have control over a domain. Doing domain validation in this way is the only way to obtain wildcard certificates from Let's Encrypt.</td> <td>dns-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.4&gt; (53)</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr> <td style="border-right-style: solid;">manual</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Obtain a certificate by manually following instructions to perform domain validation yourself. Certificates created this way do not support autorenewal. Autorenewal may be enabled by providing an authentication hook script to automate the domain validation steps.</td> <td>http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (80) or dns-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.4&gt; (53)</td> </tr>
</table><p>Under the hood, plugins use one of several ACME protocol challenges &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8&gt; to prove you control a domain. The options are http-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.3&gt; (which uses port 80) and dns-01 &lt;https://datatracker.ietf.org/doc/html/rfc8555#section-8.4&gt; (requiring configuration of a DNS server on port 53, though that's often not the same machine as your webserver). A few plugins support more than one challenge type, in which case you can choose one with <b>--preferred-challenges</b>.</p>
<p>There are also many third-party-plugins available. Below we describe in more detail the circumstances in which each plugin can be used, and how to use it.</p> <h3>Apache</h3>
<p>The Apache plugin currently supports &lt;https://github.com/certbot/certbot/blob/main/certbot/src/certbot/_internal/plugins/apache/entrypoint.py&gt; modern OSes based on Debian, Fedora, SUSE, Gentoo, CentOS and Darwin. This automates both obtaining <i>and</i> installing certificates on an Apache webserver. To specify this plugin on the command line, simply include <b>--apache</b>.</p> <h3>Webroot</h3>
<p>If you're running a local webserver for which you have the ability to modify the content being served, and you'd prefer not to stop the webserver during the certificate issuance process, you can use the webroot plugin to obtain a certificate by including <b>certonly</b> and <b>--webroot</b> on the command line. In addition, you'll need to specify <b>--webroot-path</b> or <b>-w</b> with the top-level directory (&quot;web root&quot;) containing the files served by your webserver. For example, <b>--webroot-path /var/www/html</b> or <b>--webroot-path /usr/share/nginx/html</b> are two common webroot paths.</p>
<p>If you're getting a certificate for many domains at once, the plugin needs to know where each domain's files are served from, which could potentially be a separate directory for each domain. When requesting a certificate for multiple domains, each domain will use the most recently specified <b>--webroot-path</b>. So, for instance,</p> 
<pre>certbot certonly --webroot -w /var/www/example -d www.example.com -d example.com -w /var/www/other -d other.example.net -d another.other.example.net
</pre>
<p>would obtain a single certificate for all of those names, using the <b>/var/www/example</b> webroot directory for the first two, and <b>/var/www/other</b> for the second two.</p>
<p>The webroot plugin works by creating a temporary file for each of your requested domains in <b>${webroot-path}/.well-known/acme-challenge</b>. Then the Let's Encrypt validation server makes HTTP requests to validate that the DNS for each requested domain resolves to the server running certbot. An example request made to your web server would look like:</p> 
<pre>66.133.109.36 - - [05/Jan/2016:20:11:24 -0500] &quot;GET /.well-known/acme-challenge/HGr8U1IeTW4kY_Z6UIyaakzOkyQgPr_7ArlLgtZE8SX HTTP/1.1&quot; 200 87 &quot;-&quot; &quot;Mozilla/5.0 (compatible; Let's Encrypt validation server; +https://www.letsencrypt.org)&quot;
</pre>
<p>Note that to use the webroot plugin, your server must be configured to serve files from hidden directories. If <b>/.well-known</b> is treated specially by your webserver configuration, you might need to modify the configuration to ensure that files inside <b>/.well-known/acme-challenge</b> are served by the webserver.</p>
<p>Under Windows, Certbot will generate a <b>web.config</b> file, if one does not already exist, in <b>/.well-known/acme-challenge</b> in order to let IIS serve the challenge files even if they do not have an extension.</p> <h3>Nginx</h3>
<p>The Nginx plugin should work for most configurations. We recommend backing up Nginx configurations before using it (though you can also revert changes to configurations with <b>certbot --nginx rollback</b>). You can use it by providing the <b>--nginx</b> flag on the commandline.</p> 
<pre>certbot --nginx
</pre>
<h3>Standalone</h3>
<p>Use standalone mode to obtain a certificate if you don't want to use (or don't currently have) existing server software. The standalone plugin does not rely on any other server software running on the machine where you obtain the certificate.</p>
<p>To obtain a certificate using a &quot;standalone&quot; webserver, you can use the standalone plugin by including <b>certonly</b> and <b>--standalone</b> on the command line. This plugin needs to bind to port 80 in order to perform domain validation, so you may need to stop your existing webserver.</p>
<p>It must still be possible for your machine to accept inbound connections from the Internet on the specified port using each requested domain name.</p>
<p>By default, Certbot first attempts to bind to the port for all interfaces using IPv6 and then bind to that port using IPv4; Certbot continues so long as at least one bind succeeds. On most Linux systems, IPv4 traffic will be routed to the bound IPv6 port and the failure during the second bind is expected.</p>
<p>Use <b>--&lt;challenge-type&gt;-address</b> to explicitly tell Certbot which interface (and protocol) to bind.</p> <h3>DNS Plugins</h3>
<p>If you'd like to obtain a wildcard certificate from Let's Encrypt or run <b>certbot</b> on a machine other than your target webserver, you can use one of Certbot's DNS plugins.</p>
<p>These plugins are not included in a default Certbot installation and must be installed separately. They are available in many OS package managers, as Docker images, and as snaps. Visit &lt;https://certbot.eff.org&gt; to learn the best way to use the DNS plugins on your system.</p>
<p>Once installed, you can find documentation on how to use each plugin at:</p> <ul> <li>certbot-dns-cloudflare &lt;https://certbot-dns-cloudflare.readthedocs.io&gt;</li> <li>certbot-dns-digitalocean &lt;https://certbot-dns-digitalocean.readthedocs.io&gt;</li> <li>certbot-dns-dnsimple &lt;https://certbot-dns-dnsimple.readthedocs.io&gt;</li> <li>certbot-dns-dnsmadeeasy &lt;https://certbot-dns-dnsmadeeasy.readthedocs.io&gt;</li> <li>certbot-dns-gehirn &lt;https://certbot-dns-gehirn.readthedocs.io&gt;</li> <li>certbot-dns-google &lt;https://certbot-dns-google.readthedocs.io&gt;</li> <li>certbot-dns-linode &lt;https://certbot-dns-linode.readthedocs.io&gt;</li> <li>certbot-dns-luadns &lt;https://certbot-dns-luadns.readthedocs.io&gt;</li> <li>certbot-dns-nsone &lt;https://certbot-dns-nsone.readthedocs.io&gt;</li> <li>certbot-dns-ovh &lt;https://certbot-dns-ovh.readthedocs.io&gt;</li> <li>certbot-dns-rfc2136 &lt;https://certbot-dns-rfc2136.readthedocs.io&gt;</li> <li>certbot-dns-route53 &lt;https://certbot-dns-route53.readthedocs.io&gt;</li> <li>certbot-dns-sakuracloud &lt;https://certbot-dns-sakuracloud.readthedocs.io&gt;</li>
</ul><h3>Manual</h3>
<p>If you'd like to obtain a certificate running <b>certbot</b> on a machine other than your target webserver or perform the steps for domain validation yourself, you can use the manual plugin. While hidden from the UI, you can use the plugin to obtain a certificate by specifying <b>certonly</b> and <b>--manual</b> on the command line. This requires you to copy and paste commands into another terminal session, which may be on a different computer.</p>
<p>The manual plugin can use either the <b>http</b> or the <b>dns</b> challenge. You can use the <b>--preferred-challenges</b> option to choose the challenge of your preference.</p>
<p>The <b>http</b> challenge will ask you to place a file with a specific name and specific content in the <b>/.well-known/acme-challenge/</b> directory directly in the top-level directory (“web root”) containing the files served by your webserver. In essence it's the same as the webroot plugin, but not automated.</p>
<p>When using the <b>dns</b> challenge, <b>certbot</b> will ask you to place a TXT DNS record with specific contents under the domain name consisting of the hostname for which you want a certificate issued, prepended by <b>_acme-challenge</b>.</p>
<p>For example, for the domain <b>example.com</b>, a zone file entry would look like:</p> 
<pre>_acme-challenge.example.com. 300 IN TXT &quot;gfj9Xq...Rg85nM&quot;
</pre>
<p><b>Renewal with the manual plugin</b></p>
<p>Certificates created using <b>--manual</b> <b>do not</b> support automatic renewal unless combined with an authentication hook script via <b>--manual-auth-hook</b> to automatically set up the required HTTP and/or TXT challenges.</p>
<p>If you can use one of the other plugins which support autorenewal to create your certificate, doing so is highly recommended.</p>
<p>To manually renew a certificate using <b>--manual</b> without hooks, repeat the same <b>certbot --manual</b> command you used to create the certificate originally. As this will require you to copy and paste new HTTP files or DNS TXT records, the command cannot be automated with a cron job.</p> <h3>Combining plugins</h3>
<p>Sometimes you may want to specify a combination of distinct authenticator and installer plugins. To do so, specify the authenticator plugin with <b>--authenticator</b> or <b>-a</b> and the installer plugin with <b>--installer</b> or <b>-i</b>.</p>
<p>For instance, you could create a certificate using the webroot plugin for authentication and the apache plugin for installation.</p> 
<pre>certbot run -a webroot -i apache -w /var/www/html -d example.com
</pre>
<p>Or you could create a certificate using the manual plugin for authentication and the nginx plugin for installation. (Note that this certificate cannot be renewed automatically.)</p> 
<pre>certbot run -a manual -i nginx -d example.com
</pre>
<h3>Third-party plugins</h3>
<p>There are also a number of third-party plugins for the client, provided by other developers. Many are beta/experimental, but some are already in widespread use:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Plugin</td> <td style="border-right-style: solid;">Auth</td> <td style="border-right-style: solid;">Inst</td> <td>Notes</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">haproxy &lt;https://github.com/greenhost/certbot-haproxy&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td>Integration with the HAProxy load balancer</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">s3front &lt;https://github.com/dlapiduz/letsencrypt-s3front&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td>Integration with Amazon CloudFront distribution of S3 buckets</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">gandi &lt;https://github.com/obynio/certbot-plugin-gandi&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>Obtain certificates via the Gandi LiveDNS API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">varnish &lt;https://git.sesse.net/?p=letsencrypt-varnish-plugin&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>Obtain certificates via a Varnish server</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">external-auth &lt;https://github.com/EnigmaBridge/certbot-external-auth&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td>A plugin for convenient scripting</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pritunl &lt;https://github.com/kharkevich/letsencrypt-pritunl&gt;</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Y</td> <td>Install certificates in pritunl distributed OpenVPN servers</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">proxmox &lt;https://github.com/kharkevich/letsencrypt-proxmox&gt;</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Y</td> <td>Install certificates in Proxmox Virtualization servers</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-standalone &lt;https://github.com/siilike/certbot-dns-standalone&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>Obtain certificates via an integrated DNS server</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-ispconfig &lt;https://github.com/m42e/certbot-dns-ispconfig&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using ISPConfig as DNS server</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-cloudns &lt;https://github.com/inventage/certbot-dns-cloudns&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using ClouDNS API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-clouddns &lt;https://github.com/vshosting/certbot-dns-clouddns&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using CloudDNS API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-lightsail &lt;https://github.com/noi/certbot-dns-lightsail&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Amazon Lightsail DNS API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-inwx &lt;https://github.com/oGGy990/certbot-dns-inwx/&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td>DNS Authentication for INWX through the XML API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-azure &lt;https://github.com/terricain/certbot-dns-azure&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Azure DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-godaddy &lt;https://github.com/miigotu/certbot-dns-godaddy&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Godaddy DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-yandexcloud &lt;https://github.com/PykupeJIbc/certbot-dns-yandexcloud&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Yandex Cloud DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-bunny &lt;https://github.com/mwt/certbot-dns-bunny&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using BunnyDNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">njalla &lt;https://github.com/chaptergy/certbot-dns-njalla&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for njalla</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">DuckDNS &lt;https://github.com/infinityofspace/certbot_dns_duckdns&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for DuckDNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Porkbun &lt;https://github.com/infinityofspace/certbot_dns_porkbun&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for Porkbun</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Infomaniak &lt;https://github.com/Infomaniak/certbot-dns-infomaniak&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Infomaniak Domains API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-multi &lt;https://github.com/alexzorin/certbot-dns-multi&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS authentication of 100+ providers using go-acme/lego</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-dnsmanager &lt;https://github.com/stayallive/certbot-dns-dnsmanager&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for dnsmanager.io</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">standalone-nfq &lt;https://github.com/alexzorin/certbot-standalone-nfq&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>HTTP Authentication that works with any webserver (Linux only)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-solidserver &lt;https://gitlab.com/charlyhong/certbot-dns-solidserver&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using SOLIDserver (EfficientIP)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-stackit &lt;https://github.com/stackitcloud/certbot-dns-stackit&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using STACKIT DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-ionos &lt;https://github.com/ionos-cloud/certbot-dns-ionos-cloud&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using IONOS Cloud DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-mijn-host &lt;https://github.com/mijnhost/certbot-dns-mijn-host&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using mijn.host DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nginx-unit &lt;https://github.com/kea/certbot-nginx-unit&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">Y</td> <td>Automates obtaining and installing a certificate with Nginx Unit</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-cdmon &lt;https://github.com/rascazzione/certbot-dns-cdmon&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using cdmon's API</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-synergy-wholesale &lt;https://github.com/ALameLlama/certbot-dns-synergy-wholesale&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication using Synergy Wholesale DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">pkcs12 &lt;https://github.com/nasa-gcn/certbot-pkcs12&gt;</td> <td style="border-right-style: solid;">N</td> <td style="border-right-style: solid;">Y</td> <td>Install certificates as PKCS#12 archives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-hetzner-cloud &lt;https://github.com/rolschewsky/certbot-dns-hetzner-cloud&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for Hetzner Cloud DNS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">dns-czechia &lt;https://github.com/CZECHIA-COM/certbot-dns-czechia&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for czechia.com</td> </tr> <tr> <td style="border-right-style: solid;">dns-eurodns &lt;https://pypi.org/project/certbot-dns-eurodns/&gt;</td> <td style="border-right-style: solid;">Y</td> <td style="border-right-style: solid;">N</td> <td>DNS Authentication for EuroDNS</td> </tr>
</table>
<p>If you're interested, you can also write your own plugin.</p> <h3>Managing certificates</h3>
<p>To view a list of the certificates Certbot knows about, run the <b>certificates</b> subcommand:</p>
<p><b>certbot certificates</b></p>
<p>This returns information in the following format:</p> 
<pre>Found the following certificates:
  Certificate Name: example.com
    Domains: example.com, www.example.com
    Expiry Date: 2017-02-19 19:53:00+00:00 (VALID: 30 days)
    Certificate Path: /etc/letsencrypt/live/example.com/fullchain.pem
    Key Type: RSA
    Private Key Path: /etc/letsencrypt/live/example.com/privkey.pem
</pre>
<p><b>Certificate Name</b> shows the name of the certificate. Pass this name using the <b>--cert-name</b> flag to specify a particular certificate for the <b>run</b>, <b>certonly</b>, <b>certificates</b>, <b>renew</b>, and <b>delete</b> commands. The certificate name cannot contain filepath separators (i.e. '/' or '\', depending on the platform). Example:</p> 
<pre>certbot certonly --cert-name example.com
</pre>
<h3>Re-creating and Updating Existing Certificates</h3>
<p>You can use <b>certonly</b> or <b>run</b> subcommands to request the creation of a single new certificate even if you already have an existing certificate with some of the same domain names.</p>
<p>If a certificate is requested with <b>run</b> or <b>certonly</b> specifying a certificate name that already exists, Certbot updates the existing certificate. Otherwise a new certificate is created and assigned the specified name.</p>
<p>The <b>--force-renewal</b>, <b>--duplicate</b>, and <b>--expand</b> options control Certbot's behavior when re-creating a certificate with the same name as an existing certificate. If you don't specify a requested behavior, Certbot may ask you what you intended.</p>
<p><b>--force-renewal</b> tells Certbot to request a new certificate with the same domains as an existing certificate. Each domain must be explicitly specified via <b>-d</b>. If successful, this certificate is saved alongside the earlier one and symbolic links (the &quot;<b>live</b>&quot; reference) will be updated to point to the new certificate. This is a valid method of renewing a specific individual certificate.</p>
<p><b>--duplicate</b> tells Certbot to create a separate, unrelated certificate with the same domains as an existing certificate. This certificate is saved completely separately from the prior one. Most users will not need to issue this command in normal circumstances.</p>
<p><b>--expand</b> tells Certbot to update an existing certificate with a new certificate that contains all of the old domains and one or more additional new domains. With the <b>--expand</b> option, use the <b>-d</b> option to specify all existing domains and one or more new domains.</p>
<p>Example:</p> 
<pre>certbot --expand -d existing.com,example.com,newdomain.com
</pre>
<p>If you prefer, you can specify the domains individually like this:</p> 
<pre>certbot --expand -d existing.com -d example.com -d newdomain.com
</pre>
<p>Consider using <b>--cert-name</b> instead of <b>--expand</b>, as it gives more control over which certificate is modified and it lets you remove domains as well as adding them.</p>
<p><b>--allow-subset-of-names</b> tells Certbot to continue with certificate generation if only some of the specified domain authorizations can be obtained. This may be useful if some domains specified in a certificate no longer point at this system.</p>
<p>Whenever you obtain a new certificate in any of these ways, the new certificate exists alongside any previously obtained certificates, whether or not the previous certificates have expired. The generation of a new certificate counts against several rate limits that are intended to prevent abuse of the ACME protocol, as described here &lt;https://letsencrypt.org/docs/rate-limits/&gt;.</p> <h3>Changing a Certificate's Domains</h3>
<p>The <b>--cert-name</b> flag can also be used to modify the domains a certificate contains, by specifying new domains using the <b>-d</b> or <b>--domains</b> flag. If certificate <b>example.com</b> previously contained <b>example.com</b> and <b>www.example.com</b>, it can be modified to only contain <b>example.com</b> by specifying only <b>example.com</b> with the <b>-d</b> or <b>--domains</b> flag. Example:</p> 
<pre>certbot certonly --cert-name example.com -d example.com
</pre>
<p>The same format can be used to expand the set of domains a certificate contains, or to replace that set entirely:</p> 
<pre>certbot certonly --cert-name example.com -d example.org,www.example.org
</pre>
<h3>RSA and ECDSA keys</h3>
<p>Certbot supports two certificate private key algorithms: <b>rsa</b> and <b>ecdsa</b>.</p>
<p>As of version 2.0.0, Certbot defaults to ECDSA <b>secp256r1</b> (P-256) certificate private keys for all new certificates. Existing certificates will continue to renew using their existing key type, unless a key type change is requested.</p>
<p>The type of key used by Certbot can be controlled through the <b>--key-type</b> option. You can use the <b>--elliptic-curve</b> option to control the curve used in ECDSA certificates and the <b>--rsa-key-size</b> option to control the size of RSA keys.</p>
<p><b>Warning:</b></p> <p>If you obtain certificates using ECDSA keys, you should be careful not to downgrade to a Certbot version earlier than 1.10.0 where ECDSA keys were not supported. Downgrades like this are possible if you switch from something like the snaps or pip to packages provided by your operating system which often lag behind.</p><h3>Changing a certificate's key type</h3>
<p>Unless you are aware that you need to support very old HTTPS clients that are not supported by most sites, you can safely transition your site to use ECDSA keys instead of RSA keys.</p>
<p>If you want to change a single certificate to use ECDSA keys, you'll need to create or renew a certificate while setting <b>--key-type ecdsa</b> on the command line:</p> 
<pre>certbot renew --key-type ecdsa --cert-name example.com --force-renewal
</pre>
<p>If you want to use ECDSA keys for all certificates in the future (including renewals of existing certificates), you can add the following line to Certbot's configuration file:</p> 
<pre>key-type = ecdsa
</pre>
<p>which will take effect upon the next renewal of each certificate.</p> <h3>Revoking certificates</h3>
<p>If you need to revoke a certificate, use the <b>revoke</b> subcommand to do so.</p>
<p>A certificate may be revoked by providing its name (see <b>certbot certificates</b>) or by providing its path directly:</p> 
<pre>certbot revoke --cert-name example.com
certbot revoke --cert-path /etc/letsencrypt/live/example.com/cert.pem
</pre>
<p>If the certificate being revoked was obtained via the <b>--staging</b>, <b>--test-cert</b> or a non-default <b>--server</b> flag, that flag must be passed to the <b>revoke</b> subcommand.</p>
<p><b>Note:</b></p> <p>After revocation, Certbot will (by default) ask whether you want to <b>delete</b> the certificate. Unless deleted, Certbot will try to renew revoked certificates the next time <b>certbot renew</b> runs.</p><p>You can also specify the reason for revoking your certificate by using the <b>reason</b> flag. Reasons include <b>unspecified</b> which is the default, as well as <b>keycompromise</b>, <b>affiliationchanged</b>, <b>superseded</b>, and <b>cessationofoperation</b>:</p> 
<pre>certbot revoke --cert-name example.com --reason keycompromise
</pre>
<h3>Revoking by account key or certificate private key</h3>
<p>By default, Certbot will try revoke the certificate using your ACME account key. If the certificate was created from the same ACME account, the revocation will be successful.</p>
<p>If you instead have the corresponding private key file to the certificate you wish to revoke, use <b>--key-path</b> to perform the revocation from any ACME account:</p> 
<pre>certbot revoke --cert-path /etc/letsencrypt/live/example.com/cert.pem --key-path /etc/letsencrypt/live/example.com/privkey.pem
</pre>
<h3>Deleting certificates</h3>
<p>If you need to delete a certificate, use the <b>delete</b> subcommand.</p>
<p><b>Note:</b></p> <p>Read this and the Safely deleting certificates sections carefully. This is an irreversible operation and must be done with care.</p><p>Certbot does not automatically revoke a certificate before deleting it. If you're no longer using a certificate and don't plan to use it anywhere else, you may want to follow the instructions in Revoking certificates instead. Generally, there's no need to revoke a certificate if its private key has not been compromised, but you may still receive expiration emails from Let's Encrypt unless you revoke.</p>
<p><b>Note:</b></p> <p>Do not manually delete certificate files from inside <b>/etc/letsencrypt/</b>. Always use the <b>delete</b> subcommand.</p><p>A certificate may be deleted by providing its name with <b>--cert-name</b>. You may find its name using <b>certbot certificates</b>.</p>
<p>Otherwise, you will be prompted to choose one or more certificates to delete:</p> 
<pre>certbot delete --cert-name example.com
# or to choose from a list:
certbot delete
</pre>
<h3>Safely deleting certificates</h3>
<p>Deleting a certificate without following the proper steps can result in a non-functioning server. To safely delete a certificate, follow all the steps below to make sure that references to a certificate are removed from the configuration of any installed server software (Apache, nginx, Postfix, etc) <i>before</i> deleting the certificate.</p>
<p>To explain further, when installing a certificate, Certbot modifies Apache or nginx's configuration to load the certificate and its private key from the <b>/etc/letsencrypt/live/</b> directory. Before deleting a certificate, it is necessary to undo that modification, by removing any references to the certificate from the webserver's configuration files.</p>
<p>Follow these steps to safely delete a certificate:</p> <dl> 
<dt>1.</dt> 
<dd>Find all references to the certificate (substitute <b>example.com</b> in the command for the name of the certificate you wish to delete):</dd>
</dl> 
<pre>sudo bash -c 'grep -R live/example.com /etc/{nginx,httpd,apache2}'
</pre>
<p>If there are no references found, skip directly to Step 4.</p>
<p>If some references are found, they will look something like:</p> 
<pre>/etc/apache2/sites-available/000-default-le-ssl.conf:SSLCertificateFile /etc/letsencrypt/live/example.com/fullchain.pem
/etc/apache2/sites-available/000-default-le-ssl.conf:SSLCertificateKeyFile /etc/letsencrypt/live/example.com/privkey.pem
</pre>
<dl> 
<dt>2.</dt> 
<dd>You will need a self-signed certificate to replace the certificate you are deleting. The following command will generate one for you, saving the certificate at <b>/etc/letsencrypt/self-signed-cert.pem</b> and its private key at <b>/etc/letsencrypt/self-signed-privkey.pem</b>:</dd>
</dl> 
<pre>sudo openssl req -nodes -batch -x509 -newkey rsa:2048 -keyout /etc/letsencrypt/self-signed-privkey.pem -out /etc/letsencrypt/self-signed-cert.pem -days 356
</pre>
<dl> 
<dt>3.</dt> 
<dd>For each reference found in Step 1, open the file in a text editor and replace the reference to the existing certificate with a reference to the self-signed certificate. <p>Continuing from the previous example, you would open <b>/etc/apache2/sites-available/000-default-le-ssl.conf</b> in a text editor and modify the two matching lines of text to instead say:</p> </dd>
</dl> 
<pre>SSLCertificateFile /etc/letsencrypt/self-signed-cert.pem
SSLCertificateKeyFile /etc/letsencrypt/self-signed-privkey.pem
</pre>
<dl> 
<dt>4.</dt> 
<dd>It is now safe to delete the certificate. Do so by running:</dd>
</dl> 
<pre>sudo certbot delete --cert-name example.com
</pre>
<h3>Renewing certificates</h3>
<p><b>See also:</b></p> <p>Most Certbot installations come with automatic renewal out of the box. See Automated Renewals for more details.</p><p><b>See also:</b></p> <p>Users of the Manual plugin should note that <b>--manual</b> certificates will not renew automatically, unless combined with authentication hook scripts. See Renewal with the manual plugin.</p><p>Certbot supports a <b>renew</b> action to check all installed certificates for impending expiry and attempt to renew them. The simplest form is simply</p>
<p><b>certbot renew</b></p>
<p>This command attempts to renew any previously-obtained certificates which are ready for renewal. As of Certbot 4.0.0, a certificate is considered ready for renewal when less than 1/3rd of its lifetime remains. For certificates with a lifetime of 10 days or less, that threshold is 1/2 of the lifetime. Prior to Certbot 4.0.0 the threshold was a fixed 30 days.</p>
<p>The same plugin and options that were used at the time the certificate was originally issued will be used for the renewal attempt, unless you specify other plugins or options. Unlike <b>certonly</b>, <b>renew</b> acts on multiple certificates and always takes into account whether each one is near expiry. Because of this, <b>renew</b> is suitable (and designed) for automated use, to allow your system to automatically renew each certificate when appropriate. Since <b>renew</b> only renews certificates that are near expiry it can be run as frequently as you want - since it will usually take no action.</p>
<p>The <b>renew</b> command includes hooks for running commands or scripts before or after a certificate is renewed. For example, if you have a single certificate obtained using the standalone plugin, you might need to stop the webserver before renewing so standalone can bind to the necessary ports, and then restart it after the plugin is finished. Example:</p> 
<pre>certbot renew --pre-hook &quot;service nginx stop&quot; --post-hook &quot;service nginx start&quot;
</pre>
<p>If a hook exits with a non-zero exit code, the error will be printed to <b>stderr</b> but renewal will be attempted anyway. A failing hook doesn't directly cause Certbot to exit with a non-zero exit code, but since Certbot exits with a non-zero exit code when renewals fail, a failed hook causing renewal failures will indirectly result in a non-zero exit code. Hooks will only be run if a certificate is due for renewal, so you can run the above command frequently without unnecessarily stopping your webserver.</p>
<p>When Certbot detects that a certificate is due for renewal, <b>--pre-hook</b> and <b>--post-hook</b> hooks run before and after each attempt to renew it. If you want your hook to run only after a successful renewal, use <b>--deploy-hook</b> in a command like this.</p>
<p><b>certbot renew --deploy-hook /path/to/deploy-hook-script</b></p>
<p>You can also specify hooks by placing files in subdirectories of Certbot's configuration directory. Assuming your configuration directory is <b>/etc/letsencrypt</b>, any executable files found in <b>/etc/letsencrypt/renewal-hooks/pre</b>, <b>/etc/letsencrypt/renewal-hooks/deploy</b>, and <b>/etc/letsencrypt/renewal-hooks/post</b> will be run as pre, deploy, and post hooks respectively. These hooks are run in alphabetical order. (The order the hooks are run is determined by the byte value of the characters in their filenames and is not dependent on your locale.)</p>
<p>Prior to certbot 3.2.0, hooks in directories were only run when certificates were renewed with the <b>renew</b> subcommand, but as of 3.2.0, they are run for any subcommand.</p>
<p>Hooks specified in the command line, configuration file, or renewal configuration files are run as usual after running all hooks in these directories. One minor exception to this is if a hook specified elsewhere is simply the path to an executable file in the hook directory of the same type (e.g. your pre-hook is the path to an executable in <b>/etc/letsencrypt/renewal-hooks/pre</b>), the file is not run a second time. You can stop Certbot from automatically running executables found in these directories by including <b>--no-directory-hooks</b> on the command line.</p>
<p>More information about hooks can be found by running <b>certbot --help renew</b>.</p>
<p>If you're sure that this command executes successfully without human intervention, you can add the command to <b>crontab</b> (since certificates are only renewed when they're determined to be near expiry, the command can run on a regular basis, like every week or every day). In that case, you are likely to want to use the <b>-q</b> or <b>--quiet</b> quiet flag to silence all output except errors.</p>
<p>If you are manually renewing all of your certificates, the <b>--force-renewal</b> flag may be helpful; it causes the expiration time of the certificate(s) to be ignored when considering renewal, and attempts to renew each and every installed certificate regardless of its age. (This form is not appropriate to run daily because each certificate will be renewed every day, which will quickly run into the certificate authority rate limit.)</p>
<p>Starting with Certbot 2.7.0, certbot provides the environment variables <b>RENEWED_DOMAINS</b> and <b>FAILED_DOMAINS</b> to all post renewal hooks. These variables contain a space separated list of domains. These variables can be used to determine if a renewal has succeeded or failed as part of your post renewal hook.</p>
<p>Note that options provided to <b>certbot renew</b> will apply to <i>every</i> certificate for which renewal is attempted; for example, <b>certbot renew --rsa-key-size 4096</b> would try to replace every near-expiry certificate with an equivalent certificate using a 4096-bit RSA public key. If a certificate is successfully renewed using specified options, those options will be saved and used for future renewals of that certificate.</p>
<p>An alternative form that provides for more fine-grained control over the renewal process (while renewing specified certificates one at a time), is <b>certbot certonly</b> with the complete set of subject domains of a specific certificate specified via <b>-d</b> flags. You may also want to include the <b>-n</b> or <b>--noninteractive</b> flag to prevent blocking on user input (which is useful when running the command from cron).</p>
<p><b>certbot certonly -n -d example.com -d www.example.com</b></p>
<p>All of the domains covered by the certificate must be specified in this case in order to renew and replace the old certificate rather than obtaining a new one; don't forget any <b>www.</b> domains! Specifying a subset of the domains creates a new, separate certificate containing only those domains, rather than replacing the original certificate. When run with a set of domains corresponding to an existing certificate, the <b>certonly</b> command attempts to renew that specific certificate.</p>
<p>Please note that the CA will send notification emails to the address you provide if you do not renew certificates that are about to expire.</p>
<p>Certbot is working hard to improve the renewal process, and we apologize for any inconvenience you encounter in integrating these commands into your individual environment.</p>
<p><b>Note:</b></p> <p><b>certbot renew</b> exit status will only be 1 if a renewal attempt failed. This means <b>certbot renew</b> exit status will be 0 if no certificate needs to be updated. If you write a custom script and expect to run a command only after a certificate was actually renewed you will need to use the <b>--deploy-hook</b> since the exit status will be 0 both on successful renewal and when renewal is not necessary.</p><h3>Renaming certificates</h3>
<p>While certbot does not have an internal rename function, it is possible to rename certs by requesting a new certificate using certbot's <b>--cert-name</b> flag.</p> <dl> 
<dt>1.</dt> 
<dd>View certificates with <b>certbot certificates</b> <p>The output might be something like:</p> </dd>
</dl> 
<pre>Found the following certs:
  Certificate Name: yourdomain.com-0001
    Serial Number: 2ce74f4e2b822211dd7648ea26c8927bdef6
    Key Type: ECDSA
    Domains: yourdomain.com subdomain.yourdomain.com
    Expiry Date: 2025-11-16 20:27:27+00:00 (INVALID: TEST_CERT)
    Certificate Path: /etc/letsencrypt/live/yourdomain.com-0001/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/yourdomain.com-0001/privkey.pem
  Certificate Name: yourdomain.com
    Serial Number: 2c72aa8cf58aa9fe9a33208d82304642d9ed
    Key Type: ECDSA
    Domains: yourdomain.com
    Expiry Date: 2025-11-16 19:22:47+00:00 (INVALID: TEST_CERT)
    Certificate Path: /etc/letsencrypt/live/yourdomain.com/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/yourdomain.com/privkey.pem
</pre>
<p>In this example, we will rename certificate <b>yourdomain.com-0001</b> to <b>yourdomain.com</b>.</p>
<dl> 
<dt>2.</dt> 
<dd>If the name you want is in use and you're not using that cert, delete it using the instructions in the Deleting certificates section. <p>You'll then have:</p> </dd>
</dl> 
<pre>Found the following certs:
  Certificate Name: yourdomain.com-0001
    Serial Number: 2ce74f4e2b822211dd7648ea26c8927bdef6
    Key Type: ECDSA
    Domains: yourdomain.com subdomain.yourdomain.com
    Expiry Date: 2025-11-16 20:27:27+00:00 (INVALID: TEST_CERT)
    Certificate Path: /etc/letsencrypt/live/yourdomain.com-0001/fullchain.pem
    Private Key Path: /etc/letsencrypt/live/yourdomain.com-0001/privkey.pem
</pre>
<dl> 
<dt>3.</dt> 
<dd>If you're not sure how you set the cert up initially, note relevant configuration options by inspecting <b>/etc/letsencrypt/renewal/yourdomain.com-0001.conf</b> <p>It will look something like:</p> </dd>
</dl> 
<pre>version = 4.2.0
archive_dir = /etc/letsencrypt/archive/yourdomain.com-0001
cert = /etc/letsencrypt/live/yourdomain.com-0001/cert.pem
privkey = /etc/letsencrypt/live/yourdomain.com-0001/privkey.pem
chain = /etc/letsencrypt/live/yourdomain.com-0001/chain.pem
fullchain = /etc/letsencrypt/live/yourdomain.com-0001/fullchain.pem
[renewalparams]
account = abcdef12345678910
server = https://acme-staging-v02.api.letsencrypt.org/directory
authenticator = standalone
key_type = ecdsa
post_hook = &quot;echo 'shut down server'&quot;
</pre>
<p>You'll want to note the authenticator, installer, server, any hooks, etc.</p>
<dl> 
<dt>4.</dt> 
<dd>Create a new cert with the options and name you want by running <b>certbot certonly --cert-name yourdomain.com -d yourdomain.com -d otherdomain.com --any-other-options</b>. The value for <b>--cert-name</b> can be anything you want; by default it is the first domain listed on the cert.</dd> 
<dt>5.</dt> 
<dd>Make sure that any links to your certificates are updated. If you're using certbot to manage the installation of certs on your webserver, you can run <b>certbot install --cert-name yourdomain.com</b>.</dd> 
<dt>6.</dt> 
<dd>Restart your webserver, if applicable.</dd> 
<dt>7.</dt> 
<dd>You can now delete the old certificate, again using the Deleting certificates section.</dd>
</dl><h3>Modifying the Renewal Configuration of Existing Certificates</h3>
<p>When creating a certificate, Certbot will keep track of all of the relevant options chosen by the user. At renewal time, Certbot will remember these options and apply them once again.</p>
<p>Sometimes, you may encounter the need to change some of these options for future certificate renewals. To achieve this, you will need to perform the following steps:</p> <h3>Certbot v2.3.0 and newer</h3>
<p>The <b>certbot reconfigure</b> command can be used to change a certificate's renewal options. This command will use the new renewal options to perform a test renewal against the Let's Encrypt staging server. If this is successful, the new renewal options will be saved and will apply to future renewals.</p>
<p>You will need to specify the <b>--cert-name</b>, which can be found by running <b>certbot certificates</b>.</p>
<p>A list of common options that may be updated with the <b>reconfigure</b> command can be found by running <b>certbot help reconfigure</b>.</p>
<p>As a practical example, if you were using the <b>webroot</b> authenticator and had relocated your website to another directory, you can change the <b>--webroot-path</b> to the new directory using the following command:</p> 
<pre>certbot reconfigure --cert-name example.com --webroot-path /path/to/new/location
</pre>
<h3>Certbot v2.2.0 and older</h3> <dl> 
<dt>1.</dt> 
<dd>Perform a <i>dry run renewal</i> with the amended options on the command line. This allows you to confirm that the change is valid and will result in successful future renewals.</dd> 
<dt>2.</dt> 
<dd>If the dry run is successful, perform a <i>live renewal</i> of the certificate. This will persist the change for future renewals. If the certificate is not yet due to expire, you will need to force a renewal using <b>--force-renewal</b>.</dd>
</dl><p><b>Note:</b></p> <p>Rate limits from the certificate authority may prevent you from performing multiple renewals in a short period of time. It is strongly recommended to perform the second step only once, when you have decided on what options should change.</p><p>As a practical example, if you were using the <b>webroot</b> authenticator and had relocated your website to another directory, you would need to change the <b>--webroot-path</b> to the new directory. Following the above advice:</p> <dl> 
<dt>1.</dt> 
<dd>Perform a <i>dry-run renewal</i> of the individual certificate with the amended options:</dd>
</dl> 
<pre>certbot renew --cert-name example.com --webroot-path /path/to/new/location --dry-run
</pre>
<dl> 
<dt>2.</dt> 
<dd>If the dry-run was successful, make the change permanent by performing a <i>live renewal</i> of the certificate with the amended options, including <b>--force-renewal</b>:</dd>
</dl> 
<pre>certbot renew --cert-name example.com --webroot-path /path/to/new/location --force-renewal
</pre>
<p><b>--cert-name</b> selects the particular certificate to be modified. Without this option, all certificates will be selected.</p>
<p><b>--webroot-path</b> is the option intended to be changed. All other previously selected options will be kept the same and do not need to be included in the command.</p><p>For advanced certificate management tasks, it is also possible to manually modify the certificate's renewal configuration file, but this is discouraged since it can easily break Certbot's ability to renew your certificates. These renewal configuration files are located at <b>/etc/letsencrypt/renewal/CERTNAME.conf</b>. If you choose to modify the renewal configuration file we advise you to make a backup of the file beforehand and test its validity with the <b>certbot renew --dry-run</b> command.</p>
<p><b>Warning:</b></p> <p>Manually modifying files under <b>/etc/letsencrypt/renewal/</b> can damage them if done improperly and we do not recommend doing so.</p><h3>Automated Renewals</h3>
<p>Most Certbot installations come with automatic renewals preconfigured. This is done by means of a scheduled task which runs <b>certbot renew</b> periodically.</p>
<p>If you are unsure whether you need to configure automated renewal:</p> <dl> 
<dt>1.</dt> 
<dd>Review the instructions for your system and installation method at &lt;https://certbot.eff.org/instructions&gt;. They will describe how to set up a scheduled task, if necessary. If no step is listed, your system comes with automated renewal pre-installed, and you should not need to take any additional actions.</dd> 
<dt>2.</dt> 
<dd>On Linux and BSD, you can check to see if your installation method has pre-installed a timer for you. To do so, look for the <b>certbot renew</b> command in either your system's crontab (typically <b>/etc/crontab</b> or <b>/etc/cron.*/*</b>) or systemd timers (<b>systemctl list-timers</b>).</dd> 
<dt>3.</dt> 
<dd>If you're still not sure, you can configure automated renewal manually by following the steps in the next section. Certbot has been carefully engineered to handle the case where both manual automated renewal and pre-installed automated renewal are set up.</dd>
</dl><h3>Setting up automated renewal</h3>
<p>If you think you may need to set up automated renewal, follow these instructions to set up a scheduled task to automatically renew your certificates in the background. If you are unsure whether your system has a pre-installed scheduled task for Certbot, it is safe to follow these instructions to create one.</p>
<p><b>Note:</b></p> <p>If you're using Windows, these instructions are not necessary as Certbot on Windows comes with a scheduled task for automated renewal pre-installed.</p><p>If you are using macOS and installed Certbot using Homebrew, follow the instructions at &lt;https://certbot.eff.org/instructions&gt; to set up automated renewal. The instructions below are not applicable on macOS.</p>
<p>Run the following line, which will add a cron job to <b>/etc/crontab</b>:</p> 
<pre>SLEEPTIME=$(awk 'BEGIN{srand(); print int(rand()*(3600+1))}'); echo &quot;0 0,12 * * * root sleep $SLEEPTIME &amp;&amp; certbot renew -q&quot; | sudo tee -a /etc/crontab &gt; /dev/null
</pre>
<p>If you needed to stop your webserver to run Certbot, you'll want to add <b>pre</b> and <b>post</b> hooks to stop and start your webserver automatically. For example, if your webserver is HAProxy, run the following commands to create the hook files in the appropriate directory:</p> 
<pre>sudo sh -c 'printf &quot;#!/bin/sh\nservice haproxy stop\n&quot; &gt; /etc/letsencrypt/renewal-hooks/pre/haproxy.sh'
sudo sh -c 'printf &quot;#!/bin/sh\nservice haproxy start\n&quot; &gt; /etc/letsencrypt/renewal-hooks/post/haproxy.sh'
sudo chmod 755 /etc/letsencrypt/renewal-hooks/pre/haproxy.sh
sudo chmod 755 /etc/letsencrypt/renewal-hooks/post/haproxy.sh
</pre>
<p>Congratulations, Certbot will now automatically renew your certificates in the background.</p>
<p>If you are interested in learning more about how Certbot renews your certificates, see the Renewing certificates section above.</p> <h3>Where are my certificates?</h3>
<p>All generated keys and issued certificates can be found in <b>/etc/letsencrypt/live/$domain</b>, where <b>$domain</b> is the certificate name (see the note below). Rather than copying, please point your (web) server configuration directly to those files (or create symlinks). During the renewal, <b>/etc/letsencrypt/live</b> is updated with the latest necessary files.</p>
<p><b>Note:</b></p> <p>The certificate name <b>$domain</b> used in the path <b>/etc/letsencrypt/live/$domain</b> follows this convention:</p>
<ul> <li>it is the name given to <b>--cert-name</b>,</li> <li>if <b>--cert-name</b> is not set by the user it is the first domain given to <b>--domains</b>,</li> <li>if the first domain is a wildcard domain (eg. <b>*.example.com</b>) the certificate name will be <b>example.com</b>,</li> <li>if a name collision would occur with a certificate already named <b>example.com</b>, the new certificate name will be constructed using a numerical sequence as <b>example.com-001</b>.</li>
</ul>
<p>For historical reasons, the containing directories are created with permissions of <b>0700</b> meaning that certificates are accessible only to servers that run as the root user. <b>If you will never downgrade</b> <b>to an older version of Certbot</b>, then you can safely fix this using <b>chmod 0755 /etc/letsencrypt/{live,archive}</b>.</p>
<p>For servers that drop root privileges before attempting to read the private key file, you will also need to use <b>chgrp</b> and <b>chmod</b> <b>0640</b> to allow the server to read <b>/etc/letsencrypt/live/$domain/privkey.pem</b>.</p>
<p>The following files are available:</p> <dl> 
<dt><b><b>privkey.pem</b></b></dt> 
<dd>Private key for the certificate. <p><b>Warning:</b></p> </dd>
</dl> <p>This <b>must be kept secret at all times</b>! Never share it with anyone, including Certbot developers. You cannot put it into a safe, however - your server still needs to access this file in order for SSL/TLS to work.</p><p><b>Note:</b></p> <p>As of Certbot version 0.29.0, private keys for new certificate default to <b>0600</b>. Any changes to the group mode or group owner (gid) of this file will be preserved on renewals.</p><p>This is what Apache needs for SSLCertificateKeyFile &lt;https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslcertificatekeyfile&gt;, and Nginx for ssl_certificate_key &lt;https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_certificate_key&gt;.</p>
<dl> 
<dt><b><b>fullchain.pem</b></b></dt> 
<dd>All certificates, <b>including</b> server certificate (aka leaf certificate or end-entity certificate). The server certificate is the first one in this file, followed by any intermediates. <p>This is what Apache &gt;= 2.4.8 needs for SSLCertificateFile &lt;https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslcertificatefile&gt;, and what Nginx needs for ssl_certificate &lt;https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_certificate&gt;.</p> </dd> 
<dt><b><b>cert.pem</b> and <b>chain.pem</b> (less common)</b></dt> 
<dd><b>cert.pem</b> contains the server certificate by itself, and <b>chain.pem</b> contains the additional intermediate certificate or certificates that web browsers will need in order to validate the server certificate. If you provide one of these files to your web server, you <b>must</b> provide both of them, or some browsers will show &quot;This Connection is Untrusted&quot; errors for your site, some of the time &lt;https://whatsmychaincert.com/&gt;. <p>Apache &lt; 2.4.8 needs these for SSLCertificateFile &lt;https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslcertificatefile&gt;. and SSLCertificateChainFile &lt;https://httpd.apache.org/docs/2.4/mod/mod_ssl.html#sslcertificatechainfile&gt;, respectively.</p> <p>If you're using OCSP stapling with Nginx &gt;= 1.3.7, <b>chain.pem</b> should be provided as the ssl_trusted_certificate &lt;https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_trusted_certificate&gt; to validate OCSP responses.</p> </dd>
</dl><p><b>Note:</b></p> <p>All files are PEM-encoded. If you need other format, such as DER or PFX, then you could convert using <b>openssl</b>. You can automate that with <b>--deploy-hook</b> if you're using automatic renewal.</p><h3>Pre and Post Validation Hooks</h3>
<p>Certbot allows for the specification of pre and post validation hooks when run in manual mode. The flags to specify these scripts are <b>--manual-auth-hook</b> and <b>--manual-cleanup-hook</b> respectively and can be used as follows:</p> 
<pre>certbot certonly --manual --manual-auth-hook /path/to/http/authenticator.sh --manual-cleanup-hook /path/to/http/cleanup.sh -d secure.example.com
</pre>
<p>This will run the <b>authenticator.sh</b> script, attempt the validation, and then run the <b>cleanup.sh</b> script. Additionally certbot will pass relevant environment variables to these scripts:</p> <ul> <li><b>CERTBOT_IDENTIFIER</b>: The domain or IP address being authenticated</li> <li><b>CERTBOT_VALIDATION</b>: The validation string</li> <li><b>CERTBOT_TOKEN</b>: Resource name part of the HTTP-01 challenge (HTTP-01 only)</li> <li><b>CERTBOT_REMAINING_CHALLENGES</b>: Number of challenges remaining after the current challenge</li> <li><b>CERTBOT_ALL_IDENTIFIERS</b>: A comma-separated list of all identifiers challenged for the current certificate</li>
</ul><p>Additionally for cleanup:</p> <dl> 
<dt>•</dt> 
<dd><b>CERTBOT_AUTH_OUTPUT</b>: Whatever the auth script wrote to stdout</dd>
</dl><p>Certbot also sets <b>CERTBOT_DOMAIN</b> and <b>CERTBOT_ALL_DOMAINS</b> to the same values as <b>CERTBOT_IDENTIFIER</b> and <b>CERTBOT_ALL_IDENTIFIERS</b> respectively for backwards compatibility, however, the variables names containing &quot;identifier&quot; are preferred since Certbot has added support for obtaining certificates for IP addresses.</p>
<p>Example usage for HTTP-01:</p> 
<pre>certbot certonly --manual --preferred-challenges=http --manual-auth-hook /path/to/http/authenticator.sh --manual-cleanup-hook /path/to/http/cleanup.sh -d secure.example.com
</pre>
<p>/path/to/http/authenticator.sh</p> 
<pre>#!/bin/bash
echo $CERTBOT_VALIDATION &gt; /var/www/htdocs/.well-known/acme-challenge/$CERTBOT_TOKEN
</pre>
<p>/path/to/http/cleanup.sh</p> 
<pre>#!/bin/bash
rm -f /var/www/htdocs/.well-known/acme-challenge/$CERTBOT_TOKEN
</pre>
<p>Example usage for DNS-01 (Cloudflare API v4) (for example purposes only, do not use as-is)</p> 
<pre>certbot certonly --manual --preferred-challenges=dns --manual-auth-hook /path/to/dns/authenticator.sh --manual-cleanup-hook /path/to/dns/cleanup.sh -d secure.example.com
</pre>
<p>/path/to/dns/authenticator.sh</p> 
<pre>#!/bin/bash
# Get your API key from https://www.cloudflare.com/a/account/my-account
API_KEY=&quot;your-api-key&quot;
EMAIL=&quot;your.email@example.com&quot;
# Strip only the top domain to get the zone id
DOMAIN=$(expr match &quot;$CERTBOT_IDENTIFIER&quot; '.*\.\(.*\..*\)')
# Get the Cloudflare zone id
ZONE_EXTRA_PARAMS=&quot;status=active&amp;page=1&amp;per_page=20&amp;order=status&amp;direction=desc&amp;match=all&quot;
ZONE_ID=$(curl -s -X GET &quot;https://api.cloudflare.com/client/v4/zones?name=$DOMAIN&amp;$ZONE_EXTRA_PARAMS&quot; \
     -H     &quot;X-Auth-Email: $EMAIL&quot; \
     -H     &quot;X-Auth-Key: $API_KEY&quot; \
     -H     &quot;Content-Type: application/json&quot; | python -c &quot;import sys,json;print(json.load(sys.stdin)['result'][0]['id'])&quot;)
# Create TXT record
CREATE_DOMAIN=&quot;_acme-challenge.$CERTBOT_IDENTIFIER&quot;
RECORD_ID=$(curl -s -X POST &quot;https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records&quot; \
     -H     &quot;X-Auth-Email: $EMAIL&quot; \
     -H     &quot;X-Auth-Key: $API_KEY&quot; \
     -H     &quot;Content-Type: application/json&quot; \
     --data '{&quot;type&quot;:&quot;TXT&quot;,&quot;name&quot;:&quot;'&quot;$CREATE_DOMAIN&quot;'&quot;,&quot;content&quot;:&quot;'&quot;$CERTBOT_VALIDATION&quot;'&quot;,&quot;ttl&quot;:120}' \
             | python -c &quot;import sys,json;print(json.load(sys.stdin)['result']['id'])&quot;)
# Save info for cleanup
if [ ! -d /tmp/CERTBOT_$CERTBOT_IDENTIFIER ];then
        mkdir -m 0700 /tmp/CERTBOT_$CERTBOT_IDENTIFIER
fi
echo $ZONE_ID &gt; /tmp/CERTBOT_$CERTBOT_IDENTIFIER/ZONE_ID
echo $RECORD_ID &gt; /tmp/CERTBOT_$CERTBOT_IDENTIFIER/RECORD_ID
# Sleep to make sure the change has time to propagate over to DNS
sleep 25
</pre>
<p>/path/to/dns/cleanup.sh</p> 
<pre>#!/bin/bash
# Get your API key from https://www.cloudflare.com/a/account/my-account
API_KEY=&quot;your-api-key&quot;
EMAIL=&quot;your.email@example.com&quot;
if [ -f /tmp/CERTBOT_$CERTBOT_IDENTIFIER/ZONE_ID ]; then
        ZONE_ID=$(cat /tmp/CERTBOT_$CERTBOT_IDENTIFIER/ZONE_ID)
        rm -f /tmp/CERTBOT_$CERTBOT_IDENTIFIER/ZONE_ID
fi
if [ -f /tmp/CERTBOT_$CERTBOT_IDENTIFIER/RECORD_ID ]; then
        RECORD_ID=$(cat /tmp/CERTBOT_$CERTBOT_IDENTIFIER/RECORD_ID)
        rm -f /tmp/CERTBOT_$CERTBOT_IDENTIFIER/RECORD_ID
fi
# Remove the challenge TXT record from the zone
if [ -n &quot;${ZONE_ID}&quot; ]; then
    if [ -n &quot;${RECORD_ID}&quot; ]; then
        curl -s -X DELETE &quot;https://api.cloudflare.com/client/v4/zones/$ZONE_ID/dns_records/$RECORD_ID&quot; \
                -H &quot;X-Auth-Email: $EMAIL&quot; \
                -H &quot;X-Auth-Key: $API_KEY&quot; \
                -H &quot;Content-Type: application/json&quot;
    fi
fi
</pre>
<h3>Changing the ACME Server</h3>
<p>By default, Certbot uses Let's Encrypt's production server at &lt;https://acme-v02.api.letsencrypt.org/directory&gt;. You can tell Certbot to use a different CA by providing <b>--server</b> on the command line or in a configuration file with the URL of the server's ACME directory. For example, if you would like to use Let's Encrypt's staging server, you would add <b>--server</b> <b>https://acme-staging-v02.api.letsencrypt.org/directory</b> to the command line.</p>
<p><b>Note:</b></p> <p><b>--dry-run</b> uses the Let's Encrypt staging server, unless <b>--server</b> is specified on the CLI or in the cli.ini configuration file. Take caution when using <b>--dry-run</b> with a custom server, as it may cause real certificates to be issued and discarded.</p><p>If Certbot does not trust the SSL certificate used by the ACME server, you can use the REQUESTS_CA_BUNDLE &lt;https://requests.readthedocs.io/en/latest/user/advanced/#ssl-cert-verification&gt; environment variable to override the root certificates trusted by Certbot. Certbot uses the <b>requests</b> library, which does not use the operating system trusted root store. Make sure that <b>REQUESTS_CA_BUNDLE</b> is set globally in the environment and not only on the CLI, or scheduled renewal will not succeed.</p> <h3>Lock Files</h3>
<p>When processing a validation Certbot writes a number of lock files on your system to prevent multiple instances from overwriting each other's changes. This means that by default two instances of Certbot will not be able to run in parallel.</p>
<p>Since the directories used by Certbot are configurable, Certbot will write a lock file for all of the directories it uses. This include Certbot's <b>--work-dir</b>, <b>--logs-dir</b>, and <b>--config-dir</b>. By default these are <b>/var/lib/letsencrypt</b>, <b>/var/log/letsencrypt</b>, and <b>/etc/letsencrypt</b> respectively. Additionally if you are using Certbot with Apache or nginx it will lock the configuration folder for that program, which are typically also in the <b>/etc</b> directory.</p>
<p>Note that these lock files will only prevent other instances of Certbot from using those directories, not other processes. If you'd like to run multiple instances of Certbot simultaneously you should specify different directories as the <b>--work-dir</b>, <b>--logs-dir</b>, and <b>--config-dir</b> for each instance of Certbot that you would like to run.</p> <h3>Configuration file</h3>
<p>Certbot accepts a global configuration file that applies its options to all invocations of Certbot. Certificate-specific configuration choices are stored in the <b>.conf</b> files that can be found in <b>/etc/letsencrypt/renewal</b>. See Modifying the Renewal Configuration of Existing Certificates for more information about modifying certificate-specific options. Note that it is not recommended to modify these certificate-specific renewal configuration files manually.</p>
<p>By default no cli.ini file is created (though it may exist already if you installed Certbot via a package manager, for instance). After creating one it is possible to specify the location of this configuration file with <b>certbot --config cli.ini</b> (or shorter <b>-c cli.ini</b>). An example configuration file is shown below:</p> 
<pre># This is an example of the kind of things you can do in a configuration file.
# All flags used by the client can be configured here. Run Certbot with
# &quot;--help&quot; to learn more about the available options.
#
# Note that these options apply automatically to all use of Certbot for
# obtaining or renewing certificates, so options specific to a single
# certificate on a system with several certificates should not be placed
# here.
# Use ECC for the private key
key-type = ecdsa
elliptic-curve = secp384r1
# Use a 4096 bit RSA key instead of 2048
rsa-key-size = 4096
# Uncomment and update to register with the specified e-mail address
# email = foo@example.com
# Uncomment to use the standalone authenticator on port 80
# authenticator = standalone
# Uncomment to use the webroot authenticator. Replace webroot-path with the
# path to the public_html / webroot folder being served by your web server.
# authenticator = webroot
# webroot-path = /usr/share/nginx/html
# Uncomment to automatically agree to the terms of service of the ACME server
# agree-tos = true
# An example of using an alternate ACME server that uses EAB credentials
# server = https://acme.sectigo.com/v2/InCommonRSAOV 
# eab-kid = somestringofstuffwithoutquotes
# eab-hmac-key = yaddayaddahexhexnotquoted
</pre>
<p>By default, the following locations are searched:</p> <ul> <li><b>/etc/letsencrypt/cli.ini</b></li> <li><b>$XDG_CONFIG_HOME/letsencrypt/cli.ini</b> (or <b>~/.config/letsencrypt/cli.ini</b> if <b>$XDG_CONFIG_HOME</b> is not set).</li>
</ul><p>Since this configuration file applies to all invocations of certbot it is incorrect to list domains in it. Listing domains in cli.ini may prevent renewal from working. Additionally due to how arguments in cli.ini are parsed, options which wish to not be set should not be listed. Options set to false will instead be read as being set to true by older versions of Certbot, since they have been listed in the config file.</p> <h3>Log Rotation</h3>
<p>By default certbot stores status logs in <b>/var/log/letsencrypt</b>. By default certbot will begin rotating logs once there are 1000 logs in the log directory. Meaning that once 1000 files are in <b>/var/log/letsencrypt</b> Certbot will delete the oldest one to make room for new logs. The number of subsequent logs can be changed by passing the desired number to the command line flag <b>--max-log-backups</b>. Setting this flag to 0 disables log rotation entirely, causing certbot to always append to the same log file.</p>
<p><b>Note:</b></p> <p>Some distributions, including Debian and Ubuntu, disable certbot's internal log rotation in favor of a more traditional logrotate script. If you are using a distribution's packages and want to alter the log rotation, check <b>/etc/logrotate.d/</b> for a certbot rotation script.</p><h3>Certbot command-line options</h3>
<p>Certbot supports a lot of command line options. Here's the full list, from <b>certbot --help all</b>:</p> 
<pre>usage: 
  certbot [SUBCOMMAND] [options] [-d DOMAIN] [-d DOMAIN] ...
Certbot can obtain and install HTTPS/TLS/SSL certificates.  By default,
it will attempt to use a webserver both for obtaining and installing the
certificate. The most common SUBCOMMANDS and flags are:
obtain, install, and renew certificates:
    (default) run   Obtain &amp; install a certificate in your current webserver
    certonly        Obtain or renew a certificate, but do not install it
    renew           Renew all previously obtained certificates that are near expiry
    enhance         Add security enhancements to your existing configuration
   -d DOMAINS       Comma-separated list of domains to obtain a certificate for
  --apache          Use the Apache plugin for authentication &amp; installation
  --standalone      Run a standalone webserver for authentication
  --nginx           Use the Nginx plugin for authentication &amp; installation
  --webroot         Place files in a server's webroot folder for authentication
  --manual          Obtain certificates interactively, or using shell script hooks
   -n               Run non-interactively
  --test-cert       Obtain a test certificate from a staging server
  --dry-run         Test &quot;renew&quot; or &quot;certonly&quot; without saving any certificates to disk
manage certificates:
    certificates    Display information about certificates you have from Certbot
    revoke          Revoke a certificate (supply --cert-name or --cert-path)
    delete          Delete a certificate (supply --cert-name)
    reconfigure     Update a certificate's configuration (supply --cert-name)
manage your account:
    register        Create an ACME account
    unregister      Deactivate an ACME account
    update_account  Update an ACME account
    show_account    Display account details
  --agree-tos       Agree to the ACME server's Subscriber Agreement
   -m EMAIL         Email address for important account notifications
options:
  -h, --help            show this help message and exit
  -c, --config CONFIG_FILE
                        path to config file (default: /etc/letsencrypt/cli.ini
                        and ~/.config/letsencrypt/cli.ini)
  -v, --verbose         This flag can be used multiple times to incrementally
                        increase the verbosity of output, e.g. -vvv. (default:
                        0)
  --max-log-backups MAX_LOG_BACKUPS
                        Specifies the maximum number of backup logs that
                        should be kept by Certbot's built in log rotation.
                        Setting this flag to 0 disables log rotation entirely,
                        causing Certbot to always append to the same log file.
                        (default: 1000)
  -n, --non-interactive, --noninteractive
                        Run without ever asking for user input. This may
                        require additional command line flags; the client will
                        try to explain which ones are required if it finds one
                        missing (default: False)
  --force-interactive   Force Certbot to be interactive even if it detects
                        it's not being run in a terminal. This flag cannot be
                        used with the renew subcommand. (default: False)
  -d, --domains, --domain DOMAIN
                        Domain names to include. For multiple domains you can
                        use multiple -d flags or enter a comma separated list
                        of domains as a parameter. All domains will be
                        included as Subject Alternative Names on the
                        certificate. The first domain will be used as the
                        certificate name, unless otherwise specified or if you
                        already have a certificate with the same name. In the
                        case of a name conflict, a number like -0001 will be
                        appended to the certificate name. (default: Ask)
  --ip-address IP_ADDRESSES
                        IP addresses to include. For multiple IP addresses you
                        can use multiple --ip-address flags. All IP addresses
                        will be included as Subject Alternative Names on the
                        certificate. (default: [])
  --eab-kid EAB_KID     Key Identifier for External Account Binding (default:
                        None)
  --eab-hmac-key EAB_HMAC_KEY
                        HMAC key for External Account Binding (default: None)
  --eab-hmac-alg EAB_HMAC_ALG
                        HMAC algorithm for External Account Binding (default:
                        HS256)
  --cert-name CERTNAME  Certificate name to apply. This name is used by
                        Certbot for housekeeping and in file paths; it doesn't
                        affect the content of the certificate itself.
                        Certificate name cannot contain filepath separators
                        (i.e. '/' or '\', depending on the platform). To see
                        certificate names, run 'certbot certificates'. When
                        creating a new certificate, specifies the new
                        certificate's name. (default: the first provided
                        domain or the name of an existing certificate on your
                        system for the same domains)
  --dry-run             Perform a test run against the Let's Encrypt staging
                        server, obtaining test (invalid) certificates but not
                        saving them to disk. This can only be used with the
                        'certonly' and 'renew' subcommands. It may trigger
                        webserver reloads to temporarily modify &amp; roll back
                        configuration files. --pre-hook and --post-hook
                        commands run by default. --deploy-hook commands do not
                        run, unless enabled by --run-deploy-hooks. The test
                        server may be overridden with --server. (default:
                        False)
  --debug-challenges    After setting up challenges, wait for user input
                        before submitting to CA. When used in combination with
                        the `-v` option, the challenge URLs or FQDNs and their
                        expected return values are shown. (default: False)
  --required-profile REQUIRED_PROFILE
                        Request the given profile name from the ACME server.
                        If the ACME server returns an error, issuance (or
                        renewal) will fail. For long-term reliability, setting
                        preferred_profile instead may be preferable because it
                        allows fallback to a default. Use this setting when
                        renewal failure is preferable to fallback. (default:
                        None)
  --preferred-profile PREFERRED_PROFILE
                        Request the given profile name from the ACME server,
                        or fallback to default. If the given profile name
                        exists in the ACME directory, use it to request a a
                        certificate. Otherwise, fall back to requesting a
                        certificate without a profile (which means the CA will
                        use its default profile). This allows renewals to
                        succeed even if the CA deprecates and removes a given
                        profile. (default: None)
  --preferred-chain PREFERRED_CHAIN
                        Set the preferred certificate chain. If the CA offers
                        multiple certificate chains, prefer the chain whose
                        topmost certificate was issued from this Subject
                        Common Name. If no match, the default offered chain
                        will be used. (default: None)
  --preferred-challenges PREF_CHALLS
                        A sorted, comma delimited list of the preferred
                        challenge to use during authorization with the most
                        preferred challenge listed first (Eg, &quot;dns&quot; or
                        &quot;http,dns&quot;). Not all plugins support all challenges.
                        See https://certbot.eff.org/docs/using.html#plugins
                        for details. ACME Challenges are versioned, but if you
                        pick &quot;http&quot; rather than &quot;http-01&quot;, Certbot will select
                        the latest version automatically. (default: [])
  --issuance-timeout ISSUANCE_TIMEOUT
                        This option specifies how long (in seconds) Certbot
                        will wait for the server to issue a certificate.
                        (default: 90)
  --user-agent USER_AGENT
                        Set a custom user agent string for the client. User
                        agent strings allow the CA to collect high level
                        statistics about success rates by OS, plugin and use
                        case, and to know when to deprecate support for past
                        Python versions and flags. If you wish to hide this
                        information from the Let's Encrypt server, set this to
                        &quot;&quot;. (default: CertbotACMEClient/5.5.0 (certbot;
                        OS_NAME OS_VERSION) Authenticator/XXX Installer/YYY
                        (SUBCOMMAND; flags: FLAGS) Py/major.minor.patchlevel).
                        The flags encoded in the user agent are: --duplicate,
                        --force-renew, --allow-subset-of-names, -n, and
                        whether any hooks are set.
  --user-agent-comment USER_AGENT_COMMENT
                        Add a comment to the default user agent string. May be
                        used when repackaging Certbot or calling it from
                        another tool to allow additional statistical data to
                        be collected. Ignored if --user-agent is set.
                        (Example: Foo-Wrapper/1.0) (default: None)
automation:
  Flags for automating execution &amp; other tweaks
  --keep-until-expiring, --keep, --reinstall
                        If the requested certificate matches an existing
                        certificate, always keep the existing one until it is
                        due for renewal (for the 'run' subcommand this means
                        reinstall the existing certificate). (default: Ask)
  --expand              If an existing certificate is a strict subset of the
                        requested names, always expand and replace it with the
                        additional names. (default: Ask)
  --version             show program's version number and exit
  --force-renewal, --renew-by-default
                        If a certificate already exists for the requested
                        domains, renew it now, regardless of whether it is
                        near expiry. (Often --keep-until-expiring is more
                        appropriate). Also implies --expand. (default: False)
  --renew-with-new-domains
                        If a certificate already exists for the requested
                        certificate name but does not match the requested
                        domains, renew it now, regardless of whether it is
                        near expiry. (default: False)
  --reuse-key           When renewing, use the same private key as the
                        existing certificate. (default: False)
  --no-reuse-key        When renewing, do not use the same private key as the
                        existing certificate. Not reusing private keys is the
                        default behavior of Certbot. This option may be used
                        to unset --reuse-key on an existing certificate.
                        (default: False)
  --new-key             When renewing or replacing a certificate, generate a
                        new private key, even if --reuse-key is set on the
                        existing certificate. Combining --new-key and --reuse-
                        key will result in the private key being replaced and
                        then reused in future renewals. (default: False)
  --allow-subset-of-names
                        When performing domain validation, do not consider it
                        a failure if authorizations can not be obtained for a
                        strict subset of the requested domains. This may be
                        useful for allowing renewals for multiple domains to
                        succeed even if some domains no longer point at this
                        system. This option cannot be used with --csr.
                        (default: False)
  --agree-tos           Agree to the ACME Subscriber Agreement (default: Ask)
  --duplicate           Allow making a certificate lineage that duplicates an
                        existing one (both can be renewed in parallel)
                        (default: False)
  -q, --quiet           Silence all output except errors. Useful for
                        automation via cron. Implies --non-interactive.
                        (default: False)
security:
  Security parameters &amp; server settings
  --rsa-key-size N      Size of the RSA key. (default: 2048)
  --key-type {rsa,ecdsa}
                        Type of generated private key. Only *ONE* per
                        invocation can be provided at this time. (default:
                        ecdsa)
  --elliptic-curve N    The SECG elliptic curve name to use. Please see RFC
                        8446 for supported values. (default: secp256r1)
  --must-staple         Adds the OCSP Must-Staple extension to the
                        certificate. Autoconfigures OCSP Stapling for
                        supported setups (Apache version &gt;= 2.3.3 ). (default:
                        False)
  --redirect            Automatically redirect all HTTP traffic to HTTPS for
                        the newly authenticated vhost. (default: redirect
                        enabled for install and run, disabled for enhance)
  --no-redirect         Do not automatically redirect all HTTP traffic to
                        HTTPS for the newly authenticated vhost. (default:
                        redirect enabled for install and run, disabled for
                        enhance)
  --hsts                Add the Strict-Transport-Security header to every HTTP
                        response. Forcing browser to always use SSL for the
                        domain. Defends against SSL Stripping. (default:
                        False)
  --uir                 Add the &quot;Content-Security-Policy: upgrade-insecure-
                        requests&quot; header to every HTTP response. Forcing the
                        browser to use https:// for every http:// resource.
                        (default: False)
  --staple-ocsp         Enables OCSP Stapling. A valid OCSP response is
                        stapled to the certificate that the server offers
                        during TLS. (default: False)
  --strict-permissions  Require that all configuration files are owned by the
                        current user; only needed if your config is somewhere
                        unsafe like /tmp/ (default: False)
  --auto-hsts           Gradually increasing max-age value for HTTP Strict
                        Transport Security security header (default: False)
testing:
  The following flags are meant for testing and integration purposes only.
  --run-deploy-hooks    When performing a test run using `--dry-run` or
                        `reconfigure`, run any applicable deploy hooks. This
                        includes hooks set on the command line, saved in the
                        certificate's renewal configuration file, or present
                        in the renewal-hooks directory. To exclude directory
                        hooks, use --no-directory-hooks. The hook(s) will only
                        be run if the dry run succeeds, and will use the
                        current active certificate, not the temporary test
                        certificate acquired during the dry run. This flag is
                        recommended when modifying the deploy hook using
                        `reconfigure`. (default: False)
  --test-cert, --staging
                        Use the Let's Encrypt staging server to obtain or
                        revoke test (invalid) certificates; equivalent to
                        --server https://acme-
                        staging-v02.api.letsencrypt.org/directory (default:
                        False)
  --debug               Show tracebacks in case of errors (default: False)
  --no-verify-ssl       Disable verification of the ACME server's certificate.
                        The root certificates trusted by Certbot can be
                        overridden by setting the REQUESTS_CA_BUNDLE
                        environment variable. (default: False)
  --http-01-port HTTP01_PORT
                        Port used in the http-01 challenge. This only affects
                        the port Certbot listens on. A conforming ACME server
                        will still attempt to connect on port 80. (default:
                        80)
  --http-01-address HTTP01_ADDRESS
                        The address the server listens to during http-01
                        challenge. (default: )
  --https-port HTTPS_PORT
                        Port used to serve HTTPS. This affects which port
                        Nginx will listen on after a LE certificate is
                        installed. (default: 443)
  --break-my-certs      Be willing to replace or renew valid certificates with
                        invalid (testing/staging) certificates (default:
                        False)
paths:
  Flags for changing execution paths &amp; servers
  --cert-path CERT_PATH
                        Path to where certificate is saved (with certonly
                        --csr), installed from, or revoked (default: None)
  --key-path KEY_PATH   Path to private key for certificate installation or
                        revocation (if account key is missing) (default: None)
  --fullchain-path FULLCHAIN_PATH
                        Accompanying path to a full certificate chain
                        (certificate plus chain). (default: None)
  --chain-path CHAIN_PATH
                        Accompanying path to a certificate chain. (default:
                        None)
  --config-dir CONFIG_DIR
                        Configuration directory. (default: /etc/letsencrypt)
  --work-dir WORK_DIR   Working directory. (default: /var/lib/letsencrypt)
  --logs-dir LOGS_DIR   Logs directory. (default: /var/log/letsencrypt)
  --server SERVER       ACME Directory Resource URI. (default:
                        https://acme-v02.api.letsencrypt.org/directory)
manage:
  Various subcommands and flags are available for managing your
  certificates:
  certificates          List certificates managed by Certbot
  delete                Clean up all files related to a certificate
  renew                 Renew all certificates (or one specified with --cert-
                        name)
  revoke                Revoke a certificate specified with --cert-path or
                        --cert-name
  reconfigure           Update renewal configuration for a certificate
                        specified by --cert-name
run:
  Options for obtaining &amp; installing certificates
certonly:
  Options for modifying how a certificate is obtained
  --deploy-hook DEPLOY_HOOK
                        Command to be run in a shell once for each
                        successfully issued certificate, including on
                        subsequent renewals. Unless --disable-hook-validation
                        is used, the command’s first word must be the absolute
                        pathname of an executable or one found via the PATH
                        environment variable. For this command, the shell
                        variable $RENEWED_LINEAGE will point to the config
                        live subdirectory (for example,
                        &quot;/etc/letsencrypt/live/example.com&quot;) containing the
                        new certificates and keys; the shell variable
                        $RENEWED_DOMAINS will contain a space-delimited list
                        of renewed certificate domains (for example,
                        &quot;example.com www.example.com&quot;) (default: None)
  --csr CSR             Path to a Certificate Signing Request (CSR) in DER or
                        PEM format. Currently --csr only works with the
                        'certonly' subcommand. (default: None)
renew:
  The 'renew' subcommand will attempt to renew any certificates previously
  obtained if they are close to expiry, and print a summary of the results.
  By default, 'renew' will reuse the plugins and options used to obtain or
  most recently renew each certificate. You can test whether future renewals
  will succeed with `--dry-run`. Individual certificates can be renewed with
  the `--cert-name` option. Hooks are available to run commands before and
  after renewal; see https://certbot.eff.org/docs/using.html#renewal for
  more information on these.
  --pre-hook PRE_HOOK   Command to be run in a shell before obtaining any
                        certificates. Unless --disable-hook-validation is
                        used, the command’s first word must be the absolute
                        pathname of an executable or one found via the PATH
                        environment variable. Intended primarily for renewal,
                        where it can be used to temporarily shut down a
                        webserver that might conflict with the standalone
                        plugin. This will only be called if a certificate is
                        actually to be obtained/renewed. When renewing several
                        certificates that have identical pre-hooks, only the
                        first will be executed. (default: None)
  --post-hook POST_HOOK
                        Command to be run in a shell after attempting to
                        obtain/renew certificates. Unless --disable-hook-
                        validation is used, the command’s first word must be
                        the absolute pathname of an executable or one found
                        via the PATH environment variable. Can be used to
                        deploy renewed certificates, or to restart any servers
                        that were stopped by --pre-hook. This is only run if
                        an attempt was made to obtain/renew a certificate. If
                        multiple renewed certificates have identical post-
                        hooks, only one will be run. (default: None)
  --disable-hook-validation
                        Ordinarily the commands specified for --pre-
                        hook/--post-hook/--deploy-hook will be checked for
                        validity, to see if the programs being run are in the
                        $PATH, so that mistakes can be caught early, even when
                        the hooks aren't being run just yet. The validation is
                        rather simplistic and fails if you use more advanced
                        shell constructs, so you can use this switch to
                        disable it. (default: False)
  --no-directory-hooks  Disable running executables found in Certbot's hook
                        directories. (default: False)
  --disable-renew-updates
                        Disable automatic updates to your server configuration
                        that would otherwise be done by the selected installer
                        plugin, and triggered when the user executes &quot;certbot
                        renew&quot;, regardless of if the certificate is renewed.
                        This setting does not apply to important TLS
                        configuration updates. (default: False)
  --no-autorenew        Disable auto renewal of certificates. (default: False)
certificates:
  List certificates managed by Certbot
delete:
  Options for deleting a certificate
revoke:
  Options for revocation of certificates
  --reason {unspecified,keycompromise,affiliationchanged,superseded,cessationofoperation}
                        Specify reason for revoking certificate. (default:
                        unspecified)
  --delete-after-revoke
                        Delete certificates after revoking them, along with
                        all previous and later versions of those certificates.
                        (default: Ask)
  --no-delete-after-revoke
                        Do not delete certificates after revoking them. This
                        option should be used with caution because the 'renew'
                        subcommand will attempt to renew undeleted revoked
                        certificates. (default: Ask)
register:
  Options for account registration
  -m, --email EMAIL     Email used for registration and recovery contact. Use
                        comma to register multiple emails, ex:
                        u1@example.com,u2@example.com. (default: Ask).
  --eff-email           Share your e-mail address with EFF (default: Ask)
  --no-eff-email        Don't share your e-mail address with EFF (default:
                        Ask)
update_account:
  Options for account modification
unregister:
  Options for account deactivation.
  --account ACCOUNT_ID  Account ID to use (default: None)
install:
  Options for modifying how a certificate is deployed
rollback:
  Options for rolling back server configuration changes
  --checkpoints N       Revert configuration N number of checkpoints.
                        (default: 1)
plugins:
  Options for the &quot;plugins&quot; subcommand
  --init                Initialize plugins. (default: False)
  --prepare             Initialize and prepare plugins. (default: False)
  --authenticators      Limit to authenticator plugins only. (default: None)
  --installers          Limit to installer plugins only. (default: None)
enhance:
  Helps to harden the TLS configuration by adding security enhancements to
  already existing configuration.
show_account:
  Options useful for the &quot;show_account&quot; subcommand:
reconfigure:
  Common options that may be updated with the &quot;reconfigure&quot; subcommand:
plugins:
  Plugin Selection: Certbot client supports an extensible plugins
  architecture. See 'certbot plugins' for a list of all installed plugins
  and their names. You can force a particular plugin by setting options
  provided below. Running --help &lt;plugin_name&gt; will list flags specific to
  that plugin.
  --configurator CONFIGURATOR
                        Name of the plugin that is both an authenticator and
                        an installer. Should not be used together with
                        --authenticator or --installer. (default: Ask)
  -a, --authenticator AUTHENTICATOR
                        Authenticator plugin name. (default: None)
  -i, --installer INSTALLER
                        Installer plugin name (also used to find domains).
                        (default: None)
  --apache              Obtain and install certificates using Apache (default:
                        False)
  --nginx               Obtain and install certificates using Nginx (default:
                        False)
  --standalone          Obtain certificates using a &quot;standalone&quot; webserver.
                        (default: False)
  --manual              Provide laborious manual instructions for obtaining a
                        certificate (default: False)
  --webroot             Obtain certificates by placing files in a webroot
                        directory. (default: False)
  --dns-cloudflare      Obtain certificates using a DNS TXT record (if you are
                        using Cloudflare for DNS). (default: False)
  --dns-digitalocean    Obtain certificates using a DNS TXT record (if you are
                        using DigitalOcean for DNS). (default: False)
  --dns-dnsimple        Obtain certificates using a DNS TXT record (if you are
                        using DNSimple for DNS). (default: False)
  --dns-dnsmadeeasy     Obtain certificates using a DNS TXT record (if you are
                        using DNS Made Easy for DNS). (default: False)
  --dns-gehirn          Obtain certificates using a DNS TXT record (if you are
                        using Gehirn Infrastructure Service for DNS).
                        (default: False)
  --dns-google          Obtain certificates using a DNS TXT record (if you are
                        using Google Cloud DNS). (default: False)
  --dns-linode          Obtain certificates using a DNS TXT record (if you are
                        using Linode for DNS). (default: False)
  --dns-luadns          Obtain certificates using a DNS TXT record (if you are
                        using LuaDNS for DNS). (default: False)
  --dns-nsone           Obtain certificates using a DNS TXT record (if you are
                        using NS1 for DNS). (default: False)
  --dns-ovh             Obtain certificates using a DNS TXT record (if you are
                        using OVH for DNS). (default: False)
  --dns-rfc2136         Obtain certificates using a DNS TXT record (if you are
                        using BIND for DNS). (default: False)
  --dns-route53         Obtain certificates using a DNS TXT record (if you are
                        using Route53 for DNS). (default: False)
  --dns-sakuracloud     Obtain certificates using a DNS TXT record (if you are
                        using Sakura Cloud for DNS). (default: False)
apache:
  Apache Web Server plugin (Please note that the default values of the
  Apache plugin options change depending on the operating system Certbot is
  run on.)
  --apache-enmod APACHE_ENMOD
                        Path to the Apache 'a2enmod' binary (default: None)
  --apache-dismod APACHE_DISMOD
                        Path to the Apache 'a2dismod' binary (default: None)
  --apache-le-vhost-ext APACHE_LE_VHOST_EXT
                        SSL vhost configuration extension (default: -le-
                        ssl.conf)
  --apache-server-root APACHE_SERVER_ROOT
                        Apache server root directory (default: /etc/apache2)
  --apache-vhost-root APACHE_VHOST_ROOT
                        Apache server VirtualHost configuration root (default:
                        None)
  --apache-logs-root APACHE_LOGS_ROOT
                        Apache server logs directory (default:
                        /var/log/apache2)
  --apache-challenge-location APACHE_CHALLENGE_LOCATION
                        Directory path for challenge configuration (default:
                        /etc/apache2)
  --apache-handle-modules APACHE_HANDLE_MODULES
                        Let installer handle enabling required modules for you
                        (Only Ubuntu/Debian currently) (default: False)
  --apache-handle-sites APACHE_HANDLE_SITES
                        Let installer handle enabling sites for you (Only
                        Ubuntu/Debian currently) (default: False)
  --apache-ctl APACHE_CTL
                        Full path to Apache control script (default:
                        apache2ctl)
  --apache-bin APACHE_BIN
                        Full path to apache2/httpd binary (default: None)
dns-cloudflare:
  Obtain certificates using a DNS TXT record (if you are using Cloudflare
  for DNS).
  --dns-cloudflare-propagation-seconds DNS_CLOUDFLARE_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 10)
  --dns-cloudflare-credentials DNS_CLOUDFLARE_CREDENTIALS
                        Cloudflare credentials INI file. (default: None)
dns-digitalocean:
  Obtain certificates using a DNS TXT record (if you are using DigitalOcean
  for DNS).
  --dns-digitalocean-propagation-seconds DNS_DIGITALOCEAN_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 10)
  --dns-digitalocean-credentials DNS_DIGITALOCEAN_CREDENTIALS
                        DigitalOcean credentials INI file. (default: None)
dns-dnsimple:
  Obtain certificates using a DNS TXT record (if you are using DNSimple for
  DNS).
  --dns-dnsimple-propagation-seconds DNS_DNSIMPLE_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 30)
  --dns-dnsimple-credentials DNS_DNSIMPLE_CREDENTIALS
                        DNSimple credentials INI file. (default: None)
dns-dnsmadeeasy:
  Obtain certificates using a DNS TXT record (if you are using DNS Made Easy
  for DNS).
  --dns-dnsmadeeasy-propagation-seconds DNS_DNSMADEEASY_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 60)
  --dns-dnsmadeeasy-credentials DNS_DNSMADEEASY_CREDENTIALS
                        DNS Made Easy credentials INI file. (default: None)
dns-gehirn:
  Obtain certificates using a DNS TXT record (if you are using Gehirn
  Infrastructure Service for DNS).
  --dns-gehirn-propagation-seconds DNS_GEHIRN_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 30)
  --dns-gehirn-credentials DNS_GEHIRN_CREDENTIALS
                        Gehirn Infrastructure Service credentials file.
                        (default: None)
dns-google:
  Obtain certificates using a DNS TXT record (if you are using Google Cloud
  DNS for DNS).
  --dns-google-propagation-seconds DNS_GOOGLE_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 60)
  --dns-google-credentials DNS_GOOGLE_CREDENTIALS
                        Path to Google Cloud DNS service account JSON file to
                        use instead of relying on Application Default
                        Credentials (ADC). (See https://cloud.google.com/docs/
                        authentication/application-default-credentials for
                        information about ADC, https://developers.google.com/i
                        dentity/protocols/OAuth2ServiceAccount#creatinganaccou
                        nt for information about creating a service account,
                        and https://cloud.google.com/dns/access-
                        control#permissions_and_roles for information about
                        the permissions required to modify Cloud DNS records.)
                        (default: None)
  --dns-google-project DNS_GOOGLE_PROJECT
                        The ID of the Google Cloud project that the Google
                        Cloud DNS managed zone(s) reside in. This will be
                        determined automatically if not specified. (default:
                        None)
dns-linode:
  Obtain certificates using a DNS TXT record (if you are using Linode for
  DNS).
  --dns-linode-propagation-seconds DNS_LINODE_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 120)
  --dns-linode-credentials DNS_LINODE_CREDENTIALS
                        Linode credentials INI file. (default: None)
dns-luadns:
  Obtain certificates using a DNS TXT record (if you are using LuaDNS for
  DNS).
  --dns-luadns-propagation-seconds DNS_LUADNS_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 30)
  --dns-luadns-credentials DNS_LUADNS_CREDENTIALS
                        LuaDNS credentials INI file. (default: None)
dns-nsone:
  Obtain certificates using a DNS TXT record (if you are using NS1 for DNS).
  --dns-nsone-propagation-seconds DNS_NSONE_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 30)
  --dns-nsone-credentials DNS_NSONE_CREDENTIALS
                        NS1 credentials file. (default: None)
dns-ovh:
  Obtain certificates using a DNS TXT record (if you are using OVH for DNS).
  --dns-ovh-propagation-seconds DNS_OVH_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 120)
  --dns-ovh-credentials DNS_OVH_CREDENTIALS
                        OVH credentials INI file. (default: None)
dns-rfc2136:
  Obtain certificates using a DNS TXT record (if you are using BIND for
  DNS).
  --dns-rfc2136-propagation-seconds DNS_RFC2136_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 60)
  --dns-rfc2136-credentials DNS_RFC2136_CREDENTIALS
                        RFC 2136 credentials INI file. (default: None)
dns-route53:
  Obtain certificates using a DNS TXT record (if you are using AWS Route53
  for DNS).
dns-sakuracloud:
  Obtain certificates using a DNS TXT record (if you are using Sakura Cloud
  for DNS).
  --dns-sakuracloud-propagation-seconds DNS_SAKURACLOUD_PROPAGATION_SECONDS
                        The number of seconds to wait for DNS to propagate
                        before asking the ACME server to verify the DNS
                        record. (default: 90)
  --dns-sakuracloud-credentials DNS_SAKURACLOUD_CREDENTIALS
                        Sakura Cloud credentials file. (default: None)
manual:
  Authenticate through manual configuration or custom shell scripts. When
  using shell scripts, an authenticator script must be provided. The
  environment variables available to this script depend on the type of
  challenge. $CERTBOT_IDENTIFIER will always contain the domain or IP
  address being authenticated. For HTTP-01 and DNS-01, $CERTBOT_VALIDATION
  is the validation string, and $CERTBOT_TOKEN is the filename of the
  resource requested when performing an HTTP-01 challenge. An additional
  cleanup script can also be provided and can use the additional variable
  $CERTBOT_AUTH_OUTPUT which contains the stdout output from the auth
  script. For both authenticator and cleanup script, on HTTP-01 and DNS-01
  challenges, $CERTBOT_REMAINING_CHALLENGES will be equal to the number of
  challenges that remain after the current one, and $CERTBOT_ALL_IDENTIFIERS
  contains a comma-separated list of all identifiers that are challenged for
  the current certificate.
  --manual-auth-hook MANUAL_AUTH_HOOK
                        Path or command to execute for the authentication
                        script (default: None)
  --manual-cleanup-hook MANUAL_CLEANUP_HOOK
                        Path or command to execute for the cleanup script
                        (default: None)
nginx:
  Nginx Web Server plugin
  --nginx-server-root NGINX_SERVER_ROOT
                        Nginx server root directory. (default: /etc/nginx or
                        /usr/local/etc/nginx)
  --nginx-ctl NGINX_CTL
                        Path to the 'nginx' binary, used for 'configtest' and
                        retrieving nginx version number. (default: nginx)
  --nginx-sleep-seconds NGINX_SLEEP_SECONDS
                        Number of seconds to wait for nginx configuration
                        changes to apply when reloading. (default: 1)
null:
  Null Installer
standalone:
  Runs an HTTP server locally which serves the necessary validation files
  under the /.well-known/acme-challenge/ request path. Suitable if there is
  no HTTP server already running. HTTP challenge only (wildcards not
  supported).
webroot:
  Saves the necessary validation files to a .well-known/acme-challenge/
  directory within the nominated webroot path. A separate HTTP server must
  be running and serving files from the webroot path. HTTP challenge only
  (wildcards not supported).
  --webroot-path, -w WEBROOT_PATH
                        public_html / webroot path. This can be specified
                        multiple times to handle different identifiers; each
                        identifier will have the webroot path that preceded
                        it. For instance: `-w /var/www/example -d example.com
                        -d www.example.com -w /var/www/thing -d thing.net -d
                        m.thing.net` (default: Ask)
  --webroot-map WEBROOT_MAP
                        JSON dictionary mapping identifiers to webroot paths;
                        this implies -d or --ip-address for each entry. You
                        may need to escape this from your shell. E.g.:
                        --webroot-map '{&quot;eg1.is,m.eg1.is&quot;:&quot;/www/eg1/&quot;,
                        &quot;eg2.is&quot;:&quot;/www/eg2&quot;}' This option is merged with, but
                        takes precedence over, -w / -d entries. At present, if
                        you put webroot-map in a config file, it needs to be
                        on a single line, like: webroot-map =
                        {&quot;example.com&quot;:&quot;/var/www&quot;}. (default: {})
</pre>
<h3>Getting help</h3>
<p>If you're having problems, we recommend posting on the Let's Encrypt Community Forum &lt;https://community.letsencrypt.org&gt;.</p>
<p>If you find a bug in the software, please do report it in our issue tracker &lt;https://github.com/certbot/certbot/issues&gt;. Remember to give us as much information as possible:</p> <ul> <li>copy and paste exact command line used and the output (though mind that the latter might include some personally identifiable information, including your email and domains)</li> <li>copy and paste logs from <b>/var/log/letsencrypt</b> (though mind they also might contain personally identifiable information)</li> <li>copy and paste <b>certbot --version</b> output</li> <li>your operating system, including specific version</li> <li>specify which installation method you've chosen</li>
</ul><h2>DEVELOPER GUIDE</h2> <h3>Table of Contents</h3> <dl> 
<dt>•</dt> 
<dd>Getting Started</dd>
</dl> <ul> <li>Running a local copy of the client</li> <li>Find issues to work on</li> <li>Testing</li>
</ul> <ul> <li>Running automated unit tests</li> <li>Running automated integration tests</li> <li>Running manual integration tests</li> <li>Running tests in CI</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Code components and layout</dd>
</dl> <ul> <li>Plugin-architecture</li> <li>Authenticators</li> <li>Installer</li> <li>Installer Development</li> <li>Writing your own plugin</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Writing your own plugin snap</dd>
</dl>
<ul> <li>Coding style</li> <li>Use <b>certbot.compat.os</b> instead of <b>os</b></li> <li>Mypy type annotations</li> <li>Submitting a pull request</li> <li>Asking for help</li> <li>Building the Certbot and DNS plugin snaps</li> <li>Updating the documentation</li> <li>Certbot's dependencies</li>
</ul> <ul> <li>Updating dependency versions</li> <li>Choosing dependency versions</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>macOS suggestions</dd>
</dl><h3>Getting Started</h3>
<p>Certbot has the same system requirements when set up for development. While the section below will help you install Certbot and its dependencies, Certbot needs to be run on a UNIX-like OS so if you're using Windows, you'll need to set up a (virtual) machine running an OS such as Linux and continue with these instructions on that UNIX-like OS.</p>
<p>If you're using macOS, it is recommended to first check out the macOS suggestions section before continuing with the installation instructions below.</p> <h3>Running a local copy of the client</h3>
<p>Running the client in developer mode from your local tree is a little different than running Certbot as a user. To get set up, clone our git repository by running:</p> 
<pre>git clone https://github.com/certbot/certbot
</pre>
<p>If you're running on a UNIX-like OS, you can run the following commands to install dependencies and set up a virtual environment where you can run Certbot.</p>
<p>Install and configure the OS system dependencies required to run Certbot.</p> 
<pre># For APT-based distributions (e.g. Debian, Ubuntu ...)
sudo apt update
sudo apt install python3-dev python3-venv libaugeas-dev gcc
# For RPM-based distributions (e.g. Fedora, CentOS ...)
# NB1: old distributions will use yum instead of dnf
# NB2: RHEL-based distributions use python3X instead of python3 (e.g. python38)
sudo dnf install python3 python3-devel augeas-devel gcc
# For macOS installations with Homebrew already installed and configured
# NB: CFLAGS are needed to compile and link to Augeas installed through
#     Homebrew and some of our developer scripts expect GNU coreutils be first in
#     your PATH. The commands below set this up for bash and zsh, but your
#     instructions may be slightly different if you use an alternate shell.
brew install augeas coreutils gnu-sed
BREW_PREFIX=$(brew --prefix)
RC_LINES=&quot;export CFLAGS=\&quot;\$CFLAGS -I$BREW_PREFIX/include -L$BREW_PREFIX/lib\&quot;\n&quot;
RC_LINES+=&quot;export PATH=\&quot;$BREW_PREFIX/opt/coreutils/libexec/gnubin:&quot;
RC_LINES+=&quot;$BREW_PREFIX/opt/gnu-sed/libexec/gnubin:\$PATH\&quot;\n&quot;
printf &quot;$RC_LINES&quot; &gt;&gt; ~/.bashrc  # for bash
printf &quot;$RC_LINES&quot; &gt;&gt; ~/.zshrc  # for zsh
</pre>
<p><b>Note:</b></p> <p>If you have trouble creating the virtual environment below, you may need to install additional dependencies. See the cryptography project's site &lt;https://cryptography.io/en/latest/installation.html#building-cryptography-on-linux&gt; for more information.</p><p>Set up the Python virtual environment that will host your Certbot local instance.</p> 
<pre>cd certbot
python3 tools/venv.py
</pre>
<p><b>Note:</b></p> <p>You may need to repeat this when Certbot's dependencies change or when a new plugin is introduced.</p><p>You can now run the copy of Certbot from git either by executing <b>venv/bin/certbot</b>, or by activating the virtual environment. You can do the latter by running:</p> 
<pre>source venv/bin/activate
</pre>
<p>After running this command, <b>certbot</b> and development tools like <b>ipdb3</b>, <b>ipython</b>, <b>pytest</b>, and <b>tox</b> are available in the shell where you ran the command. These tools are installed in the virtual environment and are kept separate from your global Python installation. This works by setting environment variables so the right executables are found and Python can pull in the versions of various packages needed by Certbot. More information can be found in the virtualenv docs &lt;https://virtualenv.pypa.io&gt;.</p> <h3>Find issues to work on</h3>
<p>You can find the open issues in the github issue tracker &lt;https://github.com/certbot/certbot/issues&gt;. If you're starting work on something, post a comment to let others know and seek feedback on your plan where appropriate.</p>
<p>Once you've got a working branch, you can open a pull request. All changes in your pull request must have thorough unit test coverage, pass our tests, and be compliant with the coding style.</p> <h3>Testing</h3>
<p>You can test your code in several ways:</p> <ul> <li>running the automated unit tests,</li> <li>running the automated integration tests</li> <li>running an <i>ad hoc</i> manual integration test</li>
</ul><h3>Running automated unit tests</h3>
<p>To run all unittests, mypy, and lint:</p> 
<pre>tox
</pre>
<p>If you're working on a specific test and would like to run just that one:</p> 
<pre>pytest acme/src/acme/_internal/tests/messages_test.py # Use the test file you're working on
</pre>
<p>To run a specific test case within a file:</p> 
<pre>pytest acme/src/acme/_internal/tests/messages_test.py -k test_to_partial_json
</pre>
<p>For debugging, we recommend putting <b>import ipdb; ipdb.set_trace()</b> statements inside the source code, which will require adding the <b>-s</b> flag to <b>pytest</b> invocations.</p>
<p><b>Warning:</b></p> <p>The full test suite may attempt to modify your system's Apache config if your user has sudo permissions, so it should not be run on a production Apache server.</p><h3>Running automated integration tests</h3>
<p>Generally it is sufficient to open a pull request and let Github and Azure Pipelines run integration tests for you. However, you may want to run them locally before submitting your pull request. You need Docker installed and working.</p>
<p>The tox environment <b>integration</b> will setup Pebble &lt;https://github.com/letsencrypt/pebble&gt;, the Let's Encrypt ACME CA server for integration testing, then launch the Certbot integration tests.</p>
<p>With a user allowed to access your local Docker daemon, run:</p> 
<pre>tox run -e integration
</pre>
<p>Tests will be run using pytest. A test report and a code coverage report will be displayed at the end of the integration tests execution.</p> <h3>Running manual integration tests</h3>
<p>You can also manually execute Certbot against a local instance of the Pebble &lt;https://github.com/letsencrypt/pebble&gt; ACME server. This is useful to verify that the modifications done to the code makes Certbot behave as expected.</p>
<p>To do so you need:</p> <ul> <li>Docker installed, and a user with access to the Docker client,</li> <li>an available local copy of Certbot.</li>
</ul><p>The virtual environment set up with <b>python3 tools/venv.py</b> contains two CLI tools that can be used once the virtual environment is activated:</p> 
<pre>run_acme_server
</pre>
<ul> <li>Starts a local instance of Pebble and runs in the foreground printing its logs.</li> <li>Press CTRL+C to stop this instance.</li> <li>This instance is configured to validate challenges against certbot executed locally.</li>
</ul><p><b>Note:</b></p> <p>Some options are available to tweak the local ACME server. You can execute <b>run_acme_server --help</b> to see the inline help of the <b>run_acme_server</b> tool.</p>
<pre>certbot_test [ARGS...]
</pre>
<ul> <li>Execute certbot with the provided arguments and other arguments useful for testing purposes, such as: verbose output, full tracebacks in case Certbot crashes, <i>etc.</i></li> <li>Execution is preconfigured to interact with the Pebble CA started with <b>run_acme_server</b>.</li> <li>Any arguments can be passed as they would be to Certbot (eg. <b>certbot_test certonly -d test.example.com</b>).</li>
</ul><p>Here is a typical workflow to verify that Certbot successfully issued a certificate using an HTTP-01 challenge on a machine with Python 3:</p> 
<pre>python3 tools/venv.py
source venv/bin/activate
run_acme_server &amp;
certbot_test certonly --standalone -d test.example.com
# To stop Pebble, launch `fg` to get back the background job, then press CTRL+C
</pre>
<h3>Running tests in CI</h3>
<p>Certbot uses Azure Pipelines to run continuous integration tests. If you are using our Azure setup, a branch whose name starts with <b>test-</b> will run all tests on that branch.</p> <h3>Code components and layout</h3>
<p>The following components of the Certbot repository are distributed to users:</p> <dl> 
<dt><b>acme</b></dt> 
<dd>contains all protocol specific code</dd> 
<dt><b>certbot</b></dt> 
<dd>main client code</dd> 
<dt><b>certbot-apache and certbot-nginx</b></dt> 
<dd>client code to configure specific web servers</dd> 
<dt><b>certbot-dns-*</b></dt> 
<dd>client code to configure DNS providers</dd>
</dl><h3>Plugin-architecture</h3>
<p>Certbot has a plugin architecture to facilitate support for different webservers, other TLS servers, and operating systems. The interfaces available for plugins to implement are defined in interfaces.py &lt;https://github.com/certbot/certbot/blob/main/certbot/src/certbot/interfaces.py&gt; and plugins/common.py &lt;https://github.com/certbot/certbot/blob/main/certbot/src/certbot/plugins/common.py#L45&gt;.</p>
<p>The main two plugin interfaces are <b>Authenticator</b>, which implements various ways of proving domain control to a certificate authority, and <b>Installer</b>, which configures a server to use a certificate once it is issued. Some plugins, like the built-in Apache and Nginx plugins, implement both interfaces and perform both tasks. Others, like the built-in Standalone authenticator, implement just one interface.</p> <h3>Authenticators</h3>
<p>Authenticators are plugins that prove control of a domain name by solving a challenge provided by the ACME server. ACME currently defines two types of challenges: HTTP and DNS, represented by classes in <b>acme.challenges</b>. An authenticator plugin should implement support for at least one challenge type.</p>
<p>An Authenticator indicates which challenges it supports by implementing <b>get_chall_pref(identifier)</b> to return a sorted list of challenge types in preference order.</p>
<p>An Authenticator must also implement <b>perform(achalls)</b>, which &quot;performs&quot; a list of challenges by, for instance, provisioning a file on an HTTP server, or setting a TXT record in DNS. Once all challenges have succeeded or failed, Certbot will call the plugin's <b>cleanup(achalls)</b> method to remove any files or DNS records that were needed only during authentication.</p> <h3>Installer</h3>
<p>Installers plugins exist to actually setup the certificate in a server, possibly tweak the security configuration to make it more correct and secure (Fix some mixed content problems, turn on HSTS, redirect to HTTPS, etc). Installer plugins tell the main client about their abilities to do the latter via the <b>supported_enhancements()</b> call. We currently have two Installers in the tree, the <b>ApacheConfigurator</b>. and the <b>NginxConfigurator</b>. External projects have made some progress toward support for IIS, Icecast and Plesk.</p>
<p>Installers and Authenticators will oftentimes be the same class/object (because for instance both tasks can be performed by a webserver like nginx) though this is not always the case (the standalone plugin is an authenticator that listens on port 80, but it cannot install certificates; a postfix plugin would be an installer but not an authenticator).</p>
<p>Installers and Authenticators are kept separate because it should be possible to use the <b>StandaloneAuthenticator</b> (it sets up its own Python server to perform challenges) with a program that cannot solve challenges itself (Such as MTA installers).</p> <h3>Installer Development</h3>
<p>There are a few existing classes that may be beneficial while developing a new <b>Installer</b>. Installers aimed to reconfigure UNIX servers may use Augeas for configuration parsing and can inherit from <b>AugeasConfigurator</b> class to handle much of the interface. Installers that are unable to use Augeas may still find the <b>Reverter</b> class helpful in handling configuration checkpoints and rollback.</p> <h3>Writing your own plugin</h3>
<p><b>Note:</b></p> <p>The Certbot team is not currently accepting any new plugins because we want to rethink our approach to the challenge and resolve some issues like #6464 &lt;https://github.com/certbot/certbot/issues/6464&gt;, #6503 &lt;https://github.com/certbot/certbot/issues/6503&gt;, and #6504 &lt;https://github.com/certbot/certbot/issues/6504&gt; first.</p><p>In the meantime, you're welcome to release it as a third-party plugin. See certbot-dns-ispconfig &lt;https://github.com/m42e/certbot-dns-ispconfig&gt; for one example of that.</p>
<p>Certbot client supports dynamic discovery of plugins through the importlib.metadata entry points &lt;https://importlib-metadata.readthedocs.io/en/latest/using.html#entry-points&gt; using the <b>certbot.plugins</b> group. This way you can, for example, create a custom implementation of <b>Authenticator</b> or the <b>Installer</b> without having to merge it with the core upstream source code. An example is provided in <b>examples/plugins/</b> directory.</p>
<p>While developing, you can install your plugin into a Certbot development virtualenv like this:</p> 
<pre>. venv/bin/activate
pip install -e examples/plugins/
certbot_test plugins
</pre>
<p>Your plugin should show up in the output of the last command. If not, it was not installed properly.</p>
<p>Once you've finished your plugin and published it, you can have your users install it system-wide with <b>pip install</b>. Note that this will only work for users who have Certbot installed from OS packages or via pip.</p> <h3>Writing your own plugin snap</h3>
<p>If you'd like your plugin to be used alongside the Certbot snap, you will also have to publish your plugin as a snap. Plugin snaps are regular confined snaps, but normally do not provide any &quot;apps&quot; themselves. Plugin snaps export loadable Python modules to the Certbot snap.</p>
<p>When the Certbot snap runs, it will use its version of Python and prefer Python modules contained in its own snap over modules contained in external snaps. This means that your snap doesn't have to contain things like an extra copy of Python, Certbot, or their dependencies, but also that if you need a different version of a dependency than is already installed in the Certbot snap, the Certbot snap will have to be updated.</p>
<p>Certbot plugin snaps expose their Python modules to the Certbot snap via a snap content interface &lt;https://snapcraft.io/docs/content-interface&gt; where <b>certbot-1</b> is the value for the <b>content</b> attribute. The Certbot snap only uses this to find the names of connected plugin snaps and it expects to find the Python modules to be loaded under <b>lib/python3.12/site-packages/</b> in the plugin snap. This location is the default when using the <b>core24</b> base snap &lt;https://snapcraft.io/docs/base-snaps&gt; and the python snapcraft plugin &lt;https://snapcraft.io/docs/python-plugin&gt;.</p>
<p>The Certbot snap also provides a separate content interface which you can use to get metadata about the Certbot snap using the <b>content</b> identifier <b>metadata-1</b>.</p>
<p>The script used to generate the snapcraft.yaml files for our own externally snapped plugins can be found at &lt;https://github.com/certbot/certbot/blob/main/tools/snap/generate_dnsplugins_snapcraft.sh&gt;.</p>
<p>For more information on building externally snapped plugins, see the section on Building the Certbot and DNS plugin snaps.</p>
<p>Once you have created your own snap, if you have the snap file locally, it can be installed for use with Certbot by running:</p> 
<pre>snap install --classic certbot
snap set certbot trust-plugin-with-root=ok
snap install --dangerous your-snap-filename.snap
sudo snap connect certbot:plugin your-snap-name
sudo /snap/bin/certbot plugins
</pre>
<p>If everything worked, the last command should list your plugin in the list of plugins found by Certbot. Once your snap is published to the snap store, it will be installable through the name of the snap on the snap store without the <b>--dangerous</b> flag. If you are also using Certbot's metadata interface, you can run <b>sudo snap connect</b> <b>your-snap-name:your-plug-name-for-metadata certbot:certbot-metadata</b> to connect your snap to it.</p> <h3>Coding style</h3>
<p>Please:</p> <dl> 
<dt>1.</dt> 
<dd><b>Be consistent with the rest of the code</b>.</dd> 
<dt>2.</dt> 
<dd>Read PEP 8 - Style Guide for Python Code &lt;https://www.python.org/dev/peps/pep-0008&gt;.</dd> 
<dt>3.</dt> 
<dd>Follow the Google Python Style Guide &lt;https://google.github.io/styleguide/pyguide.html&gt;, with the exception that we use Sphinx-style &lt;https://www.sphinx-doc.org/&gt; documentation:</dd>
</dl> 
<pre>def foo(arg):
    &quot;&quot;&quot;Short description.
    :param int arg: Some number.
    :returns: Argument
    :rtype: int
    &quot;&quot;&quot;
    return arg
</pre>
<dl> 
<dt>4.</dt> 
<dd>Remember to use <b>pylint</b>.</dd> 
<dt>5.</dt> 
<dd>You may consider installing a plugin for editorconfig &lt;https://editorconfig.org/&gt; in your editor to prevent some linting warnings.</dd> 
<dt>6.</dt> 
<dd>Please avoid <b>unittest.assertTrue</b> or <b>unittest.assertFalse</b> when possible, and use <b>assertEqual</b> or more specific assert. They give better messages when it's failing, and are generally more correct.</dd>
</dl><h3>Use <b>certbot.compat.os</b> instead of <b>os</b></h3>
<p>Python's standard library <b>os</b> module lacks full support for several Windows security features about file permissions (eg. DACLs). However several files handled by Certbot (eg. private keys) need strongly restricted access on both Linux and Windows.</p>
<p>To help with this, the <b>certbot.compat.os</b> module wraps the standard <b>os</b> module, and forbids usage of methods that lack support for these Windows security features.</p>
<p>As a developer, when working on Certbot or its plugins, you must use <b>certbot.compat.os</b> in every place you would need <b>os</b> (eg. <b>from certbot.compat import os</b> instead of <b>import os</b>). Otherwise the tests will fail when your PR is submitted.</p> <h3>Mypy type annotations</h3>
<p>Certbot uses the mypy &lt;https://mypy.readthedocs.io&gt; static type checker. Python 3 natively supports official type annotations, which can then be tested for consistency using mypy. Mypy does some type checks even without type annotations; we can find bugs in Certbot even without a fully annotated codebase.</p>
<p>Zulip wrote a great guide &lt;https://blog.zulip.org/2016/10/13/static-types-in-python-oh-mypy/&gt; to using mypy. It’s useful, but you don’t have to read the whole thing to start contributing to Certbot.</p>
<p>To run mypy on Certbot, use <b>tox run -e mypy</b> on a machine that has Python 3 installed.</p>
<p>Also note that OpenSSL, which we rely on, has type definitions for crypto but not SSL. We use both. Those imports should look like this:</p> 
<pre>from OpenSSL import crypto
from OpenSSL import SSL
</pre>
<h3>Submitting a pull request</h3>
<p>Steps:</p> <dl> 
<dt>0.</dt> 
<dd>We recommend you talk with us in a GitHub issue or Mattermost before writing a pull request to ensure the changes you're making is something we have the time and interest to review.</dd> 
<dt>1.</dt> 
<dd>Write your code! When doing this, you should add mypy type annotations for any functions you add or modify. You can check that you've done this correctly by running <b>tox run -e mypy</b> on a machine that has Python 3 installed.</dd> 
<dt>2.</dt> 
<dd>Make sure your environment is set up properly and that you're in your virtualenv. You can do this by following the instructions in the Getting Started section.</dd> 
<dt>3.</dt> 
<dd>Run <b>tox run -e lint</b> to check for pylint errors. Fix any errors.</dd> 
<dt>4.</dt> 
<dd>Run <b>tox --skip-missing-interpreters</b> to run all the tests we recommend developers run locally. The <b>--skip-missing-interpreters</b> argument ignores missing versions of Python needed for running the tests. Fix any errors.</dd> 
<dt>5.</dt> 
<dd>If any documentation should be added or updated as part of the changes you have made, please include the documentation changes in your PR.</dd> 
<dt>6.</dt> 
<dd>Submit the PR. Once your PR is open, please do not force push to the branch containing your pull request to squash or amend commits. We use squash merges &lt;https://github.com/blog/2141-squash-your-commits&gt; on PRs and rewriting commits makes changes harder to track between reviews.</dd> 
<dt>7.</dt> 
<dd>Did your tests pass on Azure Pipelines? If they didn't, fix any errors.</dd>
</dl><h3>Asking for help</h3>
<p>If you have any questions while working on a Certbot issue, don't hesitate to ask for help! You can do this in the Certbot channel in EFF's Mattermost instance for its open source projects as described below.</p>
<p>You can get involved with several of EFF's software projects such as Certbot at the EFF Open Source Contributor Chat Platform &lt;https://opensource.eff.org/signup_user_complete/?id=6iqur37ucfrctfswrs14iscobw&gt;. By signing up for the EFF Open Source Contributor Chat Platform, you consent to share your personal information with the Electronic Frontier Foundation, which is the operator and data controller for this platform. The channels will be available both to EFF, and to other users of EFFOSCCP, who may use or disclose information in these channels outside of EFFOSCCP. EFF will use your information, according to the Privacy Policy &lt;https://www.eff.org/policy&gt;, to further the mission of EFF, including hosting and moderating the discussions on this platform.</p>
<p>Use of EFFOSCCP is subject to the EFF Code of Conduct &lt;https://www.eff.org/pages/eppcode&gt;. When investigating an alleged Code of Conduct violation, EFF may review discussion channels or direct messages.</p> <h3>Building the Certbot and DNS plugin snaps</h3>
<p>Instructions for how to manually build and run the Certbot snap and the externally snapped DNS plugins that the Certbot project supplies are located in the README file at &lt;https://github.com/certbot/certbot/tree/main/tools/snap&gt;.</p> <h3>Updating the documentation</h3>
<p>Many of the packages in the Certbot repository have documentation in a <b>docs/</b> directory. This directory is located under the top level directory for the package. For instance, Certbot's documentation is under <b>certbot/docs</b>.</p>
<p>To build the documentation of a package, make sure you have followed the instructions to set up a local copy of Certbot including activating the virtual environment. After that, <b>cd</b> to the docs directory you want to build and run the command:</p> 
<pre>make clean html
</pre>
<p>This would generate the HTML documentation in <b>_build/html</b> in your current <b>docs/</b> directory.</p> <h3>Certbot's dependencies</h3>
<p>We attempt to pin all of Certbot's dependencies whenever we can for reliability and consistency. Some of the places we have Certbot's dependencies pinned include our snaps, Docker images, CI, and our development environments.</p>
<p>In most cases, the file where dependency versions are specified is <b>tools/requirements.txt</b>. The one exception to this is our &quot;oldest&quot; tests where <b>tools/oldest_constraints.txt</b> is used instead. The purpose of the &quot;oldest&quot; tests is to ensure Certbot continues to work with the oldest versions of our dependencies which we claim to support. The oldest versions of the dependencies we support should also be declared in our setup.py files to communicate this information to our users.</p>
<p>The choices of whether Certbot's dependencies are pinned and what file is used if they are should be automatically handled for you most of the time by Certbot's tooling. The way it works though is <b>tools/pip_install.py</b> (which many of our other tools build on) checks for the presence of environment variables. If <b>CERTBOT_OLDEST</b> is set to 1, <b>tools/oldest_constraints.txt</b> will be used as constraints for <b>pip</b>, otherwise, <b>tools/requirements.txt</b> is used as constraints.</p> <h3>Updating dependency versions</h3>
<p><b>tools/requirements.txt</b> and <b>tools/oldest_constraints.txt</b> can be updated using <b>tools/pinning/current/repin.sh</b> and <b>tools/pinning/oldest/repin.sh</b> respectively. This works by using <b>poetry</b> to generate pinnings based on a Poetry project defined by the <b>pyproject.toml</b> file in the same directory as the script. In many cases, you can just run the script to generate updated dependencies, however, if you need to pin back packages or unpin packages that were previously restricted to an older version, you will need to modify the <b>pyproject.toml</b> file. The syntax used by this file is described at &lt;https://python-poetry.org/docs/pyproject/&gt; and how dependencies are specified in this file is further described at &lt;https://python-poetry.org/docs/dependency-specification/&gt;.</p>
<p>If you want to learn more about the design used here, see <b>tools/pinning/DESIGN.md</b> in the Certbot repo.</p> <h3>Choosing dependency versions</h3>
<p>When choosing dependency versions, we should choose whatever minimum versions simplify development of Certbot and our own distribution methods such as snaps, pip, and docker. Since these approaches have full access to PyPI, it's OK if the required packages declared in <b>setup.py</b> are quite new.</p>
<p>If this approach to development creates significant trouble for some of our users, we can revisit this decision and weigh their trouble against the difficulties involved in maintaining support for a wider range of package versions. When doing this, we should also be sure to consider the feasibility of users getting access to these newer packages on their system rather than changing our own approach here. Their OS distribution may be able to package it, especially in an alternate repository and/or for a different version of Python to help avoid conflicts with other packages on their system.</p> <h3>macOS suggestions</h3>
<p>If you're developing on macOS, before setting up your Certbot development environment, it is recommended you perform the following steps. None of this is required, but it is the approach used by all/most of the current Certbot developers on macOS as of writing this:</p> <dl> 
<dt>0.</dt> 
<dd>Install Homebrew &lt;https://brew.sh/&gt;. It is the most popular package manager on macOS by a wide margin and works well enough.</dd> 
<dt>1.</dt> 
<dd>Install pyenv &lt;https://github.com/pyenv/pyenv&gt;, ideally through Homebrew by running <b>brew install pyenv</b>. Using Homebrew's Python for Certbot development is annoying because it regularly updates and every time it does it breaks your virtual environments. Using Python from <b>pyenv</b> avoids this problem and gives you easy access to all versions of Python.</dd> 
<dt>2.</dt> 
<dd>If you're using <b>pyenv</b>, make sure you've set up your shell for it by following instructions like &lt;https://github.com/pyenv/pyenv?tab=readme-ov-file#set-up-your-shell-environment-for-pyenv&gt;.</dd>
</dl><h2>PACKAGING GUIDE</h2> <h3>Releases</h3>
<p>We release packages and upload them to PyPI (wheels and source tarballs).</p> <ul> <li>&lt;https://pypi.org/project/acme/&gt;</li> <li>&lt;https://pypi.org/project/certbot/&gt;</li> <li>&lt;https://pypi.org/project/certbot-apache/&gt;</li> <li>&lt;https://pypi.org/project/certbot-nginx/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-cloudflare/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-digitalocean/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-dnsimple/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-dnsmadeeasy/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-google/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-linode/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-luadns/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-nsone/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-ovh/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-rfc2136/&gt;</li> <li>&lt;https://pypi.org/project/certbot-dns-route53/&gt;</li>
</ul><p>The following scripts are used in the process:</p> <dl> 
<dt>•</dt> 
<dd>&lt;https://github.com/certbot/certbot/blob/main/tools/release.sh&gt;</dd>
</dl><p>We use git tags to identify releases, using Semantic Versioning &lt;https://semver.org/&gt;. For example: <b>v0.11.1</b>.</p>
<p>Since version 1.21.0, our packages are cryptographically signed by one of four PGP keys:</p> <ul> <li><b>BF6BCFC89E90747B9A680FD7B6029E8500F7DB16</b></li> <li><b>86379B4F0AF371B50CD9E5FF3402831161D1D280</b></li> <li><b>20F201346BF8F3F455A73F9A780CC99432A28621</b></li> <li><b>F2871B4152AE13C49519111F447BF683AA3B26C3`</b></li>
</ul><p>These keys can be found on major key servers.</p>
<p>Releases before 1.21.0 were signed by the PGP key <b>A2CFB51FA275A7286234E7B24D17C995CD9775F2</b> which can still be found on major key servers.</p> <h3>Notes for package maintainers</h3> <dl> 
<dt>0.</dt> 
<dd>Please use our tagged releases, not <b>main</b>!</dd> 
<dt>1.</dt> 
<dd>Do not package <b>certbot-compatibility-test</b> as it's only used internally.</dd> 
<dt>2.</dt> 
<dd>To run tests on our packages, you should use pytest by running the command <b>python -m pytest</b>. Running <b>pytest</b> directly may not work because PYTHONPATH is not handled the same way and local modules may not be found by the test runner.</dd> 
<dt>3.</dt> 
<dd>If you'd like to include automated renewal in your package:</dd>
</dl><ul> <li><b>certbot renew -q</b> should be added to crontab or systemd timer.</li> <li>A random per-machine time offset should be included to avoid having a large number of your clients hit Let's Encrypt's servers simultaneously.</li> <li><b>--preconfigured-renewal</b> should be included on the CLI or in <b>cli.ini</b> for all invocations of Certbot, so that it can adjust its interactive output regarding automated renewal (Certbot &gt;= 1.9.0).</li>
</ul>
<dl> 
<dt>4.</dt> 
<dd><b>jws</b> is an internal script for <b>acme</b> module and it doesn't have to be packaged - it's mostly for debugging: you can use it as <b>echo foo | jws sign | jws verify</b>.</dd> 
<dt>5.</dt> 
<dd>Do get in touch with us. We are happy to make any changes that will make packaging easier. If you need to apply some patches don't do it downstream - make a PR here.</dd>
</dl><h2>BACKWARDS COMPATIBILITY</h2>
<p>All Certbot components including acme &lt;https://acme-python.readthedocs.io/&gt;, Certbot, and non-third party plugins follow Semantic Versioning &lt;https://semver.org/&gt; both for its Python API and for the application itself. This means that we will not change behavior in a backwards incompatible way except in a new major version of the project.</p>
<p><b>Note:</b></p> <p>None of this applies to the behavior of Certbot distribution mechanisms such as our snaps or OS packages whose behavior may change at any time. Semantic versioning only applies to the common Certbot components that are installed by various distribution methods.</p><p>For Certbot as an application, the command line interface and non-interactive behavior can be considered stable with two exceptions. The first is that no aspects of Certbot's console or log output should be considered stable and it may change at any time. The second is that Certbot's behavior should only be considered stable with certain files but not all. Files with which users should expect Certbot to maintain its current behavior with are:</p> <ul> <li><b>/etc/letsencrypt/live/$domain/{cert,chain,fullchain,privkey}.pem</b>, where <b>$domain</b> is the certificate name (see Where are my certificates? for more details)</li> <li>CLI configuration files</li> <li>Hook directories in <b>/etc/letsencrypt/renewal-hooks</b></li>
</ul><p>Certbot's behavior with other files may change at any point.</p>
<p>Another area where Certbot should not be considered stable is its behavior when not run in non-interactive mode which also may change at any point.</p>
<p>In general, if we're making a change that we expect will break some users, we will bump the major version and will have warned about it in a prior release when possible. For our Python API, we will issue warnings using Python's warning module. For application level changes, we will print and log warning messages.</p> <h2>RESOURCES</h2>
<p>Documentation: &lt;https://certbot.eff.org/docs&gt;</p>
<p>Software project: &lt;https://github.com/certbot/certbot&gt;</p>
<p>Changelog: &lt;https://github.com/certbot/certbot/blob/main/certbot/CHANGELOG.md&gt;</p>
<p>For Contributors: &lt;https://certbot.eff.org/docs/contributing.html&gt;</p>
<p>For Users: &lt;https://certbot.eff.org/docs/using.html&gt;</p>
<p>Main Website: &lt;https://certbot.eff.org&gt;</p>
<p>Let's Encrypt Website: &lt;https://letsencrypt.org&gt;</p>
<p>Community: &lt;https://community.letsencrypt.org&gt;</p>
<p>ACME spec: RFC 8555 &lt;https://tools.ietf.org/html/rfc8555&gt;</p>
<p>ACME working area in github (archived): &lt;https://github.com/ietf-wg-acme/acme&gt;</p> <h2>API DOCUMENTATION</h2> <h3>certbot package</h3>
<p>Certbot client.</p> <h3>Subpackages</h3> <h3>certbot.compat package</h3>
<p>Compatibility layer to run certbot both on Linux and Windows.</p>
<p>This package contains all logic that needs to be implemented specifically for Linux and for Windows. Then the rest of certbot code relies on this module to be platform agnostic.</p> <h3>Submodules</h3> <h3>certbot.compat.filesystem module</h3>
<p>Compat module to handle files security on Windows and Linux</p> <dl> 
<dt><b>certbot.compat.filesystem.chmod(file_path: str, mode: int) -&gt; None</b></dt> 
<dd>Apply a POSIX mode on given file_path:</dd>
</dl> <ul> <li>for Linux, the POSIX mode will be directly applied using chmod,</li> <li>for Windows, the POSIX mode will be translated into a Windows DACL that make sense for Certbot context, and applied to the file using kernel calls.</li>
</ul>
<p>The definition of the Windows DACL that correspond to a POSIX mode, in the context of Certbot, is explained at &lt;https://github.com/certbot/certbot/issues/6356&gt; and is implemented by the method <b>_generate_windows_flags()</b>.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- Path of the file</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to apply</li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.umask(mask: int) -&gt; int</b></dt> 
<dd>Set the current numeric umask and return the previous umask. On Linux, the built-in umask method is used. On Windows, our Certbot-side implementation is used.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>mask</b> (<i>int</i>) -- The user file-creation mode mask to apply.</dd> 
<dt><b>Return type</b></dt> 
<dd>int</dd> 
<dt><b>Returns</b></dt> 
<dd>The previous umask value.</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.temp_umask(mask: int) -&gt; Generator[None, None, None]</b></dt> 
<dd>Apply a umask temporarily, meant to be used in a <b>with</b> block. Uses the Certbot implementation of umask.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>mask</b> (<i>int</i>) -- The user file-creation mode mask to apply temporarily</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.copy_ownership_and_apply_mode(src: str, dst: str, mode: int, copy_user: bool, copy_group: bool) -&gt; None</b></dt> 
<dd>Copy ownership (user and optionally group on Linux) from the source to the destination, then apply given mode in compatible way for Linux and Windows. This replaces the os.chown command.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>src</b> (<i>str</i>) -- Path of the source file</li> <li><b>dst</b> (<i>str</i>) -- Path of the destination file</li> <li><b>mode</b> (<i>int</i>) -- Permission mode to apply on the destination file</li> <li><b>copy_user</b> (<i>bool</i>) -- Copy user if <b>True</b></li> <li><b>copy_group</b> (<i>bool</i>) -- Copy group if <b>True</b> on Linux (has no effect on Windows)</li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.copy_ownership_and_mode(src: str, dst: str, copy_user: bool = True, copy_group: bool = True) -&gt; None</b></dt> 
<dd>Copy ownership (user and optionally group on Linux) and mode/DACL from the source to the destination.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>src</b> (<i>str</i>) -- Path of the source file</li> <li><b>dst</b> (<i>str</i>) -- Path of the destination file</li> <li><b>copy_user</b> (<i>bool</i>) -- Copy user if <b>True</b></li> <li><b>copy_group</b> (<i>bool</i>) -- Copy group if <b>True</b> on Linux (has no effect on Windows)</li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.check_mode(file_path: str, mode: int) -&gt; bool</b></dt> 
<dd>Check if the given mode matches the permissions of the given file. On Linux, will make a direct comparison, on Windows, mode will be compared against the security model.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- Path of the file</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to test</li>
</ul>
<dl> 
<dt><b>Return type</b></dt> 
<dd>bool</dd> 
<dt><b>Returns</b></dt> 
<dd>True if the POSIX mode matches the file permissions</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.check_owner(file_path: str) -&gt; bool</b></dt> 
<dd>Check if given file is owned by current user.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>file_path</b> (<i>str</i>) -- File path to check</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd> 
<dt><b>Returns</b></dt> 
<dd>True if given file is owned by current user, False otherwise.</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.check_permissions(file_path: str, mode: int) -&gt; bool</b></dt> 
<dd>Check if given file has the given mode and is owned by current user.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- File path to check</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to check</li>
</ul>
<dl> 
<dt><b>Return type</b></dt> 
<dd>bool</dd> 
<dt><b>Returns</b></dt> 
<dd>True if file has correct mode and owner, False otherwise.</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.open(file_path: str, flags: int, mode: int = 511) -&gt; int</b></dt> 
<dd>Wrapper of original os.open function, that will ensure on Windows that given mode is correctly applied.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- The file path to open</li> <li><b>flags</b> (<i>int</i>) -- Flags to apply on file while opened</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to apply on file when opened, Python defaults will be applied if <b>None</b></li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the file descriptor to the opened file</dd> 
<dt><b>Return type</b></dt> 
<dd>int</dd> 
<dt><b>Raise</b></dt> 
<dd>OSError(errno.EEXIST) if the file already exists and os.O_CREAT &amp; os.O_EXCL are set, OSError(errno.EACCES) on Windows if the file already exists and is a directory, and os.O_CREAT is set.</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.makedirs(file_path: str, mode: int = 511) -&gt; None</b></dt> 
<dd>Rewrite of original os.makedirs function, that will ensure on Windows that given mode is correctly applied.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- The file path to open</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to apply on leaf directory when created, Python defaults will be applied if <b>None</b></li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.mkdir(file_path: str, mode: int = 511) -&gt; None</b></dt> 
<dd>Rewrite of original os.mkdir function, that will ensure on Windows that given mode is correctly applied.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>file_path</b> (<i>str</i>) -- The file path to open</li> <li><b>mode</b> (<i>int</i>) -- POSIX mode to apply on directory when created, Python defaults will be applied if <b>None</b></li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.replace(src: str, dst: str) -&gt; None</b></dt> 
<dd>Rename a file to a destination path and handles situations where the destination exists.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>src</b> (<i>str</i>) -- The current file path.</li> <li><b>dst</b> (<i>str</i>) -- The new file path.</li>
</ul>
<dl> 
<dt><b>certbot.compat.filesystem.realpath(file_path: str) -&gt; str</b></dt> 
<dd>Find the real path for the given path. This method resolves symlinks, including recursive symlinks, and is protected against symlinks that creates an infinite loop.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>file_path</b> (<i>str</i>) -- The path to resolve</dd> 
<dt><b>Returns</b></dt> 
<dd>The real path for the given path</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.readlink(link_path: str) -&gt; str</b></dt> 
<dd>Return a string representing the path to which the symbolic link points.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>link_path</b> (<i>str</i>) -- The symlink path to resolve</dd> 
<dt><b>Returns</b></dt> 
<dd>The path the symlink points to</dd> 
<dt><b>Returns</b></dt> 
<dd>str</dd> 
<dt><b>Raise</b></dt> 
<dd>ValueError if a long path (260&gt; characters) is encountered on Windows</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.is_executable(path: str) -&gt; bool</b></dt> 
<dd>Is path an executable file?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- path to test</dd> 
<dt><b>Returns</b></dt> 
<dd>True if path is an executable file</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.has_world_permissions(path: str) -&gt; bool</b></dt> 
<dd>Check if everybody/world has any right (read/write/execute) on a file given its path.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- path to test</dd> 
<dt><b>Returns</b></dt> 
<dd>True if everybody/world has any right to the file</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.compute_private_key_mode(old_key: str, base_mode: int) -&gt; int</b></dt> 
<dd>Calculate the POSIX mode to apply to a private key given the previous private key.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>old_key</b> (<i>str</i>) -- path to the previous private key</li> <li><b>base_mode</b> (<i>int</i>) -- the minimum modes to apply to a private key</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>the POSIX mode to apply</dd> 
<dt><b>Return type</b></dt> 
<dd>int</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.has_same_ownership(path1: str, path2: str) -&gt; bool</b></dt> 
<dd>Return True if the ownership of two files given their respective path is the same. On Windows, ownership is checked against owner only, since files do not have a group owner.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path1</b> (<i>str</i>) -- path to the first file</li> <li><b>path2</b> (<i>str</i>) -- path to the second file</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True if both files have the same ownership, False otherwise</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.compat.filesystem.has_min_permissions(path: str, min_mode: int) -&gt; bool</b></dt> 
<dd>Check if a file given its path has at least the permissions defined by the given minimal mode. On Windows, group permissions are ignored since files do not have a group owner.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<i>str</i>) -- path to the file to check</li> <li><b>min_mode</b> (<i>int</i>) -- the minimal permissions expected</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True if the file matches the minimal permissions expectations, False otherwise</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<h3>certbot.compat.misc module</h3>
<p>This compat module handles various platform specific calls that do not fall into one particular category.</p> <dl> 
<dt><b>certbot.compat.misc.raise_for_non_administrative_windows_rights() -&gt; None</b></dt> 
<dd>On Windows, raise if current shell does not have the administrative rights. Do nothing on Linux.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.Error</b> -- If the current shell does not have administrative rights on Windows.</dd>
</dl>
<dl> 
<dt><b>certbot.compat.misc.prepare_virtual_console() -&gt; None</b></dt> 
<dd>On Windows, ensure that Console Virtual Terminal Sequences are enabled.</dd>
</dl><dl> 
<dt><b>certbot.compat.misc.readline_with_timeout(timeout: float, prompt: str | None) -&gt; str</b></dt> 
<dd>Read user input to return the first line entered, or raise after specified timeout.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>timeout</b> (<i>float</i>) -- The timeout in seconds given to the user.</li> <li><b>prompt</b> (<i>str</i>) -- The prompt message to display to the user.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>The first line entered by the user.</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.compat.misc.get_default_folder(folder_type: str) -&gt; str</b></dt> 
<dd>Return the relevant default folder for the current OS</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>folder_type</b> (<i>str</i>) -- The type of folder to retrieve (config, work or logs)</dd> 
<dt><b>Returns</b></dt> 
<dd>The relevant default folder.</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.compat.misc.underscores_for_unsupported_characters_in_path(path: str) -&gt; str</b></dt> 
<dd>Replace unsupported characters in path for current OS by underscores. :param str path: the path to normalize :return: the normalized path :rtype: str</dd>
</dl><dl> 
<dt><b>certbot.compat.misc.execute_command_status(cmd_name: str, shell_cmd: str, env: dict | None = None) -&gt; tuple[int, str, str]</b></dt> 

</dl> <dl> 
<dt><b>Run a command:</b></dt> 

</dl> <ul> <li>on Linux command will be run by the standard shell selected with subprocess.run(shell=True)</li> <li>on Windows command will be run in a Powershell shell</li>
</ul>
<p>This function returns the exit code, and does not log the result and output of the command.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>cmd_name</b> (<i>str</i>) -- the user facing name of the hook being run</li> <li><b>shell_cmd</b> (<i>str</i>) -- shell command to execute</li> <li><b>env</b> (<i>dict</i>) -- environ to pass into subprocess.run</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd><b>tuple</b> (<b>int</b> returncode, <b>str</b> stderr, <b>str</b> stdout)</dd>
</dl>
<h3>certbot.compat.os module</h3>
<p>This compat modules is a wrapper of the core os module that forbids usage of specific operations (e.g. chown, chmod, getuid) that would be harmful to the Windows file security model of Certbot. This module is intended to replace standard os module throughout certbot projects (except acme).</p>
<p>This module has the same API as the os module in the Python standard library except for the functions defined below.</p>
<p>isort:skip_file</p> <dl> 
<dt><b>certbot.compat.os.access(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.access() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.chmod(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.chmod() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.chown(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.chown() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.fstat(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.stat() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.mkdir(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.mkdir() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.open(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.open() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.rename(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.rename() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.replace(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.replace() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.stat(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.stat() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.umask(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.chmod() is forbidden</dd>
</dl><dl> 
<dt><b>certbot.compat.os.makedirs(*unused_args, **unused_kwargs)</b></dt> 
<dd>Method os.makedirs() is forbidden</dd>
</dl><h3>certbot.display package</h3>
<p>Certbot display utilities.</p> <h3>Submodules</h3> <h3>certbot.display.ops module</h3>
<p>Contains UI methods for LE user operations.</p> <dl> 
<dt><b>certbot.display.ops.get_email(invalid: bool = False, **kwargs: Any) -&gt; str</b></dt> 
<dd>Prompt for valid email address.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>invalid</b> (<i>bool</i>) -- True if an invalid address was provided by the user</dd> 
<dt><b>Returns</b></dt> 
<dd>e-mail address</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- if the user cancels</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.choose_account(accounts: list[Account]) -&gt; Account | None</b></dt> 
<dd>Choose an account.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>accounts</b> (<i>list</i>) -- Containing at least one <b>Account</b></dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.choose_values(values: list[str], question: str | None = None) -&gt; list[str]</b></dt> 
<dd>Display screen to let user pick one or multiple values from the provided list.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>values</b> (<i>list</i>) -- Values to select from</li> <li><b>question</b> (<i>str</i>) -- Question to ask to user while choosing values</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>List of selected values</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.choose_names(installer: Installer | None, question: str | None = None) -&gt; list[str]</b></dt> 
<dd>Display screen to select domains to validate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>installer</b> (<b>certbot.interfaces.Installer</b>) -- An installer object</li> <li><b>question</b> (<i>str</i>) -- Overriding default question to ask the user if asked to choose from domain names.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>List of selected names</dd> 
<dt><b>Return type</b></dt> 
<dd><b>list</b> of <b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.get_valid_domains(domains: Iterable[str]) -&gt; list[str]</b></dt> 

</dl> <dl> 
<dt><b>Helper method for choose_names that implements basic checks</b></dt> 
<dd>on domain names</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domains</b> (<i>list</i>) -- Domain names to validate</dd> 
<dt><b>Returns</b></dt> 
<dd>List of valid domains</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.success_installation(domains: list[str]) -&gt; None</b></dt> 
<dd>Display a box confirming the installation of HTTPS.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domains</b> (<i>list</i>) -- domain names which were enabled</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.success_renewal(unused_domains: list[str]) -&gt; None</b></dt> 
<dd>Display a box confirming the renewal of an existing certificate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domains</b> (<i>list</i>) -- domain names which were renewed</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.success_revocation(cert_path: str) -&gt; None</b></dt> 
<dd>Display a message confirming a certificate has been revoked.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cert_path</b> (<i>list</i>) -- path to certificate which was revoked.</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.report_executed_command(command_name: str, returncode: int, stdout: str, stderr: str) -&gt; None</b></dt> 
<dd>Display a message describing the success or failure of an executed process (e.g. hook).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>command_name</b> (<i>str</i>) -- Human-readable description of the executed command</li> <li><b>returncode</b> (<i>int</i>) -- The exit code of the executed command</li> <li><b>stdout</b> (<i>str</i>) -- The stdout output of the executed command</li> <li><b>stderr</b> (<i>str</i>) -- The stderr output of the executed command</li>
</ul>
<dl> 
<dt><b>certbot.display.ops.validated_input(validator: Callable[[str], Any], *args: Any, **kwargs: Any) -&gt; tuple[str, str]</b></dt> 
<dd>Like <b>input_text</b>, but with validation.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>validator</b> (<i>callable</i>) -- A method which will be called on the supplied input. If the method raises an <b>errors.Error</b>, its text will be displayed and the user will be re-prompted.</li> <li><b>*args</b> (<i>list</i>) -- Arguments to be passed to <b>input_text</b>.</li> <li><b>**kwargs</b> (<i>dict</i>) -- Arguments to be passed to <b>input_text</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>as <b>input_text</b></dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<dl> 
<dt><b>certbot.display.ops.validated_directory(validator: Callable[[str], Any], *args: Any, **kwargs: Any) -&gt; tuple[str, str]</b></dt> 
<dd>Like <b>directory_select</b>, but with validation.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>validator</b> (<i>callable</i>) -- A method which will be called on the supplied input. If the method raises an <b>errors.Error</b>, its text will be displayed and the user will be re-prompted.</li> <li><b>*args</b> (<i>list</i>) -- Arguments to be passed to <b>directory_select</b>.</li> <li><b>**kwargs</b> (<i>dict</i>) -- Arguments to be passed to <b>directory_select</b>.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>as <b>directory_select</b></dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<h3>certbot.display.util module</h3>
<p>Certbot display.</p>
<p>This module (<b>certbot.display.util</b>) or its companion <b>certbot.display.ops</b> should be used whenever:</p> <ul> <li>Displaying status information to the user on the terminal</li> <li>Collecting information from the user via prompts</li>
</ul><p>Other messages can use the <b>logging</b> module. See <b>log.py</b>.</p> <dl> 
<dt><b>certbot.display.util.OK = 'ok'</b></dt> 
<dd>Display exit code indicating user acceptance.</dd>
</dl><dl> 
<dt><b>certbot.display.util.CANCEL = 'cancel'</b></dt> 
<dd>Display exit code for a user canceling the display.</dd>
</dl><dl> 
<dt><b>certbot.display.util.notify(msg: str) -&gt; None</b></dt> 
<dd>Display a basic status message.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>msg</b> (<i>str</i>) -- message to display</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.notification(message: str, pause: bool = True, wrap: bool = True, force_interactive: bool = False, decorate: bool = True) -&gt; None</b></dt> 
<dd>Displays a notification and waits for user acceptance.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- Message to display</li> <li><b>pause</b> (<i>bool</i>) -- Whether or not the program should pause for the user's confirmation</li> <li><b>wrap</b> (<i>bool</i>) -- Whether or not the application should wrap text</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li> <li><b>decorate</b> (<i>bool</i>) -- Whether to surround the message with a decorated frame</li>
</ul>
<dl> 
<dt><b>certbot.display.util.menu(message: str, choices: list[str] | list[tuple[str, str]], default: int | None = None, cli_flag: str | None = None, force_interactive: bool = False) -&gt; tuple[str, int]</b></dt> 
<dd>Display a menu.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- title of menu</li> <li><b>choices</b> (<i>list</i><i> of </i><i>tuples</i><i> (</i><i>tag</i><i>, </i><i>item</i><i>) or</i> <i></i><i>list</i><i> of </i><i>descriptions</i><i> (</i><i>tags will be enumerated</i><i>)</i>) -- Menu lines, len must be &gt; 0</li> <li><b>default</b> -- default value to return, if interaction is not possible</li> <li><b>cli_flag</b> (<i>str</i>) -- option used to set this value with the CLI</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of (<b>code</b>, <b>index</b>) where <b>code</b> - str display exit code <b>index</b> - int index of the user's selection</dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.input_text(message: str, default: str | None = None, cli_flag: str | None = None, force_interactive: bool = False) -&gt; tuple[str, str]</b></dt> 
<dd>Accept input from the user.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- message to display to the user</li> <li><b>default</b> -- default value to return, if interaction is not possible</li> <li><b>cli_flag</b> (<i>str</i>) -- option used to set this value with the CLI</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of (<b>code</b>, <b>input</b>) where <b>code</b> - str display exit code <b>input</b> - str of the user's input</dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.yesno(message: str, yes_label: str = 'Yes', no_label: str = 'No', default: bool | None = None, cli_flag: str | None = None, force_interactive: bool = False) -&gt; bool</b></dt> 
<dd>Query the user with a yes/no question. <p>Yes and No label must begin with different letters, and must contain at least one letter each.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- question for the user</li> <li><b>yes_label</b> (<i>str</i>) -- Label of the &quot;Yes&quot; parameter</li> <li><b>no_label</b> (<i>str</i>) -- Label of the &quot;No&quot; parameter</li> <li><b>default</b> -- default value to return, if interaction is not possible</li> <li><b>cli_flag</b> (<i>str</i>) -- option used to set this value with the CLI</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>True for &quot;Yes&quot;, False for &quot;No&quot;</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.checklist(message: str, tags: list[str], default: list[str] | None = None, cli_flag: str | None = None, force_interactive: bool = False) -&gt; tuple[str, list[str]]</b></dt> 
<dd>Display a checklist.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- Message to display to user</li> <li><b>tags</b> (<i>list</i>) -- <b>str</b> tags to select, len(tags) &gt; 0</li> <li><b>default</b> -- default value to return, if interaction is not possible</li> <li><b>cli_flag</b> (<i>str</i>) -- option used to set this value with the CLI</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of (<b>code</b>, <b>tags</b>) where <b>code</b> - str display exit code <b>tags</b> - list of selected tags</dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.directory_select(message: str, default: str | None = None, cli_flag: str | None = None, force_interactive: bool = False) -&gt; tuple[str, str]</b></dt> 
<dd>Display a directory selection screen.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>message</b> (<i>str</i>) -- prompt to give the user</li> <li><b>default</b> -- default value to return, if interaction is not possible</li> <li><b>cli_flag</b> (<i>str</i>) -- option used to set this value with the CLI</li> <li><b>force_interactive</b> (<i>bool</i>) -- True if it's safe to prompt the user because it won't cause any workflow regressions</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of the form (<b>code</b>, <b>string</b>) where <b>code</b> - display exit code <b>string</b> - input entered by the user</dd>
</dl>
<dl> 
<dt><b>certbot.display.util.assert_valid_call(prompt: str, default: str, cli_flag: str, force_interactive: bool) -&gt; None</b></dt> 
<dd>Verify that provided arguments is a valid display call.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>prompt</b> (<i>str</i>) -- prompt for the user</li> <li><b>default</b> -- default answer to prompt</li> <li><b>cli_flag</b> (<i>str</i>) -- command line option for setting an answer to this question</li> <li><b>force_interactive</b> (<i>bool</i>) -- if interactivity is forced</li>
</ul>
<h3>certbot.plugins package</h3>
<p>Certbot plugins.</p> <h3>Submodules</h3> <h3>certbot.plugins.common module</h3>
<p>Plugin common functions.</p> <dl> 
<dt><b>certbot.plugins.common.option_namespace(name: str) -&gt; str</b></dt> 
<dd>ArgumentParser options namespace (prefix of all options).</dd>
</dl><dl> 
<dt><b>certbot.plugins.common.dest_namespace(name: str) -&gt; str</b></dt> 
<dd>ArgumentParser dest namespace (prefix of all destinations).</dd>
</dl><dl> 
<dt><b>class certbot.plugins.common.Plugin(config: NamespaceConfig, name: str)</b></dt> 
<dd>Bases: <b>Plugin</b> <p>Generic plugin.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod classmethod add_parser_arguments(add: Callable[[...], None]) -&gt; None</b></dt> 
<dd>Add plugin arguments to the CLI argument parser.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>add</b> (<i>callable</i>) -- Function that proxies calls to <b>argparse.ArgumentParser.add_argument</b> prepending options with unique plugin name prefix.</dd>
</dl>

<dl> 
<dt><b>classmethod inject_parser_options(parser: ArgumentParser, name: str) -&gt; None</b></dt> 
<dd>Inject parser options. <p>See <b>inject_parser_options</b> for docs.</p> </dd>
</dl>

<dl> 
<dt><b>property option_namespace: str</b></dt> 
<dd>ArgumentParser options namespace (prefix of all options).</dd>
</dl>

<dl> 
<dt><b>option_name(name: str) -&gt; str</b></dt> 
<dd>Option name (include plugin namespace).</dd>
</dl>

<dl> 
<dt><b>property dest_namespace: str</b></dt> 
<dd>ArgumentParser dest namespace (prefix of all destinations).</dd>
</dl>

<dl> 
<dt><b>dest(var: str) -&gt; str</b></dt> 
<dd>Find a destination for given variable <b>var</b>.</dd>
</dl>

<dl> 
<dt><b>conf(var: str) -&gt; Any</b></dt> 
<dd>Find a configuration value for variable <b>var</b>.</dd>
</dl>

<dl> 
<dt><b>auth_hint(failed_achalls: list[AnnotatedChallenge]) -&gt; str</b></dt> 
<dd>Human-readable string to help the user troubleshoot the authenticator. <p>Shown to the user if one or more of the attempted challenges were not a success.</p> <p>Should describe, in simple language, what the authenticator tried to do, what went wrong and what the user should try as their &quot;next steps&quot;.</p> <p>TODO: auth_hint belongs in Authenticator but can't be added until the next major version of Certbot. For now, it lives in .Plugin and auth_handler will only call it on authenticators that subclass .Plugin. For now, inherit from <b>Plugin</b> to implement and/or override the method.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>failed_achalls</b> (<i>list</i>) -- List of one or more failed challenges (<b>achallenges.AnnotatedChallenge</b> subclasses).</dd> 
<dt><b>Rtype str</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.plugins.common.Installer(*args: Any, **kwargs: Any)</b></dt> 
<dd>Bases: <b>Installer</b>, <b>Plugin</b> <p>An installer base class with reverter and ssl_dhparam methods defined.</p> <p>Installer plugins do not have to inherit from this class.</p> </dd>
</dl> <dl> 
<dt><b>add_to_checkpoint(save_files: set[str], save_notes: str, temporary: bool = False) -&gt; None</b></dt> 
<dd>Add files to a checkpoint.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>save_files</b> (<i>set</i>) -- set of filepaths to save</li> <li><b>save_notes</b> (<i>str</i>) -- notes about changes during the save</li> <li><b>temporary</b> (<i>bool</i>) -- True if the files should be added to a temporary checkpoint rather than a permanent one. This is usually used for changes that will soon be reverted.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- when unable to add to checkpoint</dd>
</dl>

<dl> 
<dt><b>finalize_checkpoint(title: str) -&gt; None</b></dt> 
<dd>Timestamp and save changes made through the reverter.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>title</b> (<i>str</i>) -- Title describing checkpoint</dd> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- when an error occurs</dd>
</dl>

<dl> 
<dt><b>recovery_routine() -&gt; None</b></dt> 
<dd>Revert all previously modified files. <p>Reverts all modified files that have not been saved as a checkpoint</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- If unable to recover the configuration</dd>
</dl>

<dl> 
<dt><b>revert_temporary_config() -&gt; None</b></dt> 
<dd>Rollback temporary checkpoint.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- when unable to revert config</dd>
</dl>

<dl> 
<dt><b>rollback_checkpoints(rollback: int = 1) -&gt; None</b></dt> 
<dd>Rollback saved checkpoints.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>rollback</b> (<i>int</i>) -- Number of checkpoints to revert</dd> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- If there is a problem with the input or the function is unable to correctly revert the configuration</dd>
</dl>

<dl> 
<dt><b>property ssl_dhparams: str</b></dt> 
<dd>Full absolute path to ssl_dhparams file.</dd>
</dl>

<dl> 
<dt><b>property updated_ssl_dhparams_digest: str</b></dt> 
<dd>Full absolute path to digest of updated ssl_dhparams file.</dd>
</dl>

<dl> 
<dt><b>install_ssl_dhparams() -&gt; None</b></dt> 
<dd>Copy Certbot's ssl_dhparams file into the system's config dir if required.</dd>
</dl>
<dl> 
<dt><b>class certbot.plugins.common.Configurator(*args: Any, **kwargs: Any)</b></dt> 
<dd>Bases: <b>Installer</b>, <b>Authenticator</b> <p>A plugin that extends certbot.plugins.common.Installer and implements certbot.interfaces.Authenticator</p> </dd>
</dl><dl> 
<dt><b>class certbot.plugins.common.Addr(tup: tuple[str, str], ipv6: bool = False)</b></dt> 
<dd>Bases: <b>object</b> <p>Represents an virtual host address.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>addr</b> (<i>str</i>) -- addr part of vhost address</li> <li><b>port</b> (<i>str</i>) -- port number or *, or &quot;&quot;</li>
</ul>

<dl> 
<dt><b>classmethod fromstring(str_addr: str) -&gt; GenericAddr</b></dt> 
<dd>Initialize Addr from string.</dd>
</dl>

<dl> 
<dt><b>normalized_tuple() -&gt; tuple[str, str]</b></dt> 
<dd>Normalized representation of addr/port tuple</dd>
</dl>

<dl> 
<dt><b>get_addr() -&gt; str</b></dt> 
<dd>Return addr part of Addr object.</dd>
</dl>

<dl> 
<dt><b>get_port() -&gt; str</b></dt> 
<dd>Return port.</dd>
</dl>

<dl> 
<dt><b>get_addr_obj(port: str) -&gt; GenericAddr</b></dt> 
<dd>Return new address object with same addr and new port.</dd>
</dl>

<dl> 
<dt><b>get_ipv6_exploded() -&gt; str</b></dt> 
<dd>Return IPv6 in normalized form</dd>
</dl>
<dl> 
<dt><b>class certbot.plugins.common.ChallengePerformer(configurator: Configurator)</b></dt> 
<dd>Bases: <b>object</b> <p>Abstract base for challenge performers.</p> </dd>
</dl> <dl> 
<dt><b>Variables</b></dt> 

</dl> <ul> <li><b>configurator</b> -- Authenticator and installer plugin</li> <li><b>achalls</b> (<b>list</b> of <b>KeyAuthorizationAnnotatedChallenge</b>) -- Annotated challenges</li> <li><b>indices</b> (<b>list</b> of <b>int</b>) -- Holds the indices of challenges from a larger array so the user of the class doesn't have to.</li>
</ul>

<dl> 
<dt><b>add_chall(achall: KeyAuthorizationAnnotatedChallenge, idx: int | None = None) -&gt; None</b></dt> 
<dd>Store challenge to be performed when perform() is called.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>achall</b> (<i>.KeyAuthorizationAnnotatedChallenge</i>) -- Annotated challenge.</li> <li><b>idx</b> (<i>int</i>) -- index to challenge in a larger array</li>
</ul>

<dl> 
<dt><b>perform() -&gt; list[KeyAuthorizationChallengeResponse]</b></dt> 
<dd>Perform all added challenges.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>challenge responses</dd> 
<dt><b>Return type</b></dt> 
<dd><b>list</b> of <b>acme.challenges.KeyAuthorizationChallengeResponse</b></dd>
</dl>
<dl> 
<dt><b>certbot.plugins.common.install_version_controlled_file(dest_path: str, digest_path: str, src_path: str, all_hashes: Iterable[str]) -&gt; None</b></dt> 
<dd>Copy a file into an active location (likely the system's config dir) if required.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>dest_path</b> (<i>str</i>) -- destination path for version controlled file</li> <li><b>digest_path</b> (<i>str</i>) -- path to save a digest of the file in</li> <li><b>src_path</b> (<i>str</i>) -- path to version controlled file found in distribution</li> <li><b>all_hashes</b> (<i>list</i>) -- hashes of every released version of the file</li>
</ul>
<dl> 
<dt><b>certbot.plugins.common.dir_setup(test_dir: str, pkg: str) -&gt; tuple[str, str, str]</b></dt> 
<dd>Setup the directories necessary for the configurator.</dd>
</dl><h3>certbot.plugins.dns_common module</h3>
<p>Common code for DNS Authenticator Plugins.</p> <dl> 
<dt><b>class certbot.plugins.dns_common.DNSAuthenticator(config: NamespaceConfig, name: str)</b></dt> 
<dd>Bases: <b>Plugin</b>, <b>Authenticator</b> <p>Base class for DNS Authenticators</p> </dd>
</dl> <dl> 
<dt><b>classmethod add_parser_arguments(add: Callable[[...], None], default_propagation_seconds: int = 10) -&gt; None</b></dt> 
<dd>Add plugin arguments to the CLI argument parser.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>add</b> (<i>callable</i>) -- Function that proxies calls to <b>argparse.ArgumentParser.add_argument</b> prepending options with unique plugin name prefix.</dd>
</dl>

<dl> 
<dt><b>auth_hint(failed_achalls: list[AnnotatedChallenge]) -&gt; str</b></dt> 
<dd>See certbot.plugins.common.Plugin.auth_hint.</dd>
</dl>

<dl> 
<dt><b>get_chall_pref(unused_identifier: str) -&gt; Iterable[type[Challenge]]</b></dt> 
<dd>Return <b>collections.Iterable</b> of challenge preferences.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>identifier</b> (<i>str</i>) -- Domain or IP address for which challenge preferences are sought.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>collections.Iterable</b> of challenge types (subclasses of <b>acme.challenges.Challenge</b>) with the most preferred challenges first. If a type is not specified, it means the Authenticator cannot perform the challenge.</dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b></dd>
</dl>

<dl> 
<dt><b>prepare() -&gt; None</b></dt> 
<dd>Prepare the plugin. <p>Finish up any additional initialization.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.PluginError</b> -- when full initialization cannot be completed.</li> <li><b>.MisconfigurationError</b> -- when full initialization cannot be completed. Plugin will be displayed on a list of available plugins.</li> <li><b>.NoInstallationError</b> -- when the necessary programs/files cannot be located. Plugin will NOT be displayed on a list of available plugins.</li> <li><b>.NotSupportedError</b> -- when the installation is recognized, but the version is not currently supported.</li>
</ul>

<dl> 
<dt><b>more_info() -&gt; str</b></dt> 
<dd>Human-readable string to help the user. <p>Should describe the steps taken and any relevant info to help the user decide which plugin to use.</p> </dd>
</dl> <dl> 
<dt><b>Rtype str</b></dt> 

</dl>

<dl> 
<dt><b>perform(achalls: list[AnnotatedChallenge]) -&gt; list[ChallengeResponse]</b></dt> 
<dd>Perform the given challenge.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>achalls</b> (<i>list</i>) -- Non-empty (guaranteed) list of <b>AnnotatedChallenge</b> instances, such that it contains types found within <b>get_chall_pref()</b> only.</dd> 
<dt><b>Returns</b></dt> 
<dd>list of ACME <b>ChallengeResponse</b> instances corresponding to each provided <b>Challenge</b>.</dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.List</b> of <b>acme.challenges.ChallengeResponse</b>, where responses are required to be returned in the same order as corresponding input challenges</dd> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- If some or all challenges cannot be performed</dd>
</dl>

<dl> 
<dt><b>cleanup(achalls: list[AnnotatedChallenge]) -&gt; None</b></dt> 
<dd>Revert changes and shutdown after challenges complete. <p>This method should be able to revert all changes made by perform, even if perform exited abnormally.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>achalls</b> (<i>list</i>) -- Non-empty (guaranteed) list of <b>AnnotatedChallenge</b> instances, a subset of those previously passed to <b>perform()</b>.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>PluginError</b> -- if original configuration cannot be restored</dd>
</dl>
<dl> 
<dt><b>class certbot.plugins.dns_common.CredentialsConfiguration(filename: str, mapper: ~typing.Callable[[str], str] = &lt;function CredentialsConfiguration.&lt;lambda&gt;&gt;)</b></dt> 
<dd>Bases: <b>object</b> <p>Represents a user-supplied filed which stores API credentials.</p> </dd>
</dl> <dl> 
<dt><b>require(required_variables: Mapping[str, str]) -&gt; None</b></dt> 
<dd>Ensures that the supplied set of variables are all present in the file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>required_variables</b> (<i>dict</i>) -- Map of variable which must be present to error to display.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.PluginError</b> -- If one or more are missing.</dd>
</dl>

<dl> 
<dt><b>conf(var: str) -&gt; str | None</b></dt> 
<dd>Find a configuration value for variable <b>var</b>, as transformed by <b>mapper</b>.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>var</b> (<i>str</i>) -- The variable to get.</dd> 
<dt><b>Returns</b></dt> 
<dd>The value of the variable, if it exists.</dd> 
<dt><b>Return type</b></dt> 
<dd>str or None</dd>
</dl>
<dl> 
<dt><b>certbot.plugins.dns_common.validate_file(filename: str) -&gt; None</b></dt> 
<dd>Ensure that the specified file exists.</dd>
</dl><dl> 
<dt><b>certbot.plugins.dns_common.validate_file_permissions(filename: str) -&gt; None</b></dt> 
<dd>Ensure that the specified file exists and warn about unsafe permissions.</dd>
</dl><dl> 
<dt><b>certbot.plugins.dns_common.base_domain_name_guesses(domain: str) -&gt; list[str]</b></dt> 
<dd>Return a list of progressively less-specific domain names. <p>One of these will probably be the domain name known to the DNS provider.</p> </dd>
</dl> <dl> 
<dt><b>Example</b></dt> 

</dl>

<pre>&gt;&gt;&gt; base_domain_name_guesses('foo.bar.baz.example.com')
['foo.bar.baz.example.com', 'bar.baz.example.com', 'baz.example.com', 'example.com', 'com']
</pre> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domain</b> (<i>str</i>) -- The domain for which to return guesses.</dd> 
<dt><b>Returns</b></dt> 
<dd>The a list of less specific domain names.</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<h3>certbot.plugins.dns_common_lexicon module</h3>
<p>Internal class delegating to a module, and displaying warnings when attributes related to deprecated attributes in the current module.</p> <dl> 
<dt><b>class certbot.plugins.dns_common_lexicon.LexiconClient</b></dt> 
<dd>Bases: <b>object</b> <p>Encapsulates all communication with a DNS provider via Lexicon.</p> <p>Deprecated since version 2.7.0: Please use certbot.plugins.dns_common_lexicon.LexiconDNSAuthenticator instead.</p>  </dd>
</dl> <dl> 
<dt><b>add_txt_record(domain: str, record_name: str, record_content: str) -&gt; None</b></dt> 
<dd>Add a TXT record using the supplied information.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- The domain to use to look up the managed zone.</li> <li><b>record_name</b> (<i>str</i>) -- The record name (typically beginning with '_acme-challenge.').</li> <li><b>record_content</b> (<i>str</i>) -- The record content (typically the challenge validation).</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>errors.PluginError</b> -- if an error occurs communicating with the DNS Provider API</dd>
</dl>

<dl> 
<dt><b>del_txt_record(domain: str, record_name: str, record_content: str) -&gt; None</b></dt> 
<dd>Delete a TXT record using the supplied information.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- The domain to use to look up the managed zone.</li> <li><b>record_name</b> (<i>str</i>) -- The record name (typically beginning with '_acme-challenge.').</li> <li><b>record_content</b> (<i>str</i>) -- The record content (typically the challenge validation).</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>errors.PluginError</b> -- if an error occurs communicating with the DNS Provider API</dd>
</dl>
<dl> 
<dt><b>certbot.plugins.dns_common_lexicon.build_lexicon_config(lexicon_provider_name: str, lexicon_options: Mapping[str, Any], provider_options: Mapping[str, Any]) -&gt; ConfigResolver | dict[str, Any]</b></dt> 
<dd>Convenient function to build a Lexicon 2.x/3.x config object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lexicon_provider_name</b> (<i>str</i>) -- the name of the lexicon provider to use</li> <li><b>lexicon_options</b> (<i>dict</i>) -- options specific to lexicon</li> <li><b>provider_options</b> (<i>dict</i>) -- options specific to provider</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>configuration to apply to the provider</dd> 
<dt><b>Return type</b></dt> 
<dd>ConfigurationResolver or dict</dd>
</dl>
<p>Deprecated since version 2.7.0: Please use certbot.plugins.dns_common_lexicon.LexiconDNSAuthenticator instead.</p>
<dl> 
<dt><b>class certbot.plugins.dns_common_lexicon.LexiconDNSAuthenticator(config: NamespaceConfig, name: str)</b></dt> 
<dd>Bases: <b>DNSAuthenticator</b> <p>Base class for a DNS authenticator that uses Lexicon client as backend to execute DNS record updates</p> </dd>
</dl><h3>certbot.plugins.dns_test_common module</h3>
<p>Base test class for DNS authenticators.</p> <dl> 
<dt><b>class certbot.plugins.dns_test_common.BaseAuthenticatorTest</b></dt> 
<dd>Bases: <b>object</b> <p>A base test class to reduce duplication between test code for DNS Authenticator Plugins.</p> </dd>
</dl> <dl> 
<dt><b>Assumes:</b></dt> 

</dl> <ul> <li>That subclasses also subclass unittest.TestCase</li> <li>That the authenticator is stored as self.auth</li>
</ul>

<dl> 
<dt><b>achall = KeyAuthorizationAnnotatedChallenge(challb=DNS01(token=b'17817c66b60ce2e4012dfad92657527a'), domain='example.com', account_key=JWKRSA(key=&lt;ComparableRSAKey(&lt;cryptography.hazmat.bindings._rust.openssl.rsa.RSAPrivateKey object&gt;)&gt;), identifier=Identifier(typ=IdentifierType(dns), value='example.com'))</b></dt> 

</dl>

<dl> 
<dt><b>test_more_info() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_get_chall_pref() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_parser_arguments() -&gt; None</b></dt> 

</dl>
<dl> 
<dt><b>certbot.plugins.dns_test_common.write(values: Mapping[str, Any], path: str) -&gt; None</b></dt> 
<dd>Write the specified values to a config file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>values</b> (<i>dict</i>) -- A map of values to write.</li> <li><b>path</b> (<i>str</i>) -- Where to write the values.</li>
</ul>
<h3>certbot.plugins.dns_test_common_lexicon module</h3>
<p>Internal class delegating to a module, and displaying warnings when attributes related to deprecated attributes in the current module.</p> <dl> 
<dt><b>class certbot.plugins.dns_test_common_lexicon.BaseLexiconAuthenticatorTest</b></dt> 
<dd>Bases: <b>BaseAuthenticatorTest</b></dd>
</dl> <dl> 
<dt><b>test_perform(unused_mock_get_utility: Any) -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup() -&gt; None</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.plugins.dns_test_common_lexicon.BaseLexiconClientTest</b></dt> 
<dd>Bases: <b>object</b></dd>
</dl> <dl> 
<dt><b>DOMAIN_NOT_FOUND = Exception('No domain found')</b></dt> 

</dl>

<dl> 
<dt><b>GENERIC_ERROR</b></dt> 
<dd>alias of <b>RequestException</b></dd>
</dl>

<dl> 
<dt><b>LOGIN_ERROR = HTTPError('400 Client Error: ...')</b></dt> 

</dl>

<dl> 
<dt><b>UNKNOWN_LOGIN_ERROR = HTTPError('500 Surprise! Error: ...')</b></dt> 

</dl>

<dl> 
<dt><b>record_prefix = '_acme-challenge'</b></dt> 

</dl>

<dl> 
<dt><b>record_name = '_acme-challenge.example.com'</b></dt> 

</dl>

<dl> 
<dt><b>record_content = 'bar'</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_try_twice_to_find_domain() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_fail_to_find_domain() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_fail_to_authenticate() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_fail_to_authenticate_with_unknown_error() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_error_finding_domain() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_add_txt_record_error_adding_record() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record_fail_to_find_domain() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record_fail_to_authenticate() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record_fail_to_authenticate_with_unknown_error() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record_error_finding_domain() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_del_txt_record_error_deleting_record() -&gt; None</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.plugins.dns_test_common_lexicon.BaseLexiconDNSAuthenticatorTest</b></dt> 
<dd>Bases: <b>BaseAuthenticatorTest</b></dd>
</dl> <dl> 
<dt><b>DOMAIN_NOT_FOUND = Exception('No domain found')</b></dt> 

</dl>

<dl> 
<dt><b>GENERIC_ERROR</b></dt> 
<dd>alias of <b>RequestException</b></dd>
</dl>

<dl> 
<dt><b>LOGIN_ERROR = HTTPError('400 Client Error: ...')</b></dt> 

</dl>

<dl> 
<dt><b>UNKNOWN_LOGIN_ERROR = HTTPError('500 Surprise! Error: ...')</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_succeed() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_one_domain_resolution_failure_succeed() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_two_domain_resolution_failures_raise() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_domain_resolution_general_failure_raise() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_auth_failure_raise() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_unknown_auth_failure_raise() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_perform_with_create_record_failure_raise() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_success() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_with_auth_failure_ignore() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_with_unknown_auth_failure_ignore() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_with_domain_resolution_failure_ignore() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_with_domain_resolution_general_failure_ignore() -&gt; None</b></dt> 

</dl>

<dl> 
<dt><b>test_cleanup_with_delete_record_failure_ignore() -&gt; None</b></dt> 

</dl>
<h3>certbot.plugins.enhancements module</h3>
<p>New interface style Certbot enhancements</p> <dl> 
<dt><b>certbot.plugins.enhancements.ENHANCEMENTS = ['redirect', 'ensure-http-header', 'ocsp-stapling']</b></dt> 
<dd>List of possible <b>certbot.interfaces.Installer</b> enhancements. <p>List of expected options parameters: - redirect: None - ensure-http-header: name of header (i.e. Strict-Transport-Security) - ocsp-stapling: certificate chain file path</p> </dd>
</dl><dl> 
<dt><b>certbot.plugins.enhancements.enabled_enhancements(config: NamespaceConfig) -&gt; Generator[dict[str, Any], None, None]</b></dt> 
<dd>Generator to yield the enabled new style enhancements.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>config</b> (<i>certbot.configuration.NamespaceConfig</i>) -- Configuration.</dd>
</dl>
<dl> 
<dt><b>certbot.plugins.enhancements.are_requested(config: NamespaceConfig) -&gt; bool</b></dt> 
<dd>Checks if one or more of the requested enhancements are those of the new enhancement interfaces.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>config</b> (<i>certbot.configuration.NamespaceConfig</i>) -- Configuration.</dd>
</dl>
<dl> 
<dt><b>certbot.plugins.enhancements.are_supported(config: NamespaceConfig, installer: Installer | None) -&gt; bool</b></dt> 
<dd>Checks that all of the requested enhancements are supported by the installer.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>config</b> (<i>certbot.configuration.NamespaceConfig</i>) -- Configuration.</li> <li><b>installer</b> (<i>interfaces.Installer</i>) -- Installer object</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>If all the requested enhancements are supported by the installer</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.plugins.enhancements.enable(lineage: RenewableCert | None, domains: Iterable[str], installer: Installer | None, config: NamespaceConfig) -&gt; None</b></dt> 
<dd>Run enable method for each requested enhancement that is supported.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lineage</b> (<i>certbot.interfaces.RenewableCert</i>) -- Certificate lineage object</li> <li><b>domains</b> (<i>str</i>) -- List of domains in certificate to enhance</li> <li><b>installer</b> (<i>interfaces.Installer</i>) -- Installer object</li> <li><b>config</b> (<i>certbot.configuration.NamespaceConfig</i>) -- Configuration.</li>
</ul>
<dl> 
<dt><b>certbot.plugins.enhancements.populate_cli(add: Callable[[...], None]) -&gt; None</b></dt> 
<dd>Populates the command line flags for certbot._internal.cli.HelpfulParser</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>add</b> (<i>func</i>) -- Add function of certbot._internal.cli.HelpfulParser</dd>
</dl>
<dl> 
<dt><b>class certbot.plugins.enhancements.AutoHSTSEnhancement</b></dt> 
<dd>Bases: <b>object</b> <p>Enhancement interface that installer plugins can implement in order to provide functionality that configures the software to have a 'Strict-Transport-Security' with initially low max-age value that will increase over time.</p> <p>The plugins implementing new style enhancements are responsible of handling the saving of configuration checkpoints as well as calling possible restarts of managed software themselves. For update_autohsts method, the installer may have to call prepare() to finalize the plugin initialization.</p> </dd>
</dl> <dl> 
<dt><b>Methods:</b></dt> 
<dd>enable_autohsts is called when the header is initially installed using a low max-age value. <p>update_autohsts is called every time when Certbot is run using 'renew' verb. The max-age value should be increased over time using this method.</p> <p>deploy_autohsts is called for every lineage that has had its certificate renewed. A long HSTS max-age value should be set here, as we should be confident that the user is able to automatically renew their certificates.</p> </dd>
</dl>

<dl> 
<dt><b>abstractmethod update_autohsts(lineage: RenewableCert, *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Gets called for each lineage every time Certbot is run with 'renew' verb. Implementation of this method should increase the max-age value.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lineage</b> (<i>certbot.interfaces.RenewableCert</i>) -- Certificate lineage object</dd>
</dl>
<p><b>Note:</b></p> <p>prepare() method inherited from <b>interfaces.Plugin</b> might need to be called manually within implementation of this interface method to finalize the plugin initialization.</p>
<dl> 
<dt><b>abstractmethod deploy_autohsts(lineage: RenewableCert, *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Gets called for a lineage when its certificate is successfully renewed. Long max-age value should be set in implementation of this method.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lineage</b> (<i>certbot.interfaces.RenewableCert</i>) -- Certificate lineage object</dd>
</dl>

<dl> 
<dt><b>abstractmethod enable_autohsts(lineage: RenewableCert | None, domains: Iterable[str], *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Enables the AutoHSTS enhancement, installing Strict-Transport-Security header with a low initial value to be increased over the subsequent runs of Certbot renew.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>lineage</b> (<i>certbot.interfaces.RenewableCert</i>) -- Certificate lineage object</li> <li><b>domains</b> (<b>list</b> of <b>str</b>) -- List of domains in certificate to enhance</li>
</ul>
<h3>certbot.plugins.storage module</h3>
<p>Plugin storage class.</p> <dl> 
<dt><b>class certbot.plugins.storage.PluginStorage(config: NamespaceConfig, classkey: str)</b></dt> 
<dd>Bases: <b>object</b> <p>Class implementing storage functionality for plugins</p> </dd>
</dl> <dl> 
<dt><b>save() -&gt; None</b></dt> 
<dd>Saves PluginStorage content to disk</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginStorageError</b> -- when unable to serialize the data or write it to the filesystem</dd>
</dl>

<dl> 
<dt><b>put(key: str, value: Any) -&gt; None</b></dt> 
<dd>Put configuration value to PluginStorage</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key</b> (<i>str</i>) -- Key to store the value to</li> <li><b>value</b> -- Data to store</li>
</ul>

<dl> 
<dt><b>fetch(key: str) -&gt; Any</b></dt> 
<dd>Get configuration value from PluginStorage</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>key</b> (<i>str</i>) -- Key to get value from the storage</dd> 
<dt><b>Raises</b></dt> 
<dd><b>KeyError</b> -- If the key doesn't exist in the storage</dd>
</dl>
<h3>certbot.plugins.util module</h3>
<p>Plugin utilities.</p> <dl> 
<dt><b>certbot.plugins.util.get_prefixes(path: str) -&gt; list[str]</b></dt> 
<dd>Retrieves all possible path prefixes of a path, in descending order of length. For instance:</dd>
</dl> <ul> <li>(Linux) <b>/a/b/c</b> returns <b>['/a/b/c', '/a/b', '/a', '/']</b></li> <li>(Windows) <b>C:abc</b> returns <b>['C:abc', 'C:ab', 'C:a', 'C:']</b></li>
</ul>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>path</b> (<i>str</i>) -- the path to break into prefixes</dd> 
<dt><b>Returns</b></dt> 
<dd>all possible path prefixes of given path in descending order</dd> 
<dt><b>Return type</b></dt> 
<dd><b>list</b> of <b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.plugins.util.path_surgery(cmd: str) -&gt; bool</b></dt> 
<dd>Attempt to perform PATH surgery to find cmd <p>Mitigates &lt;https://github.com/certbot/certbot/issues/1833&gt;</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cmd</b> (<i>str</i>) -- the command that is being searched for in the PATH</dd> 
<dt><b>Returns</b></dt> 
<dd>True if the operation succeeded, False otherwise</dd>
</dl>
<h3>certbot.tests package</h3>
<p>Utilities for running Certbot tests</p> <h3>Submodules</h3> <h3>certbot.tests.acme_util module</h3>
<p>ACME utilities for testing.</p> <dl> 
<dt><b>certbot.tests.acme_util.chall_to_challb(chall: Challenge, status: Status) -&gt; ChallengeBody</b></dt> 
<dd>Return ChallengeBody from Challenge.</dd>
</dl><dl> 
<dt><b>certbot.tests.acme_util.gen_authzr(authz_status: Status, domain: str, challs: Iterable[Challenge], statuses: Iterable[Status]) -&gt; AuthorizationResource</b></dt> 
<dd>Generate an authorization resource.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>authz_status</b> (<b>acme.messages.Status</b>) -- Status object</li> <li><b>challs</b> (<i>list</i>) -- Challenge objects</li> <li><b>statuses</b> (<i>list</i>) -- status of each challenge object</li>
</ul>
<h3>certbot.tests.util module</h3>
<p>Test utilities.</p> <dl> 
<dt><b>class certbot.tests.util.DummyInstaller(*args: Any, **kwargs: Any)</b></dt> 
<dd>Bases: <b>Installer</b> <p>Dummy installer plugin for test purpose.</p> </dd>
</dl> <dl> 
<dt><b>get_all_names() -&gt; Iterable[str]</b></dt> 
<dd>Returns all names that may be authenticated.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b> of <b>str</b></dd>
</dl>

<dl> 
<dt><b>deploy_cert(domain: str, cert_path: str, key_path: str, chain_path: str, fullchain_path: str) -&gt; None</b></dt> 
<dd>Deploy certificate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- domain to deploy certificate file</li> <li><b>cert_path</b> (<i>str</i>) -- absolute path to the certificate file</li> <li><b>key_path</b> (<i>str</i>) -- absolute path to the private key file</li> <li><b>chain_path</b> (<i>str</i>) -- absolute path to the certificate chain file</li> <li><b>fullchain_path</b> (<i>str</i>) -- absolute path to the certificate fullchain file (cert plus chain)</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when cert cannot be deployed</dd>
</dl>

<dl> 
<dt><b>enhance(domain: str, enhancement: str, options: list[str] | str | None = None) -&gt; None</b></dt> 
<dd>Perform a configuration enhancement.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- domain for which to provide enhancement</li> <li><b>enhancement</b> (<i>str</i>) -- An enhancement as defined in <b>ENHANCEMENTS</b></li> <li><b>options</b> -- Flexible options parameter for enhancement. Check documentation of <b>ENHANCEMENTS</b> for expected options for each enhancement.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- If Enhancement is not supported, or if an error occurs during the enhancement.</dd>
</dl>

<dl> 
<dt><b>supported_enhancements() -&gt; list[str]</b></dt> 
<dd>Returns a <b>collections.Iterable</b> of supported enhancements.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>supported enhancements which should be a subset of <b>ENHANCEMENTS</b></dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b> of <b>str</b></dd>
</dl>

<dl> 
<dt><b>save(title: str | None = None, temporary: bool = False) -&gt; None</b></dt> 
<dd>Saves all changes to the configuration files. <p>Both title and temporary are needed because a save may be intended to be permanent, but the save is not ready to be a full checkpoint.</p> <p>It is assumed that at most one checkpoint is finalized by this method. Additionally, if an exception is raised, it is assumed a new checkpoint was not finalized.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>title</b> (<i>str</i>) -- The title of the save. If a title is given, the configuration will be saved as a new checkpoint and put in a timestamped directory. <b>title</b> has no effect if temporary is true.</li> <li><b>temporary</b> (<i>bool</i>) -- Indicates whether the changes made will be quickly reversed in the future (challenges)</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when save is unsuccessful</dd>
</dl>

<dl> 
<dt><b>config_test() -&gt; None</b></dt> 
<dd>Make sure the configuration is valid.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.MisconfigurationError</b> -- when the config is not in a usable state</dd>
</dl>

<dl> 
<dt><b>restart() -&gt; None</b></dt> 
<dd>Restart or refresh the server content.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when server cannot be restarted</dd>
</dl>

<dl> 
<dt><b>classmethod add_parser_arguments(add: Callable[[...], None]) -&gt; None</b></dt> 
<dd>Add plugin arguments to the CLI argument parser.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>add</b> (<i>callable</i>) -- Function that proxies calls to <b>argparse.ArgumentParser.add_argument</b> prepending options with unique plugin name prefix.</dd>
</dl>

<dl> 
<dt><b>prepare() -&gt; None</b></dt> 
<dd>Prepare the plugin. <p>Finish up any additional initialization.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.PluginError</b> -- when full initialization cannot be completed.</li> <li><b>.MisconfigurationError</b> -- when full initialization cannot be completed. Plugin will be displayed on a list of available plugins.</li> <li><b>.NoInstallationError</b> -- when the necessary programs/files cannot be located. Plugin will NOT be displayed on a list of available plugins.</li> <li><b>.NotSupportedError</b> -- when the installation is recognized, but the version is not currently supported.</li>
</ul>

<dl> 
<dt><b>more_info() -&gt; str</b></dt> 
<dd>Human-readable string to help the user. <p>Should describe the steps taken and any relevant info to help the user decide which plugin to use.</p> </dd>
</dl> <dl> 
<dt><b>Rtype str</b></dt> 

</dl>
<dl> 
<dt><b>certbot.tests.util.vector_path(*names: str) -&gt; str</b></dt> 
<dd>Path to a test vector.</dd>
</dl><dl> 
<dt><b>certbot.tests.util.load_vector(*names: str) -&gt; bytes</b></dt> 
<dd>Load contents of a test vector.</dd>
</dl><dl> 
<dt><b>certbot.tests.util.load_cert(*names: str) -&gt; Certificate</b></dt> 
<dd>Load certificate.</dd>
</dl><dl> 
<dt><b>certbot.tests.util.load_jose_rsa_private_key_pem(*names: str) -&gt; ComparableRSAKey</b></dt> 
<dd>Load RSA private key wrapped in jose.ComparableRSAKey</dd>
</dl><dl> 
<dt><b>certbot.tests.util.load_rsa_private_key_pem(*names: str) -&gt; RSAPrivateKey</b></dt> 
<dd>Load RSA private key.</dd>
</dl><dl> 
<dt><b>certbot.tests.util.make_lineage(config_dir: str, testfile: str, ec: bool = True) -&gt; str</b></dt> 
<dd>Creates a lineage defined by testfile. <p>This creates the archive, live, and renewal directories if necessary and creates a simple lineage.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>config_dir</b> (<i>str</i>) -- path to the configuration directory</li> <li><b>testfile</b> (<i>str</i>) -- configuration file to base the lineage on</li> <li><b>ec</b> (<i>bool</i>) -- True if we generate the lineage with an ECDSA key</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>path to the renewal conf file for the created lineage</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.tests.util.patch_display_util() -&gt; MagicMock</b></dt> 
<dd>Patch certbot.display.util to use a special mock display utility. <p>The mock display utility works like a regular mock object, except it also also asserts that methods are called with valid arguments.</p> <p>The mock created by this patch mocks out Certbot internals. That is, the mock object will be called by the certbot.display.util functions and the mock returned by that call will be used as the display utility. This was done to simplify the transition from zope.component and mocking certbot.display.util functions directly in test code should be preferred over using this function in the future.</p> <p>See &lt;https://github.com/certbot/certbot/issues/8948&gt;</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>patch on the function used internally by certbot.display.util to get a display utility instance</dd> 
<dt><b>Return type</b></dt> 
<dd>mock.MagicMock</dd>
</dl>
<dl> 
<dt><b>certbot.tests.util.patch_display_util_with_stdout(stdout: IO | None = None) -&gt; MagicMock</b></dt> 
<dd>Patch certbot.display.util to use a special mock display utility. <p>The mock display utility works like a regular mock object, except it also asserts that methods are called with valid arguments.</p> <p>The mock created by this patch mocks out Certbot internals. That is, the mock object will be called by the certbot.display.util functions and the mock returned by that call will be used as the display utility. This was done to simplify the transition from zope.component and mocking certbot.display.util functions directly in test code should be preferred over using this function in the future.</p> <p>See &lt;https://github.com/certbot/certbot/issues/8948&gt;</p> <p>The <b>message</b> argument passed to the display utility methods is passed to stdout's write method.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>stdout</b> (<i>object</i>) -- object to write standard output to; it is expected to have a <b>write</b> method</dd> 
<dt><b>Returns</b></dt> 
<dd>patch on the function used internally by certbot.display.util to get a display utility instance</dd> 
<dt><b>Return type</b></dt> 
<dd>mock.MagicMock</dd>
</dl>
<dl> 
<dt><b>class certbot.tests.util.FreezableMock(frozen: bool = False, func: Callable[[...], Any] | None = None, return_value: Any = sentinel.DEFAULT)</b></dt> 
<dd>Bases: <b>object</b> <p>Mock object with the ability to freeze attributes.</p> <p>This class works like a regular mock.MagicMock object, except attributes and behavior set before the object is frozen cannot be changed during tests.</p> <p>If a func argument is provided to the constructor, this function is called first when an instance of FreezableMock is called, followed by the usual behavior defined by MagicMock. The return value of func is ignored.</p> </dd>
</dl> <dl> 
<dt><b>freeze() -&gt; None</b></dt> 
<dd>Freeze object preventing further changes.</dd>
</dl>
<dl> 
<dt><b>class certbot.tests.util.TempDirTestCase(methodName='runTest')</b></dt> 
<dd>Bases: <b>TestCase</b> <p>Base test class which sets up and tears down a temporary directory</p> </dd>
</dl> <dl> 
<dt><b>setUp() -&gt; None</b></dt> 
<dd>Execute before test</dd>
</dl>

<dl> 
<dt><b>tearDown() -&gt; None</b></dt> 
<dd>Execute after test</dd>
</dl>
<dl> 
<dt><b>class certbot.tests.util.ConfigTestCase(methodName='runTest')</b></dt> 
<dd>Bases: <b>TempDirTestCase</b> <p>Test class which sets up a NamespaceConfig object.</p> </dd>
</dl> <dl> 
<dt><b>setUp() -&gt; None</b></dt> 
<dd>Execute before test</dd>
</dl>
<dl> 
<dt><b>certbot.tests.util.lock_and_call(callback: Callable[[], Any], path_to_lock: str) -&gt; None</b></dt> 
<dd>Grab a lock on path_to_lock from a foreign process then execute the callback. :param callable callback: object to call after acquiring the lock :param str path_to_lock: path to file or directory to lock</dd>
</dl><dl> 
<dt><b>certbot.tests.util.skip_on_windows(reason: str) -&gt; Callable[[Callable[[...], Any]], Callable[[...], Any]]</b></dt> 
<dd>Decorator to skip permanently a test on Windows. A reason is required.</dd>
</dl><dl> 
<dt><b>certbot.tests.util.temp_join(path: str) -&gt; str</b></dt> 
<dd>Return the given path joined to the tempdir path for the current platform Eg.: 'cert' =&gt; /tmp/cert (Linux) or 'C:UserscurrentuserAppDataTempcert' (Windows)</dd>
</dl><h3>Submodules</h3> <h3>certbot.achallenges module</h3>
<p>Client annotated ACME challenges.</p>
<p>Please use names such as <b>achall</b> to distinguish from variables &quot;of type&quot; <b>acme.challenges.Challenge</b> (denoted by <b>chall</b>) and <b>ChallengeBody</b> (denoted by <b>challb</b>):</p> 
<pre>from acme import challenges
from acme import messages
from certbot import achallenges
chall = challenges.DNS(token='foo')
challb = messages.ChallengeBody(chall=chall)
achall = achallenges.DNS(chall=challb, domain='example.com')
</pre>
<p>Note, that all annotated challenges act as a proxy objects:</p> 
<pre>achall.token == challb.token
</pre>
<dl> 
<dt><b>class certbot.achallenges.AnnotatedChallenge(**kwargs: Any)</b></dt> 
<dd>Bases: <b>ImmutableMap</b> <p>Client annotated challenge.</p> <p>Wraps around server provided challenge and annotates with data useful for the client.</p> </dd>
</dl> <dl> 
<dt><b>Variables</b></dt> 
<dd><b>~.challb</b> -- Wrapped <b>ChallengeBody</b>.</dd>
</dl>

<dl> 
<dt><b>challb</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.achallenges.KeyAuthorizationAnnotatedChallenge(**kwargs: Any)</b></dt> 
<dd>Bases: <b>AnnotatedChallenge</b> <p>Client annotated <b>KeyAuthorizationChallenge</b> challenge.</p> </dd>
</dl> <dl> 
<dt><b>response_and_validation(*args: Any, **kwargs: Any) -&gt; tuple[KeyAuthorizationChallengeResponse, Any]</b></dt> 
<dd>Generate response and validation.</dd>
</dl>

<dl> 
<dt><b>challb</b></dt> 

</dl>

<dl> 
<dt><b>domain</b></dt> 

</dl>

<dl> 
<dt><b>account_key</b></dt> 

</dl>

<dl> 
<dt><b>identifier</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.achallenges.DNS(**kwargs: Any)</b></dt> 
<dd>Bases: <b>AnnotatedChallenge</b> <p>Client annotated &quot;dns&quot; ACME challenge.</p> </dd>
</dl> <dl> 
<dt><b>acme_type</b></dt> 
<dd>alias of <b>DNS</b></dd>
</dl>

<dl> 
<dt><b>challb</b></dt> 

</dl>

<dl> 
<dt><b>domain</b></dt> 

</dl>

<dl> 
<dt><b>identifier</b></dt> 

</dl>
<dl> 
<dt><b>class certbot.achallenges.Other(**kwargs: Any)</b></dt> 
<dd>Bases: <b>AnnotatedChallenge</b> <p>Client annotated ACME challenge of an unknown type.</p> </dd>
</dl> <dl> 
<dt><b>acme_type</b></dt> 
<dd>alias of <b>Challenge</b></dd>
</dl>

<dl> 
<dt><b>challb</b></dt> 

</dl>

<dl> 
<dt><b>domain</b></dt> 

</dl>

<dl> 
<dt><b>identifier</b></dt> 

</dl>
<h3>certbot.crypto_util module</h3>
<p>Certbot client crypto utility functions.</p> <dl> 
<dt><b>certbot.crypto_util.generate_key(key_size: int, key_dir: str | None, key_type: str = 'rsa', elliptic_curve: str = 'secp256r1', keyname: str = 'key-certbot.pem', strict_permissions: bool = True) -&gt; Key</b></dt> 
<dd>Initializes and saves a privkey. <p>Inits key and saves it in PEM format on the filesystem.</p> <p><b>Note:</b></p> </dd>
</dl> <p>keyname is the attempted filename, it may be different if a file already exists at the path.</p>
<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>key_size</b> (<i>int</i>) -- key size in bits if key size is rsa.</li> <li><b>key_dir</b> (<i>str</i>) -- Optional key save directory.</li> <li><b>key_type</b> (<i>str</i>) -- Key Type [rsa, ecdsa]</li> <li><b>elliptic_curve</b> (<i>str</i>) -- Name of the elliptic curve if key type is ecdsa.</li> <li><b>keyname</b> (<i>str</i>) -- Filename of key</li> <li><b>strict_permissions</b> (<i>bool</i>) -- If true and key_dir exists, an exception is raised if the directory doesn't have 0700 permissions or isn't owned by the current user.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Key</dd> 
<dt><b>Return type</b></dt> 
<dd><b>certbot.util.Key</b></dd> 
<dt><b>Raises</b></dt> 
<dd><b>ValueError</b> -- If unable to generate the key given key_size.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.generate_csr(privkey: Key, names: list[str] | set[str], path: str | None, must_staple: bool = False, strict_permissions: bool = True, ipaddrs: list[IPv4Address | IPv6Address] | None = None) -&gt; CSR</b></dt> 
<dd>Initialize a CSR with the given private key.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>privkey</b> (<b>certbot.util.Key</b>) -- Key to include in the CSR</li> <li><b>names</b> (<i>set</i>) -- <b>str</b> names to include in the CSR</li> <li><b>path</b> (<i>str</i>) -- Optional certificate save directory.</li> <li><b>must_staple</b> (<i>bool</i>) -- If true, include the TLS Feature extension &quot;OCSP Must-Staple&quot;</li> <li><b>strict_permissions</b> (<i>bool</i>) -- If true and path exists, an exception is raised if the directory doesn't have 0755 permissions or isn't owned by the current user.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>CSR</dd> 
<dt><b>Return type</b></dt> 
<dd><b>certbot.util.CSR</b></dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.valid_csr(csr: bytes) -&gt; bool</b></dt> 
<dd>Validate CSR. <p>Check if <b>csr</b> is a valid CSR with a correct self-signed signature.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>csr</b> (<i>bytes</i>) -- CSR in PEM.</dd> 
<dt><b>Returns</b></dt> 
<dd>Validity of CSR.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.csr_matches_pubkey(csr: bytes, privkey: bytes) -&gt; bool</b></dt> 
<dd>Does private key correspond to the subject public key in the CSR?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>csr</b> (<i>bytes</i>) -- CSR in PEM.</li> <li><b>privkey</b> (<i>bytes</i>) -- Private key file contents (PEM)</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>Correspondence of private key to CSR subject public key.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.read_csr_file(csrfile: str, data: bytes) -&gt; CSR</b></dt> 
<dd>Reads a CSR file, which can be either PEM or DER, and returns a <b>certbot.util.CSR</b> object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>csrfile</b> (<i>str</i>) -- CSR filename</li> <li><b>data</b> (<i>bytes</i>) -- contents of the CSR file</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>object representing the CSR</dd> 
<dt><b>Return type</b></dt> 
<dd>util.CSR</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.import_csr_file(csrfile: str, data: bytes) -&gt; tuple[Format, CSR, list[str]]</b></dt> 
<dd>Import a CSR file, which can be either PEM or DER.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>csrfile</b> (<i>str</i>) -- CSR filename</li> <li><b>data</b> (<i>bytes</i>) -- contents of the CSR file</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>(<b>acme_crypto_util.Format.PEM</b>, util.CSR object representing the CSR, list of domains requested in the CSR)</dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.make_key(bits: int = 2048, key_type: str = 'rsa', elliptic_curve: str | None = None) -&gt; bytes</b></dt> 
<dd>Generate PEM encoded RSA|EC key.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>bits</b> (<i>int</i>) -- Number of bits if key_type=rsa. At least 2048 for RSA.</li> <li><b>key_type</b> (<i>str</i>) -- The type of key to generate, but be rsa or ecdsa</li> <li><b>elliptic_curve</b> (<i>str</i>) -- The elliptic curve to use.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>new RSA or ECDSA key in PEM form with specified number of bits or of type ec_curve when key_type ecdsa is used.</dd> 
<dt><b>Return type</b></dt> 
<dd>bytes</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.valid_privkey(privkey: str | bytes) -&gt; bool</b></dt> 
<dd>Is valid RSA private key?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>privkey</b> -- Private key file contents in PEM</dd> 
<dt><b>Returns</b></dt> 
<dd>Validity of private key.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.verify_renewable_cert(renewable_cert: RenewableCert) -&gt; None</b></dt> 
<dd>For checking that your certs were not corrupted on disk.</dd>
</dl> <dl> 
<dt><b>Several things are checked:</b></dt> 

</dl> <dl> 
<dt>1.</dt> 
<dd>Signature verification for the cert.</dd> 
<dt>2.</dt> 
<dd>That fullchain matches cert and chain when concatenated.</dd> 
<dt>3.</dt> 
<dd>Check that the private key matches the certificate.</dd>
</dl>

<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>renewable_cert</b> (<i>certbot.interfaces.RenewableCert</i>) -- cert to verify</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- If verification fails.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.verify_renewable_cert_sig(renewable_cert: RenewableCert) -&gt; None</b></dt> 
<dd>Verifies the signature of a RenewableCert object.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>renewable_cert</b> (<i>certbot.interfaces.RenewableCert</i>) -- cert to verify</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- If signature verification fails.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.verify_signed_payload(public_key: DSAPublicKey | Ed25519PublicKey | Ed448PublicKey | EllipticCurvePublicKey | RSAPublicKey | X25519PublicKey | X448PublicKey, signature: bytes, payload: bytes, signature_hash_algorithm: HashAlgorithm) -&gt; None</b></dt> 
<dd>Check the signature of a payload.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>public_key</b> (<i>RSAPublicKey/EllipticCurvePublicKey</i>) -- the public_key to check signature</li> <li><b>signature</b> (<i>bytes</i>) -- the signature bytes</li> <li><b>payload</b> (<i>bytes</i>) -- the payload bytes</li> <li><b>signature_hash_algorithm</b> (<i>hashes.HashAlgorithm</i>) -- algorithm used to hash the payload</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>InvalidSignature</b> -- If signature verification fails.</li> <li><b>errors.Error</b> -- If public key type is not supported</li>
</ul>
<dl> 
<dt><b>certbot.crypto_util.verify_cert_matches_priv_key(cert_path: str, key_path: str) -&gt; None</b></dt> 
<dd>Verifies that the private key and cert match.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>cert_path</b> (<i>str</i>) -- path to a cert in PEM format</li> <li><b>key_path</b> (<i>str</i>) -- path to a private key file</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- If they don't match.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.verify_fullchain(renewable_cert: RenewableCert) -&gt; None</b></dt> 
<dd>Verifies that fullchain is indeed cert concatenated with chain.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>renewable_cert</b> (<i>certbot.interfaces.RenewableCert</i>) -- cert to verify</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- If cert and chain do not combine to fullchain.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.get_sans_from_cert(cert: bytes, typ: Format | int | None = None) -&gt; list[str]</b></dt> 
<dd>Get a list of Subject Alternative Names from a certificate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>cert</b> (<i>str</i>) -- Certificate (encoded).</li> <li><b>typ</b> (<i>Format</i>) -- Which format the <b>cert</b> bytes are in.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A list of Subject Alternative Names.</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.get_names_from_cert(cert: bytes, typ: Format | int | None = None) -&gt; list[str]</b></dt> 
<dd>Get a list of domains from a cert, including the CN if it is set.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>cert</b> (<i>str</i>) -- Certificate (encoded).</li> <li><b>typ</b> (<i>Format</i>) -- Which format the <b>cert</b> bytes are in.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A list of domain names.</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.get_names_from_req(csr: bytes, typ: Format | int | None = None) -&gt; list[str]</b></dt> 
<dd>Get a list of domains from a CSR, including the CN if it is set.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>csr</b> (<i>str</i>) -- CSR (encoded).</li> <li><b>typ</b> (<i>acme_crypto_util.Format</i>) -- Which format the <b>csr</b> bytes are in.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A list of domain names.</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.notBefore(cert_path: str) -&gt; datetime</b></dt> 
<dd>When does the cert at cert_path start being valid?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cert_path</b> (<i>str</i>) -- path to a cert in PEM format</dd> 
<dt><b>Returns</b></dt> 
<dd>the notBefore value from the cert at cert_path</dd> 
<dt><b>Return type</b></dt> 
<dd><b>datetime.datetime</b></dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.notAfter(cert_path: str) -&gt; datetime</b></dt> 
<dd>When does the cert at cert_path stop being valid?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cert_path</b> (<i>str</i>) -- path to a cert in PEM format</dd> 
<dt><b>Returns</b></dt> 
<dd>the notAfter value from the cert at cert_path</dd> 
<dt><b>Return type</b></dt> 
<dd><b>datetime.datetime</b></dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.sha256sum(filename: str) -&gt; str</b></dt> 
<dd>Compute a sha256sum of a file. <p>NB: In given file, platform specific newlines characters will be converted into their equivalent unicode counterparts before calculating the hash.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>filename</b> (<i>str</i>) -- path to the file whose hash will be computed</dd> 
<dt><b>Returns</b></dt> 
<dd>sha256 digest of the file in hexadecimal</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.cert_and_chain_from_fullchain(fullchain_pem: str) -&gt; tuple[str, str]</b></dt> 
<dd>Split fullchain_pem into cert_pem and chain_pem</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>fullchain_pem</b> (<i>str</i>) -- concatenated cert + chain</dd> 
<dt><b>Returns</b></dt> 
<dd>tuple of string cert_pem and chain_pem</dd> 
<dt><b>Return type</b></dt> 
<dd>tuple</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.Error</b> -- If there are less than 2 certificates in the chain.</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.get_serial_from_cert(cert_path: str) -&gt; int</b></dt> 
<dd>Retrieve the serial number of a certificate from certificate path</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cert_path</b> (<i>str</i>) -- path to a cert in PEM format</dd> 
<dt><b>Returns</b></dt> 
<dd>serial number of the certificate</dd> 
<dt><b>Return type</b></dt> 
<dd>int</dd>
</dl>
<dl> 
<dt><b>certbot.crypto_util.find_chain_with_issuer(fullchains: list[str], issuer_cn: str, warn_on_no_match: bool = False) -&gt; str</b></dt> 
<dd>Chooses the first certificate chain from fullchains whose topmost intermediate has an Issuer Common Name matching issuer_cn (in other words the first chain which chains to a root whose name matches issuer_cn).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>fullchains</b> (<b>list</b> of <b>str</b>) -- The list of fullchains in PEM chain format.</li> <li><b>issuer_cn</b> (<i>str</i>) -- The exact Subject Common Name to match against any issuer in the certificate chain.</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>The best-matching fullchain, PEM-encoded, or the first if none match.</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b></dd>
</dl>
<h3>certbot.errors module</h3>
<p>Certbot client errors.</p> <dl> 
<dt><b>exception certbot.errors.Error</b></dt> 
<dd>Bases: <b>Exception</b> <p>Generic Certbot client error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.AccountStorageError</b></dt> 
<dd>Bases: <b>Error</b> <p>Generic <b>AccountStorage</b> error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.AccountNotFound</b></dt> 
<dd>Bases: <b>AccountStorageError</b> <p>Account not found error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.ReverterError</b></dt> 
<dd>Bases: <b>Error</b> <p>Certbot Reverter error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.SubprocessError</b></dt> 
<dd>Bases: <b>Error</b> <p>Subprocess handling error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.CertStorageError</b></dt> 
<dd>Bases: <b>Error</b> <p>Generic <b>CertStorage</b> error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.HookCommandNotFound</b></dt> 
<dd>Bases: <b>Error</b> <p>Failed to find a hook command in the PATH.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.SignalExit</b></dt> 
<dd>Bases: <b>Error</b> <p>A Unix signal was received while in the ErrorHandler context manager.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.OverlappingMatchFound</b></dt> 
<dd>Bases: <b>Error</b> <p>Multiple lineages matched what should have been a unique result.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.LockError</b></dt> 
<dd>Bases: <b>Error</b> <p>File locking error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.AuthorizationError</b></dt> 
<dd>Bases: <b>Error</b> <p>Authorization error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.FailedChallenges(failed_achalls: set[AnnotatedChallenge])</b></dt> 
<dd>Bases: <b>AuthorizationError</b> <p>Failed challenges error.</p> </dd>
</dl> <dl> 
<dt><b>Variables</b></dt> 
<dd><b>failed_achalls</b> (<i>set</i>) -- Failed <b>AnnotatedChallenge</b> instances.</dd>
</dl>
<dl> 
<dt><b>exception certbot.errors.PluginError</b></dt> 
<dd>Bases: <b>Error</b> <p>Certbot Plugin error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.PluginEnhancementAlreadyPresent</b></dt> 
<dd>Bases: <b>Error</b> <p>Enhancement was already set</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.PluginSelectionError</b></dt> 
<dd>Bases: <b>Error</b> <p>A problem with plugin/configurator selection or setup</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.NoInstallationError</b></dt> 
<dd>Bases: <b>PluginError</b> <p>Certbot No Installation error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.MisconfigurationError</b></dt> 
<dd>Bases: <b>PluginError</b> <p>Certbot Misconfiguration error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.NotSupportedError</b></dt> 
<dd>Bases: <b>PluginError</b> <p>Certbot Plugin function not supported error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.PluginStorageError</b></dt> 
<dd>Bases: <b>PluginError</b> <p>Certbot Plugin Storage error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.StandaloneBindError(socket_error: OSError, port: int)</b></dt> 
<dd>Bases: <b>Error</b> <p>Standalone plugin bind error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.ConfigurationError</b></dt> 
<dd>Bases: <b>Error</b> <p>Configuration sanity error.</p> </dd>
</dl><dl> 
<dt><b>exception certbot.errors.MissingCommandlineFlag</b></dt> 
<dd>Bases: <b>Error</b> <p>A command line argument was missing in noninteractive usage</p> </dd>
</dl><h3>certbot.interfaces module</h3>
<p>Certbot client interfaces.</p> <dl> 
<dt><b>class certbot.interfaces.AccountStorage</b></dt> 
<dd>Bases: <b>object</b> <p>Accounts storage interface.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod find_all() -&gt; list[Account]</b></dt> 
<dd>Find all accounts.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>All found accounts.</dd> 
<dt><b>Return type</b></dt> 
<dd>list</dd>
</dl>

<dl> 
<dt><b>abstractmethod load(account_id: str) -&gt; Account</b></dt> 
<dd>Load an account by its id.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.AccountNotFound</b> -- if account could not be found</li> <li><b>.AccountStorageError</b> -- if account could not be loaded</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>The account loaded</dd> 
<dt><b>Return type</b></dt> 
<dd>.Account</dd>
</dl>

<dl> 
<dt><b>abstractmethod save(account: Account, client: ClientV2) -&gt; None</b></dt> 
<dd>Save account.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.AccountStorageError</b> -- if account could not be saved</dd>
</dl>
<dl> 
<dt><b>class certbot.interfaces.Plugin(config: NamespaceConfig | None, name: str)</b></dt> 
<dd>Bases: <b>object</b> <p>Certbot plugin.</p> <p>Objects providing this interface will be called without satisfying any entry point &quot;extras&quot; (extra dependencies) you might have defined for your plugin, e.g (excerpt from <b>setup.py</b> script):</p> </dd>
</dl> 
<pre>setup(
    ...
    entry_points={
        'certbot.plugins': [
            'name=example_project.plugin[plugin_deps]',
        ],
    },
    extras_require={
        'plugin_deps': ['dep1', 'dep2'],
    }
)
</pre>
<p>Therefore, make sure such objects are importable and usable without extras. This is necessary, because CLI does the following operations (in order):</p> <ul> <li>loads an entry point,</li> <li>calls <b>inject_parser_options</b>,</li> <li>requires an entry point,</li> <li>creates plugin instance (<b>__call__</b>).</li>
</ul>

<dl> 
<dt><b>description: str = NotImplemented</b></dt> 
<dd>Short plugin description</dd>
</dl>

<dl> 
<dt><b>name: str = NotImplemented</b></dt> 
<dd>Unique name of the plugin</dd>
</dl>

<dl> 
<dt><b>abstractmethod prepare() -&gt; None</b></dt> 
<dd>Prepare the plugin. <p>Finish up any additional initialization.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.PluginError</b> -- when full initialization cannot be completed.</li> <li><b>.MisconfigurationError</b> -- when full initialization cannot be completed. Plugin will be displayed on a list of available plugins.</li> <li><b>.NoInstallationError</b> -- when the necessary programs/files cannot be located. Plugin will NOT be displayed on a list of available plugins.</li> <li><b>.NotSupportedError</b> -- when the installation is recognized, but the version is not currently supported.</li>
</ul>

<dl> 
<dt><b>abstractmethod more_info() -&gt; str</b></dt> 
<dd>Human-readable string to help the user. <p>Should describe the steps taken and any relevant info to help the user decide which plugin to use.</p> </dd>
</dl> <dl> 
<dt><b>Rtype str</b></dt> 

</dl>

<dl> 
<dt><b>abstractmethod classmethod inject_parser_options(parser: ArgumentParser, name: str) -&gt; None</b></dt> 
<dd>Inject argument parser options (flags). <p>1. Be nice and prepend all options and destinations with <b>option_namespace</b> and <b>dest_namespace</b>.</p> <p>2. Inject options (flags) only. Positional arguments are not allowed, as this would break the CLI.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>parser</b> (<i>ArgumentParser</i>) -- (Almost) top-level CLI parser.</li> <li><b>name</b> (<i>str</i>) -- Unique plugin name.</li>
</ul>
<dl> 
<dt><b>class certbot.interfaces.Authenticator(config: NamespaceConfig | None, name: str)</b></dt> 
<dd>Bases: <b>Plugin</b> <p>Generic Certbot Authenticator.</p> <p>Class represents all possible tools processes that have the ability to perform challenges and attain a certificate.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod get_chall_pref(identifier: str) -&gt; Iterable[type[Challenge]]</b></dt> 
<dd>Return <b>collections.Iterable</b> of challenge preferences.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>identifier</b> (<i>str</i>) -- Domain or IP address for which challenge preferences are sought.</dd> 
<dt><b>Returns</b></dt> 
<dd><b>collections.Iterable</b> of challenge types (subclasses of <b>acme.challenges.Challenge</b>) with the most preferred challenges first. If a type is not specified, it means the Authenticator cannot perform the challenge.</dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b></dd>
</dl>

<dl> 
<dt><b>abstractmethod perform(achalls: list[AnnotatedChallenge]) -&gt; list[ChallengeResponse]</b></dt> 
<dd>Perform the given challenge.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>achalls</b> (<i>list</i>) -- Non-empty (guaranteed) list of <b>AnnotatedChallenge</b> instances, such that it contains types found within <b>get_chall_pref()</b> only.</dd> 
<dt><b>Returns</b></dt> 
<dd>list of ACME <b>ChallengeResponse</b> instances corresponding to each provided <b>Challenge</b>.</dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.List</b> of <b>acme.challenges.ChallengeResponse</b>, where responses are required to be returned in the same order as corresponding input challenges</dd> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- If some or all challenges cannot be performed</dd>
</dl>

<dl> 
<dt><b>abstractmethod cleanup(achalls: list[AnnotatedChallenge]) -&gt; None</b></dt> 
<dd>Revert changes and shutdown after challenges complete. <p>This method should be able to revert all changes made by perform, even if perform exited abnormally.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>achalls</b> (<i>list</i>) -- Non-empty (guaranteed) list of <b>AnnotatedChallenge</b> instances, a subset of those previously passed to <b>perform()</b>.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>PluginError</b> -- if original configuration cannot be restored</dd>
</dl>
<dl> 
<dt><b>class certbot.interfaces.Installer(config: NamespaceConfig | None, name: str)</b></dt> 
<dd>Bases: <b>Plugin</b> <p>Generic Certbot Installer Interface.</p> <p>Represents any server that an X509 certificate can be placed.</p> <p>It is assumed that <b>save()</b> is the only method that finalizes a checkpoint. This is important to ensure that checkpoints are restored in a consistent manner if requested by the user or in case of an error.</p> <p>Using <b>certbot.reverter.Reverter</b> to implement checkpoints, rollback, and recovery can dramatically simplify plugin development.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod get_all_names() -&gt; Iterable[str]</b></dt> 
<dd>Returns all names that may be authenticated.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b> of <b>str</b></dd>
</dl>

<dl> 
<dt><b>abstractmethod deploy_cert(domain: str, cert_path: str, key_path: str, chain_path: str, fullchain_path: str) -&gt; None</b></dt> 
<dd>Deploy certificate.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- domain to deploy certificate file</li> <li><b>cert_path</b> (<i>str</i>) -- absolute path to the certificate file</li> <li><b>key_path</b> (<i>str</i>) -- absolute path to the private key file</li> <li><b>chain_path</b> (<i>str</i>) -- absolute path to the certificate chain file</li> <li><b>fullchain_path</b> (<i>str</i>) -- absolute path to the certificate fullchain file (cert plus chain)</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when cert cannot be deployed</dd>
</dl>

<dl> 
<dt><b>abstractmethod enhance(domain: str, enhancement: str, options: list[str] | str | None = None) -&gt; None</b></dt> 
<dd>Perform a configuration enhancement.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>domain</b> (<i>str</i>) -- domain for which to provide enhancement</li> <li><b>enhancement</b> (<i>str</i>) -- An enhancement as defined in <b>ENHANCEMENTS</b></li> <li><b>options</b> -- Flexible options parameter for enhancement. Check documentation of <b>ENHANCEMENTS</b> for expected options for each enhancement.</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- If Enhancement is not supported, or if an error occurs during the enhancement.</dd>
</dl>

<dl> 
<dt><b>abstractmethod supported_enhancements() -&gt; list[str]</b></dt> 
<dd>Returns a <b>collections.Iterable</b> of supported enhancements.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>supported enhancements which should be a subset of <b>ENHANCEMENTS</b></dd> 
<dt><b>Return type</b></dt> 
<dd><b>collections.Iterable</b> of <b>str</b></dd>
</dl>

<dl> 
<dt><b>abstractmethod save(title: str | None = None, temporary: bool = False) -&gt; None</b></dt> 
<dd>Saves all changes to the configuration files. <p>Both title and temporary are needed because a save may be intended to be permanent, but the save is not ready to be a full checkpoint.</p> <p>It is assumed that at most one checkpoint is finalized by this method. Additionally, if an exception is raised, it is assumed a new checkpoint was not finalized.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>title</b> (<i>str</i>) -- The title of the save. If a title is given, the configuration will be saved as a new checkpoint and put in a timestamped directory. <b>title</b> has no effect if temporary is true.</li> <li><b>temporary</b> (<i>bool</i>) -- Indicates whether the changes made will be quickly reversed in the future (challenges)</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when save is unsuccessful</dd>
</dl>

<dl> 
<dt><b>abstractmethod rollback_checkpoints(rollback: int = 1) -&gt; None</b></dt> 
<dd>Revert <b>rollback</b> number of configuration checkpoints.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when configuration cannot be fully reverted</dd>
</dl>

<dl> 
<dt><b>abstractmethod recovery_routine() -&gt; None</b></dt> 
<dd>Revert configuration to most recent finalized checkpoint. <p>Remove all changes (temporary and permanent) that have not been finalized. This is useful to protect against crashes and other execution interruptions.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.PluginError</b> -- If unable to recover the configuration</dd>
</dl>

<dl> 
<dt><b>abstractmethod config_test() -&gt; None</b></dt> 
<dd>Make sure the configuration is valid.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.MisconfigurationError</b> -- when the config is not in a usable state</dd>
</dl>

<dl> 
<dt><b>abstractmethod restart() -&gt; None</b></dt> 
<dd>Restart or refresh the server content.</dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.PluginError</b> -- when server cannot be restarted</dd>
</dl>
<dl> 
<dt><b>class certbot.interfaces.RenewableCert</b></dt> 
<dd>Bases: <b>object</b> <p>Interface to a certificate lineage.</p> </dd>
</dl> <dl> 
<dt><b>abstract property cert_path: str</b></dt> 
<dd>Path to the certificate file.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>abstract property key_path: str</b></dt> 
<dd>Path to the private key file.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>abstract property chain_path: str</b></dt> 
<dd>Path to the certificate chain file.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>abstract property fullchain_path: str</b></dt> 
<dd>Path to the full chain file. <p>The full chain is the certificate file plus the chain file.</p> </dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>abstract property lineagename: str</b></dt> 
<dd>Name given to the certificate lineage.</dd>
</dl> <dl> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>

<dl> 
<dt><b>abstractmethod names() -&gt; list[str]</b></dt> 
<dd>What are the subject names of this certificate?</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>the subject names</dd> 
<dt><b>Return type</b></dt> 
<dd><b>list</b> of <b>str</b></dd> 
<dt><b>Raises</b></dt> 
<dd><b>.CertStorageError</b> -- if could not find cert file.</dd>
</dl>
<dl> 
<dt><b>class certbot.interfaces.GenericUpdater</b></dt> 
<dd>Bases: <b>object</b> <p>Interface for update types not currently specified by Certbot.</p> <p>This class allows plugins to perform types of updates that Certbot hasn't defined (yet).</p> <p>To make use of this interface, the installer should implement the interface methods, and interfaces.GenericUpdater.register(InstallerClass) should be called from the installer code.</p> <p>The plugins implementing this enhancement are responsible of handling the saving of configuration checkpoints as well as other calls to interface methods of <b>interfaces.Installer</b> such as prepare() and restart()</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod generic_updates(lineage: RenewableCert, *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Perform any update types defined by the installer. <p>If an installer is a subclass of the class containing this method, this function will always be called when &quot;certbot renew&quot; is run. If the update defined by the installer should be run conditionally, the installer needs to handle checking the conditions itself.</p> <p>This method is called once for each lineage.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lineage</b> (<i>RenewableCert</i>) -- Certificate lineage object</dd>
</dl>
<dl> 
<dt><b>class certbot.interfaces.RenewDeployer</b></dt> 
<dd>Bases: <b>object</b> <p>Interface for update types run when a lineage is renewed</p> <p>This class allows plugins to perform types of updates that need to run at lineage renewal that Certbot hasn't defined (yet).</p> <p>To make use of this interface, the installer should implement the interface methods, and interfaces.RenewDeployer.register(InstallerClass) should be called from the installer code.</p> </dd>
</dl> <dl> 
<dt><b>abstractmethod renew_deploy(lineage: RenewableCert, *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Perform updates defined by installer when a certificate has been renewed <p>If an installer is a subclass of the class containing this method, this function will always be called when a certificate has been renewed by running &quot;certbot renew&quot;. For example if a plugin needs to copy a certificate over, or change configuration based on the new certificate.</p> <p>This method is called once for each lineage renewed</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>lineage</b> (<i>RenewableCert</i>) -- Certificate lineage object</dd>
</dl>
<h3>certbot.main module</h3>
<p>Certbot main public entry point.</p> <dl> 
<dt><b>certbot.main.main(cli_args: list[str] | None = None) -&gt; str | int | None</b></dt> 
<dd>Run Certbot.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>cli_args</b> (<b>list</b> of <b>str</b>) -- command line to Certbot, defaults to <b>sys.argv[1:]</b></dd> 
<dt><b>Returns</b></dt> 
<dd>value for <b>sys.exit</b> about the exit status of Certbot</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b> or <b>int</b> or <b>None</b></dd>
</dl>
<h3>certbot.reverter module</h3>
<p>Reverter class saves configuration checkpoints and allows for recovery.</p> <dl> 
<dt><b>class certbot.reverter.Reverter(config: NamespaceConfig)</b></dt> 
<dd>Bases: <b>object</b> <p>Reverter Class - save and revert configuration checkpoints.</p> <p>This class can be used by the plugins, especially Installers, to undo changes made to the user's system. Modifications to files and commands to do undo actions taken by the plugin should be registered with this class before the action is taken.</p> <p>Once a change has been registered with this class, there are three states the change can be in. First, the change can be a temporary change. This should be used for changes that will soon be reverted, such as config changes for the purpose of solving a challenge. Changes are added to this state through calls to <b>add_to_temp_checkpoint()</b> and reverted when <b>revert_temporary_config()</b> or <b>recovery_routine()</b> is called.</p> <p>The second state a change can be in is in progress. These changes are not temporary, however, they also have not been finalized in a checkpoint. A change must become in progress before it can be finalized. Changes are added to this state through calls to <b>add_to_checkpoint()</b> and reverted when <b>recovery_routine()</b> is called.</p> <p>The last state a change can be in is finalized in a checkpoint. A change is put into this state by first becoming an in progress change and then calling <b>finalize_checkpoint()</b>. Changes in this state can be reverted through calls to <b>rollback_checkpoints()</b>.</p> <p>As a final note, creating new files and registering undo commands are handled specially and use the methods <b>register_file_creation()</b> and <b>register_undo_command()</b> respectively. Both of these methods can be used to create either temporary or in progress changes.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Consider moving everything over to CSV format.</p>
<dl> 
<dt><b>Parameters</b></dt> 
<dd><b>config</b> (<b>certbot.configuration.NamespaceConfig</b>) -- Configuration.</dd>
</dl>

<dl> 
<dt><b>revert_temporary_config() -&gt; None</b></dt> 
<dd>Reload users original configuration files after a temporary save. <p>This function should reinstall the users original configuration files for all saves with temporary=True</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.ReverterError</b> -- when unable to revert config</dd>
</dl>

<dl> 
<dt><b>rollback_checkpoints(rollback: int = 1) -&gt; None</b></dt> 
<dd>Revert 'rollback' number of configuration checkpoints.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>rollback</b> (<i>int</i>) -- Number of checkpoints to reverse. A str num will be cast to an integer. So &quot;2&quot; is also acceptable.</dd> 
<dt><b>Raises</b></dt> 
<dd><b>.ReverterError</b> -- if there is a problem with the input or if the function is unable to correctly revert the configuration checkpoints</dd>
</dl>

<dl> 
<dt><b>add_to_temp_checkpoint(save_files: set[str], save_notes: str) -&gt; None</b></dt> 
<dd>Add files to temporary checkpoint.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>save_files</b> (<i>set</i>) -- set of filepaths to save</li> <li><b>save_notes</b> (<i>str</i>) -- notes about changes during the save</li>
</ul>

<dl> 
<dt><b>add_to_checkpoint(save_files: set[str], save_notes: str) -&gt; None</b></dt> 
<dd>Add files to a permanent checkpoint.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>save_files</b> (<i>set</i>) -- set of filepaths to save</li> <li><b>save_notes</b> (<i>str</i>) -- notes about changes during the save</li>
</ul>

<dl> 
<dt><b>register_file_creation(temporary: bool, *files: str) -&gt; None</b></dt> 
<dd>Register the creation of all files during certbot execution. <p>Call this method before writing to the file to make sure that the file will be cleaned up if the program exits unexpectedly. (Before a save occurs)</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>temporary</b> (<i>bool</i>) -- If the file creation registry is for a temp or permanent save.</li> <li><b>*files</b> -- file paths (str) to be registered</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 
<dd><b>certbot.errors.ReverterError</b> -- If call does not contain necessary parameters or if the file creation is unable to be registered.</dd>
</dl>

<dl> 
<dt><b>register_undo_command(temporary: bool, command: Iterable[str]) -&gt; None</b></dt> 
<dd>Register a command to be run to undo actions taken. <p><b>Warning:</b></p> </dd>
</dl> <p>This function does not enforce order of operations in terms of file modification vs. command registration. All undo commands are run first before all normal files are reverted to their previous state. If you need to maintain strict order, you may create checkpoints before and after the the command registration. This function may be improved in the future based on demand.</p>
<dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>temporary</b> (<i>bool</i>) -- Whether the command should be saved in the IN_PROGRESS or TEMPORARY checkpoints.</li> <li><b>command</b> (<i>list</i><i> of </i><i>str</i>) -- Command to be run.</li>
</ul>

<dl> 
<dt><b>recovery_routine() -&gt; None</b></dt> 
<dd>Revert configuration to most recent finalized checkpoint. <p>Remove all changes (temporary and permanent) that have not been finalized. This is useful to protect against crashes and other execution interruptions.</p> </dd>
</dl> <dl> 
<dt><b>Raises</b></dt> 
<dd><b>.errors.ReverterError</b> -- If unable to recover the configuration</dd>
</dl>

<dl> 
<dt><b>finalize_checkpoint(title: str) -&gt; None</b></dt> 
<dd>Finalize the checkpoint. <p>Timestamps and permanently saves all changes made through the use of <b>add_to_checkpoint()</b> and <b>register_file_creation()</b></p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>title</b> (<i>str</i>) -- Title describing checkpoint</dd> 
<dt><b>Raises</b></dt> 
<dd><b>certbot.errors.ReverterError</b> -- when the checkpoint is not able to be finalized.</dd>
</dl>
<h3>certbot.util module</h3>
<p>Utilities for all Certbot.</p> <dl> 
<dt><b>class certbot.util.Key(file: str | None, pem: bytes)</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Container for an optional file path and contents for a PEM-formated private key.</p> </dd>
</dl> <dl> 
<dt><b>file: str | None</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>pem: bytes</b></dt> 
<dd>Alias for field number 1</dd>
</dl>
<dl> 
<dt><b>class certbot.util.CSR(file: str | None, data: bytes, form: str)</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Container for an optional file path and contents for a PEM or DER-formatted CSR.</p> </dd>
</dl> <dl> 
<dt><b>file: str | None</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>data: bytes</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>form: str</b></dt> 
<dd>Alias for field number 2</dd>
</dl>
<dl> 
<dt><b>class certbot.util.LooseVersion(version_string: str)</b></dt> 
<dd>Bases: <b>object</b> <p>A version with loose rules, i.e. any given string is a valid version number.</p> <p>but regular comparison is not supported. Instead, the <b>try_risky_comparison</b> method is provided, which may return an error if two LooseVersions are 'incomparible'. For example when integer and string version components are present in the same position.</p> <p>Differences with old distutils.version.LooseVersion: (&lt;https://github.com/python/cpython/blob/v3.10.0/Lib/distutils/version.py#L269&gt;) Most version comparisons should give the same result. However, if a version has multiple trailing zeroes, not all of them are used in the comparison. This ensure that, for example, &quot;2.0&quot; and &quot;2.0.0&quot; are equal.</p> </dd>
</dl> <dl> 
<dt><b>try_risky_comparison(other: LooseVersion) -&gt; int</b></dt> 
<dd>Compares the LooseVersion to another value. <p>If the other value is another LooseVersion, the version components are compared. Otherwise, an exception is raised.</p> <p>Comparison is performed element-wise. If the version components being compared are of different types, the two versions are considered incompatible. Otherwise, if either of the components is not equal to the other, less or greater is returned based on the comparison's result. In case the two versions are of different lengths, some elements in the longer version have not yet been compared. If these are all equal to zero, the two versions are equal. Otherwise, the longer version is greater.</p> <p>If the two versions are incompatible, an exception is raised. Otherwise, the returned integer indicates the result of the comparison. If self == other, 0 is returned. If self &gt; other, 1 is returned. If self &lt; other -1 is returned.</p> <p>Examples: Equality: - LooseVersion('1.0').try_risky_comparison(LooseVersion('1.0')) -&gt; 0 - LooseVersion('2.0.0a').try_risky_comparison(LooseVersion('2.0.0a')) -&gt; 0 Inequality: - LooseVersion('2.0.0').try_risky_comparison(LooseVersion('1.0')) -&gt; 1 - LooseVersion('1.0.1').try_risky_comparison(LooseVersion('2.0a')) -&gt; -1 Incomparability: - LooseVersion('1a').try_risky_comparison(LooseVersion('1.0')) -&gt; ValueError</p> </dd>
</dl>
<dl> 
<dt><b>certbot.util.env_no_snap_for_external_calls() -&gt; dict[str, str]</b></dt> 
<dd>When Certbot is run inside a Snap, certain environment variables are modified. But Certbot sometimes calls out to external programs, since it uses classic confinement. When we do that, we must modify the env to remove our modifications so it will use the system's libraries, since they may be incompatible with the versions of libraries included in the Snap. For example, apachectl, Nginx, and anything run from inside a hook should call this function and pass the results into the <b>env</b> argument of <b>subprocess.Popen</b>.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>A modified copy of os.environ ready to pass to Popen</dd> 
<dt><b>Return type</b></dt> 
<dd>dict</dd>
</dl>
<dl> 
<dt><b>certbot.util.run_script(params: list[str], log: ~typing.Callable[[str], None] = &lt;bound method Logger.error of &lt;Logger certbot.util (WARNING)&gt;&gt;) -&gt; tuple[str, str]</b></dt> 
<dd>Run the script with the given params.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>params</b> (<i>list</i>) -- List of parameters to pass to subprocess.run</li> <li><b>log</b> (<i>callable</i>) -- Logger method to use for errors</li>
</ul>
<dl> 
<dt><b>certbot.util.exe_exists(exe: str) -&gt; bool</b></dt> 
<dd>Determine whether path/name refers to an executable.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>exe</b> (<i>str</i>) -- Executable path or name</dd> 
<dt><b>Returns</b></dt> 
<dd>If exe is a valid executable</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.util.lock_dir_until_exit(dir_path: str) -&gt; None</b></dt> 
<dd>Lock the directory at dir_path until program exit.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>dir_path</b> (<i>str</i>) -- path to directory</dd> 
<dt><b>Raises</b></dt> 
<dd><b>errors.LockError</b> -- if the lock is held by another process</dd>
</dl>
<dl> 
<dt><b>certbot.util.set_up_core_dir(directory: str, mode: int, strict: bool) -&gt; None</b></dt> 
<dd>Ensure directory exists with proper permissions and is locked.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>directory</b> (<i>str</i>) -- Path to a directory.</li> <li><b>mode</b> (<i>int</i>) -- Directory mode.</li> <li><b>strict</b> (<i>bool</i>) -- require directory to be owned by current user</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.errors.LockError</b> -- if the directory cannot be locked</li> <li><b>.errors.Error</b> -- if the directory cannot be made or verified</li>
</ul>
<dl> 
<dt><b>certbot.util.make_or_verify_dir(directory: str, mode: int = 493, strict: bool = False) -&gt; None</b></dt> 
<dd>Make sure directory exists with proper permissions.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>directory</b> (<i>str</i>) -- Path to a directory.</li> <li><b>mode</b> (<i>int</i>) -- Directory mode.</li> <li><b>strict</b> (<i>bool</i>) -- require directory to be owned by current user</li>
</ul>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <ul> <li><b>.errors.Error</b> -- if a directory already exists, but has wrong permissions or owner</li> <li><b>OSError</b> -- if invalid or inaccessible file names and paths, or other arguments that have the correct type, but are not accepted by the operating system.</li>
</ul>
<dl> 
<dt><b>certbot.util.safe_open(path: str, mode: str = 'w', chmod: int | None = None) -&gt; IO</b></dt> 
<dd>Safely open a file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<i>str</i>) -- Path to a file.</li> <li><b>mode</b> (<i>str</i>) -- Same os <b>mode</b> for <b>open</b>.</li> <li><b>chmod</b> (<i>int</i>) -- Same as <b>mode</b> for <b>filesystem.open</b>, uses Python defaults if <b>None</b>.</li>
</ul>
<dl> 
<dt><b>certbot.util.unique_file(path: str, chmod: int = 511, mode: str = 'w') -&gt; tuple[IO, str]</b></dt> 
<dd>Safely finds a unique file.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<i>str</i>) -- path/filename.ext</li> <li><b>chmod</b> (<i>int</i>) -- File mode</li> <li><b>mode</b> (<i>str</i>) -- Open mode</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of file object and file name</dd>
</dl>
<dl> 
<dt><b>certbot.util.unique_lineage_name(path: str, filename: str, chmod: int = 420, mode: str = 'w') -&gt; tuple[IO, str]</b></dt> 
<dd>Safely finds a unique file using lineage convention.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>path</b> (<i>str</i>) -- directory path</li> <li><b>filename</b> (<i>str</i>) -- proposed filename</li> <li><b>chmod</b> (<i>int</i>) -- file mode</li> <li><b>mode</b> (<i>str</i>) -- open mode</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>tuple of file object and file name (which may be modified from the requested one by appending digits to ensure uniqueness)</dd> 
<dt><b>Raises</b></dt> 
<dd><b>OSError</b> -- if writing files fails for an unanticipated reason, such as a full disk or a lack of permission to write to specified location.</dd>
</dl>
<dl> 
<dt><b>certbot.util.safely_remove(path: str) -&gt; None</b></dt> 
<dd>Remove a file that may not exist.</dd>
</dl><dl> 
<dt><b>certbot.util.get_filtered_names(all_names: set[str]) -&gt; set[str]</b></dt> 
<dd>Removes names that aren't considered valid by Let's Encrypt.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>all_names</b> (<i>set</i>) -- all names found in the configuration</dd> 
<dt><b>Returns</b></dt> 
<dd>all found names that are considered valid by LE</dd> 
<dt><b>Return type</b></dt> 
<dd>set</dd>
</dl>
<dl> 
<dt><b>certbot.util.get_os_info() -&gt; tuple[str, str]</b></dt> 
<dd>Get OS name and version</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>(os_name, os_version)</dd> 
<dt><b>Return type</b></dt> 
<dd><b>tuple</b> of <b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.util.get_os_info_ua() -&gt; str</b></dt> 
<dd>Get OS name and version string for User Agent</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>os_ua</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.util.get_systemd_os_like() -&gt; list[str]</b></dt> 
<dd>Get a list of strings that indicate the distribution likeness to other distributions.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 
<dd>List of distribution acronyms</dd> 
<dt><b>Return type</b></dt> 
<dd><b>list</b> of <b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.util.get_var_from_file(varname: str, filepath: str = '/etc/os-release') -&gt; str</b></dt> 
<dd>Get single value from a file formatted like systemd /etc/os-release</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>varname</b> (<i>str</i>) -- Name of variable to fetch</li> <li><b>filepath</b> (<i>str</i>) -- File path of os-release file</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>requested value</dd> 
<dt><b>Return type</b></dt> 
<dd><b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.util.get_python_os_info(pretty: bool = False) -&gt; tuple[str, str]</b></dt> 
<dd>Get Operating System type/distribution and major version using python platform module</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>pretty</b> (<i>bool</i>) -- If the returned OS name should be in longer (pretty) form</dd> 
<dt><b>Returns</b></dt> 
<dd>(os_name, os_version)</dd> 
<dt><b>Return type</b></dt> 
<dd><b>tuple</b> of <b>str</b></dd>
</dl>
<dl> 
<dt><b>certbot.util.safe_email(email: str) -&gt; bool</b></dt> 
<dd>Scrub email address before using it.</dd>
</dl><dl> 
<dt><b>class certbot.util.DeprecatedArgumentAction(option_strings, dest, nargs=None, const=None, default=None, type=None, choices=None, required=False, help=None, metavar=None, deprecated=False)</b></dt> 
<dd>Bases: <b>Action</b> <p>Action to log a warning when an argument is used.</p> </dd>
</dl><dl> 
<dt><b>certbot.util.add_deprecated_argument(add_argument: Callable[[...], None], argument_name: str, nargs: str | int) -&gt; None</b></dt> 
<dd>Adds a deprecated argument with the name argument_name. <p>Deprecated arguments are not shown in the help. If they are used on the command line, a warning is shown stating that the argument is deprecated and no other action is taken.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>add_argument</b> (<i>callable</i>) -- Function that adds arguments to an argument parser/group.</li> <li><b>argument_name</b> (<i>str</i>) -- Name of deprecated argument.</li> <li><b>nargs</b> -- Value for nargs when adding the argument to argparse.</li>
</ul>
<dl> 
<dt><b>certbot.util.enforce_le_validity(domain: str) -&gt; str</b></dt> 
<dd>Checks that Let's Encrypt will consider domain to be valid.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domain</b> (<b>str</b>) -- FQDN to check</dd> 
<dt><b>Returns</b></dt> 
<dd>The domain cast to <b>str</b>, with ASCII-only contents</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ConfigurationError</b> -- for invalid domains and cases where Let's Encrypt currently will not issue certificates</dd>
</dl>
<dl> 
<dt><b>certbot.util.enforce_domain_sanity(domain: str | bytes) -&gt; str</b></dt> 
<dd>Method which validates domain value and errors out if the requirements are not met.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domain</b> (<b>str</b> or <b>bytes</b>) -- Domain to check</dd> 
<dt><b>Raises</b></dt> 
<dd><b>ConfigurationError</b> -- for invalid domains and cases where Let's Encrypt currently will not issue certificates</dd> 
<dt><b>Returns</b></dt> 
<dd>The domain cast to <b>str</b>, with ASCII-only contents</dd> 
<dt><b>Return type</b></dt> 
<dd>str</dd>
</dl>
<dl> 
<dt><b>certbot.util.is_ipaddress(address: str) -&gt; bool</b></dt> 
<dd>Is given address string form of IP(v4 or v6) address?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>address</b> (<b>str</b>) -- address to check</dd> 
<dt><b>Returns</b></dt> 
<dd>True if address is valid IP address, otherwise return False.</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.util.is_wildcard_domain(domain: str | bytes) -&gt; bool</b></dt> 
<dd>&quot;Is domain a wildcard domain?</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>domain</b> (<b>bytes</b> or <b>str</b>) -- domain to check</dd> 
<dt><b>Returns</b></dt> 
<dd>True if domain is a wildcard, otherwise, False</dd> 
<dt><b>Return type</b></dt> 
<dd>bool</dd>
</dl>
<dl> 
<dt><b>certbot.util.is_staging(srv: str) -&gt; bool</b></dt> 
<dd>Determine whether a given ACME server is a known test / staging server.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>srv</b> (<i>str</i>) -- the URI for the ACME server</dd> 
<dt><b>Returns</b></dt> 
<dd>True iff srv is a known test / staging server</dd> 
<dt><b>Rtype bool</b></dt> 

</dl>
<dl> 
<dt><b>certbot.util.atexit_register(func: Callable, *args: Any, **kwargs: Any) -&gt; None</b></dt> 
<dd>Sets func to be called before the program exits. <p>Special care is taken to ensure func is only called when the process that first imports this module exits rather than any child processes.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>func</b> (<i>function</i>) -- function to be called in case of an error</dd>
</dl>
<dl> 
<dt><b>certbot.util.parse_loose_version(version_string: str) -&gt; list[int | str]</b></dt> 
<dd>Parses a version string into its components. This code and the returned tuple is based on the now deprecated distutils.version.LooseVersion class from the Python standard library. Two LooseVersion classes and two lists as returned by this function should compare in the same way. See &lt;https://github.com/python/cpython/blob/v3.10.0/Lib/distutils/version.py#L205-L347&gt;. :param str version_string: version string :returns: list of parsed version string components :rtype: list</dd>
</dl><ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>Certbot</p> <h2>Copyright</h2>
<p>2014-2018 - The Certbot software and documentation are licensed under the Apache 2.0 license as described at https://eff.org/cb-license.</p>
