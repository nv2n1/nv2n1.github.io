---

title: "grid-proxy-info(1)"
name: "grid-proxy-info"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grid-proxy-info/"
description: "grid-proxy-info – Display information about a proxy certificate"
---

<p>grid-proxy-info – Display information about a proxy certificate</p> <h2>SYNOPSIS</h2>
<p>grid-proxy-info -help | -usage | -version</p><p>grid-proxy-info -e | -exists [-valid HOURS:MINUTES | -v HOURS:MINUTES] [-hours HOURS | -h HOURS] [-bits BITS | -b BITS]</p><p>grid-proxy-info [OPTIONS]</p><h2>DESCRIPTION</h2>
<p>The <b>grid-proxy-info</b> program extracts information from an X.509 proxy certificates, and optionally displays or returns an exit code based on that information.</p>
<p>The default mode of operation is to print the following facts about the current user’s default proxy: subject, issuer, identity, type, strength, path, and time left. If the command-line option <i>-exists</i> or <i>-e</i> is included in the command-line, nothing is printed unless one of the print options is specified. Instead, <b>grid-proxy-info</b> determines if a valid proxy exists and, if so, exits with the exit code 0; if a proxy does not exist or is not valid, <b>grid-proxy-info</b> exits with the exit code 1. Additional validity criteria can be added by using the <i>-valid</i>, <i>-v</i>, <i>-hours</i>, <i>-h</i>, <i>-bits</i>, or <i>-b</i> command-line options. If used, these options must occur <b>after</b> the <i>-e</i> or <i>-exists</i> command-line options. Those options are only valid if one of the <i>-e</i> or <i>-exists</i> command-line options is used.</p> <h2>OPTIONS</h2>
<p>The complete set of command-line options to <b>grid-proxy-info</b> are:</p>
<p><b>-help, -usage</b></p>
<p>Display the command-line options to <b>grid-proxy-info</b>.</p>
<p><b>-version</b></p>
<p>Display the version number of the <b>grid-proxy-info</b> command.</p>
<p><b>-debug</b></p>
<p>Display verbose error messages.</p>
<p><b>-file </b><b></b><i>PROXYFILE</i><b>, -f </b><b></b><i>PROXYFILE</i></p>
<p>Read the proxy located in the file <i>PROXYFILE</i> instead of using the default proxy.</p>
<p><b>-subject, -s</b></p>
<p>Display the proxy certificate’s subject distinguished name.</p>
<p><b>-issuer, -i</b></p>
<p>Display the proxy certificate issuer’s distinguished name.</p>
<p><b>-identity</b></p>
<p>Display the proxy certificate’s identity. For non-independent proxies, the identity is the subject of the certificate which issued the first proxy in the proxy chain.</p>
<p><b>-type</b></p>
<p>Display the type of proxy certificate. The type string includes the format (&quot;legacy&quot;, &quot;draft&quot;, or RFC 3280 compliant), identity type (&quot;impersonation&quot; or &quot;independent&quot;), and policy (&quot;limited&quot; or &quot;full&quot;). See <b><a href="/docs/linux/man/1-grid-proxy-init/">grid-proxy-init</a>(1)</b> for information about how to create different types of proxies.</p>
<p><b>-timeleft</b></p>
<p>Display the number of seconds remaining until the proxy certificate expires.</p>
<p><b>-strength</b></p>
<p>Display the strength (in bits) of the key associated with the proxy certificate.</p>
<p><b>-all</b></p>
<p>Display the default information for the proxy when also using the <i>-e</i> or <i>-exists</i> command-line option.</p>
<p><b>-text</b></p>
<p>Display the proxy certificate contents to standard output, including policy information, issuer, public key, and modulus.</p>
<p><b>-path</b></p>
<p>Display the path to the file containing the default proxy certificate.</p>
<p><b>-rfc2253</b></p>
<p>Display distinguished names for the subject, issuer, and identity using the string representation described in RFC 2253, instead of the legacy format.</p>
<p><b>-exists, -e</b></p>
<p>Perform an existence and validity check for the proxy. If a valid proxy exists and matches the criteria described by other command-line options (if any), exit with 0; otherwise, exit with 1. This option must be before other validity check predicate in the command-line options. If this option is specified, the output of the default facts about the proxy is disabled. Use the <i>-all</i> option to have the information displayed as well as the exit code set.</p>
<p><b>-valid </b><b></b><i>HOURS:MINUTES</i><b>, -v </b><b></b><i>HOURS:MINUTES</i><b>, -hours </b><b></b><i>HOURS</i><b>, -h </b><b></b><i>HOURS</i></p>
<p>Check that the proxy certificate is valid for at least <i>HOURS</i> hours and <i>MINUTES</i> minutes. If it is not, <b>grid-proxy-info</b> will exit with exit code 1.</p>
<p><b>-bits </b><b></b><i>BITS</i><b>, -b </b><b></b><i>BITS</i></p>
<p>Check that the proxy certificate key strength is at least <i>BITS</i> bits.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect the execution of <b>grid-proxy-info</b>:</p>
<p><b>X509_USER_PROXY</b></p>
<p>Path to the default user proxy.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grid-proxy-init/">grid-proxy-init</a>(1), <a href="/docs/linux/man/1-grid-proxy-destroy/">grid-proxy-destroy</a>(1)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
