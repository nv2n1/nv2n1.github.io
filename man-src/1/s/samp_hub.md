---
title: "samp_hub(1)"
name: "samp_hub"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samp_hub/"
description: "samp_hub – SAMP Hub Server"
---

<p>samp_hub – SAMP Hub Server</p> <h2>DESCRIPTION</h2>
<p>usage: samp_hub [-h] [-k CODE] [-d ADDR] [-p PORT] [-f FILE] [-w]</p>
<dl> 
<dt>[-P SIZE] [-t SECONDS] [-c SECONDS] [-L LEVEL] [-O FILE]</dt> 
<dd>[-l LABEL] [-m] [-s] [-C FILE] [-K FILE] [--cert-reqs STRING] [--ca-certs FILE] [--ssl-version STRING]</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-k</b> CODE, <b>--secret</b> CODE</dt> 
<dd>custom secret code.</dd> 
<dt><b>-d</b> ADDR, <b>--addr</b> ADDR</dt> 
<dd>listening address (or IP).</dd> 
<dt><b>-p</b> PORT, <b>--port</b> PORT</dt> 
<dd>listening port number.</dd> 
<dt><b>-f</b> FILE, <b>--lockfile</b> FILE</dt> 
<dd>custom lockfile.</dd> 
<dt><b>-w</b>, <b>--no-web-profile</b></dt> 
<dd>run the Hub disabling the Web Profile.</dd> 
<dt><b>-P</b> SIZE, <b>--pool-size</b> SIZE</dt> 
<dd>the socket connections pool size.</dd>
</dl> <h3>Timeout group:</h3>
<dl> 
 
<dd>Special options to setup hub and client timeouts.It contains a set of special options that allows one to set up the Hub and clients inactivity timeouts, that is the Hub or client inactivity time interval after which the Hub shuts down or unregisters the client. Notification of samp.hub.disconnect MType is sent to the clients forcibly unregistered for timeout expiration.</dd>
</dl>
<dl> 
<dt><b>-t</b> SECONDS, <b>--timeout</b> SECONDS</dt> 
<dd>set the Hub inactivity timeout in SECONDS. By default it is set to 0, that is the Hub never expires.</dd> 
<dt><b>-c</b> SECONDS, <b>--client-timeout</b> SECONDS</dt> 
<dd>set the client inactivity timeout in SECONDS. By default it is set to 0, that is the client never expires.</dd>
</dl> <h3>Logging options:</h3>
<dl> 
 
<dd>Additional options which allow one to customize the logging output. By default the SAMP Hub uses the standard output and standard error devices to print out INFO level logging messages. Using the options here below it is possible to modify the logging level and also specify the output files where redirect the logging messages.</dd>
</dl>
<dl> 
<dt><b>-L</b> LEVEL, <b>--log-level</b> LEVEL</dt> 
<dd>set the Hub instance log level (OFF, ERROR, WARNING, INFO, DEBUG).</dd> 
<dt><b>-O</b> FILE, <b>--log-output</b> FILE</dt> 
<dd>set the output file for the log messages.</dd>
</dl> <h3>Advanced group:</h3>
<dl> 
 
<dd>Advanced options addressed to facilitate administrative tasks and allow new non-standard Hub behaviors. In particular the <b>--label</b> options is used to assign a value to hub.label token and is used to assign a name to the Hub instance. The very special <b>--multi</b> option allows one to start a Hub in multi-instance mode. Multi-instance mode is a non-standard Hub behavior that enables multiple contemporaneous running Hubs. Multi-instance hubs place their non-standard lock-files within the &lt;home directory&gt;/.samp-1 directory naming them making use of the format: samp-hub-&lt;PID&gt;-&lt;ID&gt;, where PID is the Hub process ID while ID is an internal ID (integer).</dd>
</dl>
<dl> 
<dt><b>-l</b> LABEL, <b>--label</b> LABEL</dt> 
<dd>assign a LABEL to the Hub.</dd> 
<dt><b>-m</b>, <b>--multi</b></dt> 
<dd>run the Hub in multi-instance mode generating a custom lockfile with a random name.</dd>
</dl> <h3>SSL group:</h3>
<dl> 
 
<dd>Additional options to launch the Hub instance using the Secure Sockets Layer (HTTPS). The <b>--key-file</b> and <b>--cert-file</b> parameters specify optional files which contain a certificate to be used to identify the local side of the connection. Often the private key is stored in the same file as the certificate; in this case, only the <b>--cert-file</b> parameter need be passed. If the private key is stored in a separate file, both parameters must be used. If the private key is stored in the certificate file, it should come before the first certificate in the certificate chain.</dd>
</dl>
<dl> 
<dt><b>-s</b>, <b>--https</b></dt> 
<dd>run the Hub using the Secure Sockets Layer.</dd> 
<dt><b>-C</b> FILE, <b>--cert-file</b> FILE</dt> 
<dd>set the certificate file.</dd> 
<dt><b>-K</b> FILE, <b>--key-file</b> FILE</dt> 
<dd>set the key file. By default this option is ignored, assuming that the private key is stored in the certificate file.</dd> 
<dt><b>--cert-reqs</b> STRING</dt> 
<dd>this option specifies whether a certificate is required from the client side of the connection, and whether it will be validated if provided. It must be one of the three values NONE (certificates ignored, default), OPTIONAL (not required, but validated if provided), or REQUIRED (required and validated). If the value of this option is not NONE, then the <b>--cacerts</b> option must point to a file of CA certificates.</dd> 
<dt><b>--ca-certs</b> FILE</dt> 
<dd>the <b>--ca-certs</b> file contains a set of concatenated &quot;certification authority&quot; certificates, which are used to validate certificates passed from the client end of the connection.</dd> 
<dt><b>--ssl-version</b> STRING</dt> 
<dd>the <b>--ssl-version</b> option specifies which version of the SSL protocol to use. Typically, the server chooses a particular protocol version, and the client must adapt to the server's choice. Most of the versions are not interoperable with the other versions. If not specified the default SSL version is taken from the default in the Python standard `ssl` library for the version of Python that is installed. Other SSL protocol versions are: SSLv2, SSLv3, SSLv23, TLSv1, TLSv1_1, TLSv1_2 but not all of them may be available on all versions of Python.</dd>
</dl>
