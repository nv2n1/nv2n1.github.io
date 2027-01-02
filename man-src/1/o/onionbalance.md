---
title: "onionbalance(1)"
name: "onionbalance"
section: "1"
letter: "o"
url: "/docs/linux/man/1-onionbalance/"
description: "Onionbalance – an Onion Service descriptor publisher that works as a load balancer"
---

<p>Onionbalance – an Onion Service descriptor publisher that works as a load balancer</p> <h2>SYNOPSIS</h2>
<pre><code>onionbalance [-h] [–hs-version {v3}] [-i IP] [-p PORT] [-s SOCKET] [-c CONFIG] [-v VERBOSITY] [–version] [–is-testnet]</code></pre><h2>DESCRIPTION</h2>
<p>Onionbalance allows load balancing Onion Services across multiple backend Tor instances. This way the load of introduction and rendezvous requests gets distributed across multiple hosts.</p>
<p>Onionbalance provides load-balancing while also making Onion Services more resilient and reliable by eliminating single points-of-failure and by protecting the main identity key.</p>
<p>Onionbalance allows for scaling across multiple Onion Service instances with no additional software or Tor modifications necessary on the Onion Service instance.</p> <h2>FULL INVOCATION</h2>
<dl> 
 
<dd> <pre>onionbalance [-h] [--hs-version {v3}] [-i IP] [-p PORT] [-s SOCKET]
                    [-c CONFIG] [-v VERBOSITY] [--version] [--is-testnet]
onionbalance distributes the requests for a Tor hidden services across
multiple Tor instances.
options:
  -h, --help            show this help message and exit
  --hs-version {v3}     Onion service version (only v3 is supported)
  -i, --ip IP           Tor controller IP address (default: 127.0.0.1).
  -p, --port PORT       Tor controller port (default: 9051).
  -s, --socket SOCKET   Tor unix domain control socket location (default:
                        /var/run/tor/control).
  -c, --config CONFIG   Config file location (default: config.yaml).
  -v, --verbosity VERBOSITY
                        Minimum verbosity level for logging. Available in
                        ascending order: debug, info, warning, error,
                        critical) (default: info).
  --version             show program's version number and exit
  --is-testnet          Is this onionbalance on a test net? (Default: no)
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The onionbalance-config(1) tool is the fastest way to generate the necessary keys and config files to get your onion service up and running.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>This is a sample configuration file that can be adapted:</p>
<dl> 
 
<dd> <pre># Onion Load Balancer Config File example
#
# Each Onion Service key line should be associated with a list of 0 or more
# instances which contain the onion address of the load balancing backend
# service.
services:
- instances: # web
  - address: wmilwokvqistssclrjdi5arzrctn6bznkwmosvfyobmyv2fc3idbpwyd.onion
    name: web1
  - address: fp32xzad7wlnpd4n7jltrb3w3xyj23ppgsnuzhhkzlhbt5337aw2joad.onion
    name: web2
  key: lsainlbvqg6obox2xkcmlv65rlctarxzuzod4juicfj6cstmoimkxyyd.key
- instances: # irc
  - address: drdoqmg4p43tbtoqxuxs2ax2vgfpetqtvgnpdugh5b2i7f7zxrzvy7id.key
    name: irc1
  - address: u6uoeftsysttxeheyxtgdxssnhutmoo2y2rw6igh5ez4hpxaz4dap7ad.onion
    name: irc2
  key: 6kjmifbfmd2232gpsu7am2psp2ydennc4zhq53zcwlirps5jmpnaikyd.key
    </pre> </dd>
</dl>
<p>The services section of the configuration file contains a list of main Onion Services that Onionbalance is responsible for.</p>
<p>Each key option specifies the location of the private key for the onion service. This main private key determines the address that users will use to access your onion service. This private key must be kept secure.</p>
<p>The location of the private key is evaluated as an absolute path, or relative to the configuration file location.</p>
<p>You can use existing Tor onion service private key with Onionbalance to keep your onion address.</p>
<p>Each backend Tor onion service instance is listed by its unique onion address in the instances list.</p>
<dl> 
<dt>NOTE:</dt> 
<dd>You can replace backend instance keys if they get lost or compromised. Simply start a new backend onion service under a new key and replace the address in the config file.</dd>
</dl>
<p>If you have used the onionbalance-config tool you can simply use the generated config file from config/config.yaml.</p>
<dl> 
<dt>NOTE:</dt> 
<dd>By default onionbalance will search for a config.yaml file in the current working directory.</dd>
</dl> <h2>FILES</h2>
<p>Onionbalance requires the following files:</p>
<dl> 
<dt>config.yaml</dt> 
<dd>This is the configuration file that is used by the Onionbalance management server.</dd> 
<dt>ONION_ADDRESS.key</dt> 
<dd>Each service instance have a private key, which will be derived into the public address and identity for the Onion Service. Each private key file is named after the .onion address, so ONION_ADDRESS.key will be actually like dpkhemrbs3oiv2fww5sxs6r2uybczwijzfn2ezy2osaj7iox7kl7nhad.key. It is essential that you keep this file secure.</dd>
</dl>
<p>By default, onionbalance search for these files in the current directory where it was invoked.</p>
<p>The actual folder can be explicitly set by invoking onionbalance with the -c flag.</p>
<p>When running the system-wide service, this folder is automatically set to /etc/onionbalance.</p> <h2>RUNNING</h2>
<p>You can start the Onionbalance management server once all of your backend onion service instances are running.</p>
<p>You will need to create a configuration file which list the backend onion services and the location of your hidden service keys.</p>
<dl> 
 
<dd> <pre>$ onionbalance -c config.yaml
    </pre> </dd>
</dl>
<p>or</p>
<dl> 
 
<dd> <pre>$ sudo service onionbalance start
    </pre> </dd>
</dl>
<p>The management server must be left running to publish new descriptors for your onion service: in about 10 minutes you should have a fully functional onionbalance setup.</p>
<dl> 
<dt>NOTE:</dt> 
<dd>Multiple Onionbalance management servers can be run simultaneously with the same main private key and configuration file to provide redundancy.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>ONIONBALANCE_CONFIG</dt> 
<dd>Override the location for the Onionbalance configuration file.</dd> 
<dt>ONIONBALANCE_LOG_LEVEL</dt> 
<dd>Specify the minimum verbosity of log messages to output. All log messages equal or higher the the specified log level are output. The available log levels are the same as the --verbosity command line option.</dd> 
<dt>ONIONBALANCE_STATUS_SOCKET_LOCATION</dt> 
<dd>The Onionbalance service creates a Unix domain socket which provides real-time information about the currently loaded service and descriptors. This option can be used to change the location of this domain socket. (default: /var/run/onionbalance/control)</dd> 
<dt>ONIONBALANCE_TOR_CONTROL_SOCKET</dt> 
<dd>The location of the Tor unix domain control socket. Onionbalance will attempt to connect to this control socket first before falling back to using a control port connection. (default: /var/run/tor/control)</dd>
</dl> <h2>EXIT STATUS</h2>
<p>Onionbalance is meant to be kept running in the background.</p>
<p>In case of unrecoverable errors, the exit status is 1. Otherwise, the exit status is 0.</p> <h2>LIMITATIONS</h2>
<p>Onionbalance currently has the following limitations:</p>
<dl> 
<dt>1.</dt> 
<dd>Only supports the legacy C Tor implementation.</dd> 
<dt>2.</dt> 
<dd>Currently does not work along Tor’s Proof of Work (PoW) defense for Onion Services.</dd> 
<dt>3.</dt> 
<dd>For other limitations, check the list of issues available at the Onionbalance source code repository and the online documentation.</dd>
</dl> <h2>AUTHOR</h2>
<p>George Kadianakis, Donncha O’Cearbhaill, Silvio Rhatto &lt;rhatto@torproject.org&gt;</p> <h2>SEE ALSO</h2>
<p>The <i>docs/</i> folder distributed with Onionbalance contains the full documentation, which should also be available at &lt;https://onionservices.torproject.org/apps/web/onionbalance/&gt;.</p>
<p>The Onionbalance source code and all documentation may be downloaded from &lt;https://gitlab.torproject.org/tpo/onion-services/onionbalance&gt;.</p> <h2>AUTHORS</h2>
<p>Silvio Rhatto <a href="mailto:rhatto@torproject.org">rhatto@torproject.org</a>.</p>
