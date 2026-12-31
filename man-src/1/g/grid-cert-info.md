---

title: "grid-cert-info(1)"
name: "grid-cert-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-cert-info/"
description: "grid-cert-info – Display information about a certificate"
---

<p>grid-cert-info – Display information about a certificate</p> <h2>SYNOPSIS</h2>
<p>grid-cert-info -help | -usage | -version | -versions</p><p>grid-cert-info OPTIONS</p><h2>DESCRIPTION</h2>
<p>The <b>grid-cert-info</b> program displays information contained within a certificate file. By default it shows a text representation of the entire certificate. Specific facts about the certificate can be shown instead by using command-line options. If any of those options are used, then the default display is suppressed. This can be added to the output by using the <i>-all</i> command-line option.</p>
<p>If multiple display options are included on the command-line, the facts related to those will be displayed on separate lines in the order that they occur. If an option is specified multiple time, that fact will be displayed multiple times.</p> <h2>OPTIONS</h2>
<p>The full set of command-line options to <b>grid-cert-info</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-cert-info</b> and exit.</p>
<p><b>-version, -versions</b></p>
<p>Display the version number of the <b>grid-cert-info</b> command. The second form includes more details.</p>
<p><b>-file </b><b></b><i>CERTIFICATE-FILE</i></p>
<p>Display information about the first certificate contained in the file named by <i>CERTIFICATE-FILE</i> instead of the default user certificate.</p>
<p><b>-rfc2253</b></p>
<p>Display X.509 distinguished names using the string representation defined in RFC 2253 instead of the default OpenSSL <i>oneline</i> format.</p>
<p><b>-all</b></p>
<p>Display the text representation of the entire certificate in addition to any other facts requested by command-line options. This is the default if no fact-specific command-line options are used.</p>
<p><b>-subject, -s</b></p>
<p>Display the subject name of the X.509 certificate.</p>
<p><b>-issuer, -i</b></p>
<p>Display the issuer name of the X.509 certificate.</p>
<p><b>-issuerhash, -ih</b></p>
<p>Display the default hash of the issuer name of the X.509 certificate. This can be used to locate which CA certificate in the trusted certificate directory issued the certificate being inspected.</p>
<p><b>-startdate, -sd</b></p>
<p>Display a string representation of the date and time when the certificate is valid from. This is displayed in the format used by the OpenSSL <b>x509</b> command.</p>
<p><b>-enddate, -ed</b></p>
<p>Display a string representation of the date and time when the certificate is valid until. This is displayed in the format used by the OpenSSL <b>x509</b> command.</p> <h2>EXAMPLES</h2>
<p>Display the validity times for the default certificate</p>
 <pre>% grid-cert-info -sd -ed
Aug 31 12:33:47 2009 GMT
Aug 31 12:33:47 2010 GMT</pre> <p>Display the same information about a different certificate specified on the command-line</p>
 <pre>% grid-cert-info -sd -ed -f /etc/grid-security/hostcert.pem
Jan 21 12:24:48 2003 GMT
Jul 15 11:30:57 2020 GMT</pre> <p>Display the subject of a certificate in both the default and the RFC 2253 forms.</p>
 <pre>% grid-cert-info -subject
/DC=org/DC=example/DC=grid/CN=Joe User
% grid-cert-info -subject -rfc2253
CN=Joe User,DC=grid,DC=example,DC=org</pre> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-cert-info</b>:</p>
<p><b>X509_USER_CERT</b></p>
<p>Path to the default certificate file to inspect.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
