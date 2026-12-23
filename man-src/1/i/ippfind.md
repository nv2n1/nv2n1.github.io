---

title: "ippfind(1)"
name: "ippfind"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ippfind/"
description: "ippfind – find internet printing protocol printers"
---

<p>ippfind – find internet printing protocol printers</p> <h2>SYNOPSIS</h2>
<pre><code>ippfind [ options ]
    regtype[,subtype][.domain.] ... [
    expression
  
   ... ]
  
  ippfind [ options ]
    name[.regtype[.domain.]] ... [
    expression
  
   ... ]
  
  ippfind --help
  
  ippfind --version</code></pre><h2>DESCRIPTION</h2>
<p><b>ippfind</b> finds services registered with a DNS server or available through local devices. Its primary purpose is to find IPP printers and show their URIs, show their current status, or run commands.</p> <h3>REGISTRATION TYPES</h3>
<p><b>ippfind</b> supports the following registration types:</p>
<dl> 
<dt>_http._tcp</dt> 
<dd>HyperText Transport Protocol (HTTP, RFC 2616)</dd> 
<dt>_https._tcp</dt> 
<dd>Secure HyperText Transport Protocol (HTTPS, RFC 2818)</dd> 
<dt>_ipp._tcp</dt> 
<dd>Internet Printing Protocol (IPP, RFC 2911)</dd> 
<dt>_ipps._tcp</dt> 
<dd>Secure Internet Printing Protocol (IPPS, draft)</dd> 
<dt>_printer._tcp</dt> 
<dd>Line Printer Daemon (LPD, RFC 1179)</dd>
</dl> <h3>EXPRESSIONS</h3>
<p><b>ippfind</b> supports expressions much like the <b><a href="/docs/linux/man/1-find/">find</a></b>(1) utility. However, unlike <b><a href="/docs/linux/man/1-find/">find</a></b>(1), <b>ippfind</b> uses POSIX regular expressions instead of shell filename matching patterns. If <i>--exec</i>, <i>-l</i>, <i>--ls</i>, <i>-p</i>, <i>--print</i>, <i>--print-name</i>, <i>-q</i>, <i>--quiet</i>, <i>-s</i>, or <i>-x</i> is not specified, <b>ippfind</b> adds <i>--print</i> to print the service URI of anything it finds. The following expressions are supported:</p>
<dl> 
<dt><b>-d </b><i>regex</i></dt> 
 
<dt><b>--domain </b><i>regex</i></dt> 
<dd>True if the domain matches the given regular expression.</dd> 
<dt><b>--false</b></dt> 
<dd>Always false.</dd> 
<dt><b>-h </b><i>regex</i></dt> 
 
<dt><b>--host </b><i>regex</i></dt> 
<dd>True is the hostname matches the given regular expression.</dd> 
<dt><b>-l</b></dt> 
 
<dt><b>--ls</b></dt> 
<dd>Lists attributes returned by Get-Printer-Attributes for IPP printers and traditional <i>find</i> &quot;-ls&quot; output for HTTP URLs. The result is true if the URI is accessible, false otherwise.</dd> 
<dt><b>--local</b></dt> 
<dd>True if the service is local to this computer.</dd> 
<dt><b>-N </b><i>name</i></dt> 
 
<dt><b>--literal-name </b><i>name</i></dt> 
<dd>True if the service instance name matches the given name.</dd> 
<dt><b>-n </b><i>regex</i></dt> 
 
<dt><b>--name </b><i>regex</i></dt> 
<dd>True if the service instance name matches the given regular expression.</dd> 
<dt><b>--path </b><i>regex</i></dt> 
<dd>True if the URI resource path matches the given regular expression.</dd> 
<dt><b>-P </b><i>number</i>[<b>-</b><i>number</i>]</dt> 
 
<dt><b>--port </b><i>number</i>[<b>-</b><i>number</i>]</dt> 
<dd>True if the port matches the given number or range.</dd> 
<dt><b>-p</b></dt> 
 
<dt><b>--print</b></dt> 
<dd>Prints the URI if the result of previous expressions is true. The result is always true.</dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Quiet mode - just returns the exit codes below.</dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--remote</b></dt> 
<dd>True if the service is not local to this computer.</dd> 
<dt><b>-s</b></dt> 
 
<dt><b>--print-name</b></dt> 
<dd>Prints the service instance name if the result of previous expressions is true. The result is always true.</dd> 
<dt><b>--true</b></dt> 
<dd>Always true.</dd> 
<dt><b>-t </b><i>key</i></dt> 
 
<dt><b>--txt </b><i>key</i></dt> 
<dd>True if the TXT record contains the named key.</dd> 
<dt><b>--txt-</b><i>key regex</i></dt> 
<dd>True if the TXT record contains the named key and matches the given regular expression.</dd> 
<dt><b>-u </b><i>regex</i></dt> 
 
<dt><b>--uri </b><i>regex</i></dt> 
<dd>True if the URI matches the given regular expression.</dd> 
<dt><b>-x </b><i>utility </i>[ <i>argument </i>... ] <b>;</b></dt> 
 
<dt><b>--exec </b><i>utility </i>[ <i>argument </i>... ] <b>;</b></dt> 
<dd>Executes the specified program if the current result is true. &quot;{foo}&quot; arguments are replaced with the corresponding value - see SUBSTITUTIONS below.</dd>
</dl>
<p>Expressions may also contain modifiers:</p>
<dl> 
<dt><b>( </b><i>expression </i><b>)</b></dt> 
<dd>Group the result of expressions.</dd> 
<dt><b>! </b><i>expression</i></dt> 
 
<dt><b>--not </b><i>expression</i></dt> 
<dd>Unary NOT of the expression.</dd> 
<dt><i>expression expression</i></dt> 
 
<dt><i>expression </i><b>--and </b><i>expression</i></dt> 
<dd>Logical AND of expressions.</dd> 
<dt><i>expression </i><b>--or </b><i>expression</i></dt> 
<dd>Logical OR of expressions.</dd>
</dl> <h3>SUBSTITUTIONS</h3>
<p>The substitutions for &quot;{foo}&quot; in <i>-e</i> and <i>--exec</i> are:</p>
<dl> 
<dt><b>{service_domain}</b></dt> 
<dd>Domain name, e.g., &quot;example.com.&quot;, &quot;local.&quot;, etc.</dd> 
<dt><b>{service_hostname}</b></dt> 
<dd>Fully-qualified domain name, e.g., &quot;printer.example.com.&quot;, &quot;printer.local.&quot;, etc.</dd> 
<dt><b>{service_name}</b></dt> 
<dd>Service instance name, e.g., &quot;My Fine Printer&quot;.</dd> 
<dt><b>{service_port}</b></dt> 
<dd>Port number for server, typically 631 for IPP and 80 for HTTP.</dd> 
<dt><b>{service_regtype}</b></dt> 
<dd>DNS-SD registration type, e.g., &quot;_ipp._tcp&quot;, &quot;_http._tcp&quot;, etc.</dd> 
<dt><b>{service_scheme}</b></dt> 
<dd>URI scheme for DNS-SD registration type, e.g., &quot;ipp&quot;, &quot;http&quot;, etc.</dd> 
<dt><b>{}</b></dt> 
 
<dt><b>{service_uri}</b></dt> 
<dd>URI for service, e.g., &quot;ipp://printer.local./ipp/print&quot;, &quot;http://printer.local./&quot;, etc.</dd> 
<dt><b>{txt_</b><i>key</i><b>}</b></dt> 
<dd>Value of TXT record <i>key</i> (lowercase).</dd>
</dl> <h2>OPTIONS</h2>
<p><b>ippfind</b> supports the following options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show program help.</dd> 
<dt><b>--version</b></dt> 
<dd>Show program version.</dd> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 when listing.</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 when listing.</dd> 
<dt><b>-T </b><i>seconds</i></dt> 
<dd>Specify find timeout in seconds. If 1 or less, <b>ippfind</b> stops as soon as it thinks it has found everything. The default timeout is 1 second.</dd> 
<dt><b>-V </b><i>version</i></dt> 
<dd>Specifies the IPP version when listing. Supported values are &quot;1.1&quot;, &quot;2.0&quot;, &quot;2.1&quot;, and &quot;2.2&quot;.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>ippfind</b> returns 0 if the result for all processed expressions is true, 1 if the result of any processed expression is false, 2 if browsing or any query or resolution failed, 3 if an undefined option or invalid expression was specified, and 4 if it ran out of memory.</p> <h2>ENVIRONMENT</h2>
<p>When executing a program, <b>ippfind</b> sets the following environment variables for the matching service registration:</p>
<dl> 
<dt><b>IPPFIND_SERVICE_DOMAIN</b></dt> 
<dd>Domain name, e.g., &quot;example.com.&quot;, &quot;local.&quot;, etc.</dd> 
<dt><b>IPPFIND_SERVICE_HOSTNAME</b></dt> 
<dd>Fully-qualified domain name, e.g., &quot;printer.example.com.&quot;, &quot;printer.local.&quot;, etc.</dd> 
<dt><b>IPPFIND_SERVICE_NAME</b></dt> 
<dd>Service instance name, e.g., &quot;My Fine Printer&quot;.</dd> 
<dt><b>IPPFIND_SERVICE_PORT</b></dt> 
<dd>Port number for server, typically 631 for IPP and 80 for HTTP.</dd> 
<dt><b>IPPFIND_SERVICE_REGTYPE</b></dt> 
<dd>DNS-SD registration type, e.g., &quot;_ipp._tcp&quot;, &quot;_http._tcp&quot;, etc.</dd> 
<dt><b>IPPFIND_SERVICE_SCHEME</b></dt> 
<dd>URI scheme for DNS-SD registration type, e.g., &quot;ipp&quot;, &quot;http&quot;, etc.</dd> 
<dt><b>IPPFIND_SERVICE_URI</b></dt> 
<dd>URI for service, e.g., &quot;ipp://printer.local./ipp/print&quot;, &quot;http://printer.local./&quot;, etc.</dd> 
<dt><b>IPPFIND_TXT_<i>KEY</i></b></dt> 
<dd>Values of TXT record <i>KEY</i> (uppercase).</dd>
</dl> <h2>EXAMPLES</h2>
<p>To show the status of all registered IPP printers on your network, run:</p>
<pre>    ippfind --ls
</pre>
<p>Similarly, to send a PostScript test page to every PostScript printer, run:</p>
<pre>    ippfind --txt-pdl application/postscript --exec ipptool
      -f onepage-letter.ps '{}' print-job.test \;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipptool/">ipptool</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
