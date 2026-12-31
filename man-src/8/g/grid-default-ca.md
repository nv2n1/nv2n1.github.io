---
title: "grid-default-ca(8)"
name: "grid-default-ca"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grid-default-ca/"
description: "grid-default-ca – Select default CA for certificate requests"
---

<p>grid-default-ca – Select default CA for certificate requests</p> <h2>SYNOPSIS</h2>
<p>grid-default-ca -help | -h | -usage | -u | -version | -versions</p><p>grid-default-ca [-ca CA-HASH | -list ] [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-default-ca</b> program sets the default certificate authority to use when the <b>grid-cert-request</b> script is run. The CA’s certificate, configuration, and signing policy must be installed in the trusted certificate directory to be able to request certificates from that CA. Note that some CAs have different policies and use other tools to handle certificate requests. Please consult your CA’s support staff if you unsure. The <b>grid-default-ca</b> is designed to work with CAs implemented using the <b>globus_simple_ca</b> package.</p>
<p>By default, the <b>grid-default-ca</b> program displays a list of installed CA certificates and the prompts the user for which one to set as the default. If invoked with the <i>-list</i> command-line option, <b>grid-default-ca</b> will print the list and not prompt nor set the default CA. If invoked with the <i>-ca</i> option, it will not list or prompt, but set the default CA to the one with the hash that matches the <i>CA-HASH</i> argument to that option. If <b>grid-default-ca</b> is used to set the default CA, the caller of this program must have write permissions to the trusted certificate directory.</p>
<p>The <b>grid-default-ca</b> program sets the CA in the one of the grid security directories. It looks in the directory named by the GRID_SECURITY_DIR environment, the X509_CERT_DIR environment, /etc/grid-security and $GLOBUS_LOCATION/share/certificates.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-default-ca</b> are:</p>
<p><b>-help, -h, -usage, -u</b></p>
<p>Display the command-line options to <b>grid-default-ca</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-default-ca</b> command. The second form includes more details.</p>
<p><b>-dir </b><b></b><i>CA-DIRECTORY</i></p>
<p>Use the trusted certificate directory named by <i>CA-DIRECTORY</i> instead of the default.</p>
<p><b>-list</b></p>
<p>Instead of changing the default CA, print out a list of all available CA certificates in the trusted certificate directory.</p>
<p><b>-ca </b><b></b><i>CA-HASH</i></p>
<p>Set the default CA without displaying the list of choices or prompting. The CA file named by <i>CA-HASH</i> must exist.</p> <h2>EXAMPLES</h2>
<p>List the contents of the trusted certificate directory that contain the string Example:</p>
 <pre>% grid-default-ca | grep Example
15) cd1186ff -  /DC=org/DC=Example/DC=Grid/CN=Example CA</pre> <p>Choose that CA as the default:</p>
 <pre>% grid-default-ca -ca cd1186ff
setting the default CA to: /DC=org/DC=Example/DC=Grid/CN=Example CA
linking /etc/grid-security/certificates/grid-security.conf.cd1186ff to
        /etc/grid-security/certificates/grid-security.conf
linking /etc/grid-security/certificates/grid-host-ssl.conf.cd1186ff  to
        /etc/grid-security/certificates/grid-host-ssl.conf
linking /etc/grid-security/certificates/grid-user-ssl.conf.cd1186ff  to
        /etc/grid-security/certificates/grid-user-ssl.conf
...done.</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-default-ca</b>: <b>GRID_SECURITY_DIRECTORY</b>:: Path to the default trusted certificate directory. <b>X509_CERT_DIR</b>:: Path to the default trusted certificate directory. <b>GLOBUS_LOCATION</b>:: Path to the Grid Community Toolkit installation directory.</p> <h2>BUGS</h2>
<p>The <b>grid-default-ca</b> program displays CAs from all of the directories in its search list; however, <b>grid-cert-request</b> only uses the first which contains a grid security configuration.</p>
<p>The <b>grid-default-ca</b> program may display the same CA multiple times if it is located in multiple directories in its search path. However, it does not provide any information about which one would actually be used by the <b>grid-cert-request</b> command.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grid-cert-request/">grid-cert-request</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
