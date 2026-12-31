---

title: "grid-change-pass-phrase(1)"
name: "grid-change-pass-phrase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-change-pass-phrase/"
description: "grid-change-pass-phrase – Change the pass phrase of a private key"
---

<p>grid-change-pass-phrase – Change the pass phrase of a private key</p> <h2>SYNOPSIS</h2>
<p>grid-change-pass-phrase -help | -usage | -version | -versions</p><p>grid-change-pass-phrase [-file PRIVATE-KEY]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-change-pass-phrase</b> program changes the pass phrase protecting a private key or PKCS12 bundle containing a private key and certificate. By default, <b>grid-change-pass-phrase</b> uses the <i>X509_USER_KEY</i> environment variable to locate the private key. If that is not set, then it looks for $HOME/.globus/userkey.pem and $HOME/.globus/usercred.p12 in succession. The path to a key can be specified by using the <i>-file</i> command-line option.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-change-pass-phrase</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-change-pass-phrase</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-change-pass-phrase</b> command. The second form includes more details.</p>
<p><b>-file </b><b></b><i>PRIVATE-KEY</i></p>
<p>Change the pass phrase of the private key named by <i>PRIVATE-KEY</i> instead of the default.</p> <h2>EXAMPLES</h2>
<p>Change the pass phrase of the default private key:</p>
 <pre>% grid-change-pass-phrase
Enter pass phrase for /home/juser/.globus/userkey.pem:
writing RSA key
Enter PEM pass phrase: XXXXXXXX
Verifying - Enter PEM pass phrase: XXXXXXXX</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-change-pass-phrase</b>:</p>
<p><b>X509_USER_KEY</b></p>
<p>Path to the default private key file.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
