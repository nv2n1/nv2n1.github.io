---
title: "tang(8)"
name: "tang"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tang/"
description: "tang – Network-Based Cryptographic Binding Server"
---

<p>tang – Network-Based Cryptographic Binding Server</p> <h2>OVERVIEW</h2>
<p>Tang is a service for binding cryptographic keys to network presence. It offers a secure, stateless, anonymous alternative to key escrow services.</p>
<p>The Tang project arose as a tool to help the automation of decryption. Existing mechanisms predominantly use key escrow systems where a client encrypts some data with a symmetric key and stores the symmetric key in a remote server for later retrieval. The desired goal of this setup is that the client can automatically decrypt the data when it is able to contact the escrow server and fetch the key.</p>
<p>However, escrow servers have many additional requirements, including authentication (so that clients can’t get keys they aren’t supposed to have) and transport encryption (so that attackers listening on the network can’t eavesdrop on the keys in transit).</p>
<p>Tang avoids this complexity. Instead of storing a symmetric key remotely, the client performs an asymmetric key exchange with the Tang server. Since the Tang server doesn’t store or transport symmetric keys, neither authentication nor encryption are required. Thus, Tang is completely stateless and zero-configuration. Further, clients can be completely anonymous.</p>
<p>Tang does not provide a client. But it does export a simple REST API and it transfers only standards compliant JSON Object Signing and Encryption (JOSE) objects, allowing you to create your own clients using off the shelf components. For an off-the-shelf automated encryption framework with support for Tang, see the Clevis project. For the full technical details of the Tang protocol, see the Tang project’s homepage.</p> <h2>GETTING STARTED</h2>
<p>Getting a Tang server up and running is simple:</p>
 <pre>$ sudo systemctl enable tangd.socket --now</pre> <p>That’s it. The server is now running with a fresh set of cryptographic keys and will automatically start on the next reboot.</p> <h2>CONFIGURATION</h2>
<p>Tang intends to be a minimal network service and therefore does not have any configuration. To adjust the network settings, you can override the <b>tangd.socket</b> unit file using the standard systemd mechanisms. See <i></i><b>systemd.unit</b><i>(5)</i><b> &lt;systemd.unit.5.adoc&gt;</b> <b>and</b> <b></b><i></i><b>systemd.socket</b><i>(5)</i><b> &lt;systemd.socket.5.adoc&gt;</b> <b>for more information.</b></p> <h2>STANDALONE OR VIA SYSTEMD</h2>
<p>The Tang server can be run via systemd socket activation or standalone when the parameter <b>-l</b> is passed. The default port used is 9090 and can be changed with the <b>-p</b> option.</p>
 <pre>tang -l -p 9090</pre> <h2>ENDPOINT</h2>
<p>The Tang server can be provided an endpoint. This endpoint will act as a prefix for the URL to be accessed by the client. This endpoint can be specified with the <b>-e</b> option.</p>
 <pre>tang -l -p 9090 -e this/is/an/endpoint</pre> <p>When endpoint is specified, the endpoint will be prepended to the normal adv/rec URL. If no endpoint is provided, and assuming port 9090 is used, Tang server will listen on next URLs:</p>
 <pre>http://localhost:9090/adv (GET)
http://localhost:9090/rec (POST)</pre> <p>If endpoint is provided, and assuming endpoint is /this/is/an/endpoint/, and assuming also port 9090 is used, Tang server will listen on next URLs:</p>
 <pre>http://localhost:9090/this/is/an/endpoint/adv (GET)
http://localhost:9090/this/is/an/endpoint/rec (POST)</pre> <h2>KEY ROTATION</h2>
<p>In order to preserve the security of the system over the long run, you need to periodically rotate your keys. The precise interval at which you should rotate depends upon your application, key sizes and institutional policy. For some common recommendations, see: <i></i> &lt;https://www.keylength.com&gt;.</p>
<p>There is a convenience script to deal with this. See <i></i><b>tangd-rotate-keys</b><i>(1)</i><b> &lt;tangd-rotate-keys.1.adoc&gt;</b> <b>for more information.</b> <b>This can also be performed manually as described below.</b></p>
<p>To rotate keys, first we need to generate new keys in the key database directory. This is typically <b>/var/db/tang</b>. For example, you can create new signature and exchange keys with the following commands:</p>
 <pre># DB=/var/db/tang
# jose jwk gen -i '{&quot;alg&quot;:&quot;ES512&quot;}' -o $DB/new_sig.jwk
# jose jwk gen -i '{&quot;alg&quot;:&quot;ECMR&quot;}' -o $DB/new_exc.jwk</pre> <p>Next, rename the old keys to have a leading <b>.</b> in order to hide them from advertisement:</p>
 <pre># mv $DB/old_sig.jwk $DB/.old_sig.jwk
# mv $DB/old_exc.jwk $DB/.old_exc.jwk</pre> <p>Tang will immediately pick up all changes. No restart is required.</p>
<p>At this point, new client bindings will pick up the new keys and old clients can continue to utilize the old keys. Once you are sure that all the old clients have been migrated to use the new keys, you can remove the old keys. Be aware that removing the old keys while clients are still using them can result in data loss. You have been warned.</p> <h2>HIGH PERFORMANCE</h2>
<p>The Tang protocol is extremely fast. However, in the default setup we use systemd socket activation to start one process per connection. This imposes a performance overhead. For most deployments, this is still probably quick enough, given that Tang is extremely lightweight. But for larger deployments, greater performance can be achieved.</p>
<p>Our recommendation for achieving higher throughput is to proxy traffic to Tang through your existing web services using a connection pool. Since there is one process per connection, keeping a number of connections open in this setup will enable effective parallelism since there are no internal locks in Tang.</p>
<p>For Apache, this is possible using the <b>ProxyPass</b> directive of the <b>mod_proxy</b> module.</p> <h2>HIGH AVAILABILITY</h2>
<p>Tang provides two methods for building a high availability deployment.</p>

<p>1.Client redundancy (recommended)</p>

<p>2.Key sharing with DNS round-robin</p>
<p>While it may be tempting to share keys between Tang servers, this method should be avoided. Sharing keys increases the risk of key compromise and requires additional automation infrastructure.</p>
<p>Instead, clients should be coded with the ability to bind to multiple Tang servers. In this setup, each Tang server will have its own keys and clients will be able to decrypt by contacting a subset of these servers.</p>
<p>Clevis already supports this workflow through its <b>sss</b> plugin.</p>
<p>However, if you still feel that key sharing is the right deployment strategy, Tang will do nothing to stop you. Just (securely!) transfer all the contents of the database directory to all your servers. Make sure you don’t forget the unadvertised keys! Then set up DNS round-robin so that clients will be load balanced across your servers.</p> <h2>COMMANDS</h2>
<p>The Tang server provides no public commands.</p> <h2>AUTHOR</h2>
<p>Nathaniel McCallum <i></i> &lt;npmccallum@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><i></i><b>systemd.unit</b><i>(5)</i><b> &lt;systemd.unit.5.adoc&gt;,</b> <b></b><i></i><b>systemd.socket</b><i>(5)</i><b> &lt;systemd.socket.5.adoc&gt;,</b> <b></b><i></i><b>jose-jwk-gen</b><i>(1)</i><b> &lt;jose-jwk-gen.1.adoc&gt;,</b> <b></b><i></i><b>tang-show-keys</b><i>(1)</i><b> &lt;tang-show-keys.1.adoc&gt;,</b> <b></b><i></i><b>tangd-rotate-keys</b><i>(1)</i><b> &lt;tangd-rotate-keys.1.adoc&gt;</b></p> <h2>FURTHER READING</h2>
<p>•Clevis : <i></i> &lt;https://github.com/latchset/clevis&gt;</p>

<p>•Tang : <i></i> &lt;https://github.com/latchset/tang&gt;</p>

<p>•JOSE : <i></i> &lt;https://datatracker.ietf.org/wg/jose/charter/&gt;</p>

<p>•mod_proxy : <i></i> &lt;https://httpd.apache.org/docs/2.4/mod/mod_proxy.html&gt;</p>
