---
title: "mosquitto-tls(7)"
name: "mosquitto-tls"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mosquitto-tls/"
description: "mosquitto-tls – Configure SSL/TLS support for Mosquitto"
---

<p>mosquitto-tls – Configure SSL/TLS support for Mosquitto</p> <h2>DESCRIPTION</h2>
<p><b>mosquitto</b> provides SSL support for encrypted network connections and authentication. This manual describes how to create the files needed.</p>

<p><br/>
<b>Note</b>
</p><p>It is important to use different certificate subject parameters for your CA, server and clients. If the certificates appear identical, even though generated separately, the broker/client will not be able to distinguish between them and you will experience difficult to diagnose errors.</p>
 <h2>GENERATING CERTIFICATES</h2>
<p>The sections below give the openssl commands that can be used to generate certificates, but without any context. The asciicast at <b>https://asciinema.org/a/201826</b> gives a full run through of how to use those commands.</p> <h2>CERTIFICATE AUTHORITY</h2>
<p>Generate a certificate authority certificate and key.</p>

<p>•openssl req -new -x509 -days &lt;duration&gt; -extensions v3_ca -keyout ca.key -out ca.crt</p> <h2>SERVER</h2>
<p>Generate a server key.</p>

<p>•openssl genrsa -aes256 -out server.key 2048</p>
<p>Generate a certificate signing request to send to the CA.</p>

<p>•openssl req -out server.csr -key server.key -new</p>

<p><br/>
<b>Note</b>
</p><p>When prompted for the CN (Common Name), please enter either your server (or broker) hostname or domain name.</p>
 <p>Send the CSR to the CA, or sign it with your CA key:</p>

<p>•openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out server.crt -days &lt;duration&gt;</p> <h2>CLIENT</h2>
<p>Generate a client key.</p>

<p>•openssl genrsa -aes256 -out client.key 2048</p>
<p>Generate a certificate signing request to send to the CA.</p>

<p>•openssl req -out client.csr -key client.key -new</p>
<p>Send the CSR to the CA, or sign it with your CA key:</p>

<p>•openssl x509 -req -in client.csr -CA ca.crt -CAkey ca.key -CAcreateserial -out client.crt -days &lt;duration&gt;</p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
