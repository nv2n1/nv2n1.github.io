---

title: "ipptool(1)"
name: "ipptool"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipptool/"
description: "ipptool – perform internet printing protocol requests"
---

<p>ipptool – perform internet printing protocol requests</p> <h2>SYNOPSIS</h2>
<pre><code>ipptool [ --help ] [ --ippserver
    filename ] [ --stop-after-include-error ] [ --version ]
    [ -4 ] [ -6 ] [ -C ] [ -E ] [ -I ] [
    -L ] [ -P filename.plist ] [ -S ] [ -T
    seconds ] [ -V version ] [ -X ] [ -c ] [
    -d name=value ] [ -f filename ] [ -h ] [
    -i seconds ] [ -j ] [ -n repeat-count ] [
    -q ] [ -t ] [ -v ] printer-uri testfile [
    ... testfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipptool</b> sends IPP requests to the specified <i>printer-uri</i> and tests and/or displays the results. Each named <i>testfile</i> defines one or more requests, including the expected response status, attributes, and values. Output is either a plain text, formatted text, CSV, or XML report on the standard output, with a non-zero exit status indicating that one or more tests have failed. The <i>testfile</i> format is described in <b><a href="/docs/linux/man/5-ipptoolfile/">ipptoolfile</a></b>(5).</p> <h2>OPTIONS</h2>
<p>The following options are recognized by <b>ipptool:</b></p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Shows program help.</dd> 
<dt><b>--ippserver </b><i>filename</i></dt> 
<dd>Specifies that the test results should be written to the named <b>ippserver</b> attributes file.</dd> 
<dt><b>--stop-after-include-error</b></dt> 
<dd>Tells <b>ipptool</b> to stop if an error occurs in an included file. Normally <b>ipptool</b> will continue with subsequent tests after the INCLUDE directive.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows the version of <b>ipptool</b> being used.</dd> 
<dt><b>-4</b></dt> 
<dd>Specifies that <b>ipptool</b> must connect to the printer or server using IPv4.</dd> 
<dt><b>-6</b></dt> 
<dd>Specifies that <b>ipptool</b> must connect to the printer or server using IPv6.</dd> 
<dt><b>-C</b></dt> 
<dd>Specifies that requests should be sent using the HTTP/1.1 &quot;Transfer-Encoding: chunked&quot; header, which is required for conformance by all versions of IPP. The default is to use &quot;Transfer-Encoding: chunked&quot; for requests with attached files and &quot;Content-Length:&quot; for requests without attached files.</dd> 
<dt><b>-E</b></dt> 
<dd>Forces TLS encryption when connecting to the server using the HTTP &quot;Upgrade&quot; header.</dd> 
<dt><b>-I</b></dt> 
<dd>Specifies that <b>ipptool</b> will continue past errors.</dd> 
<dt><b>-L</b></dt> 
<dd>Specifies that requests should be sent using the HTTP/1.0 &quot;Content-Length:&quot; header, which is required for conformance by all versions of IPP. The default is to use &quot;Transfer-Encoding: chunked&quot; for requests with attached files and &quot;Content-Length:&quot; for requests without attached files.</dd> 
<dt><b>-P</b><i> filename.plist</i></dt> 
<dd>Specifies that the test results should be written to the named XML (Apple plist) file in addition to the regular test report (<b>-t</b>). This option is incompatible with the <b>-i</b> (interval) and <b>-n</b> (repeat-count) options.</dd> 
<dt><b>-S</b></dt> 
<dd>Forces (dedicated) TLS encryption when connecting to the server.</dd> 
<dt><b>-T</b><i> seconds</i></dt> 
<dd>Specifies a timeout for IPP requests in seconds.</dd> 
<dt><b>-V</b><i> version</i></dt> 
<dd>Specifies the default IPP version to use: 1.0, 1.1, 2.0, 2.1, or 2.2. If not specified, version 1.1 is used.</dd> 
<dt><b>-X</b></dt> 
<dd>Specifies that XML (Apple plist) output is desired instead of the plain text report. This option is incompatible with the <b>-i</b> (interval) and <b>-n</b> (repeat-count) options.</dd> 
<dt><b>-c</b></dt> 
<dd>Specifies that CSV (comma-separated values) output is desired instead of the plain text output.</dd> 
<dt><b>-d</b><i> name=value</i></dt> 
<dd>Defines the named variable.</dd> 
<dt><b>-f</b><i> filename</i></dt> 
<dd>Defines the default request filename for tests.</dd> 
<dt><b>-h</b></dt> 
<dd>Validate HTTP response headers.</dd> 
<dt><b>-i</b><i> seconds</i></dt> 
<dd>Specifies that the (last) <i>testfile</i> should be repeated at the specified interval. This option is incompatible with the <b>-X</b> (XML plist output) option.</dd> 
<dt><b>-j</b></dt> 
<dd>Specifies that <b>ipptool</b> will produce JSON output.</dd> 
<dt><b>-l</b></dt> 
<dd>Specifies that plain text output is desired.</dd> 
<dt><b>-n</b><i> repeat-count</i></dt> 
<dd>Specifies that the (last) <i>testfile</i> should be repeated the specified number of times. This option is incompatible with the <i>-X</i> (XML plist output) option.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet and produce no output.</dd> 
<dt><b>-t</b></dt> 
<dd>Specifies that CUPS test report output is desired instead of the plain text output.</dd> 
<dt><b>-v</b></dt> 
<dd>Specifies that all request and response attributes should be output in CUPS test mode (<b>-t</b>). This is the default for XML output.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <b>ipptool</b> program returns 0 if all tests were successful and 1 otherwise.</p> <h2>FILES</h2>
<p>The following standard files are available:</p>
<pre>    color.jpg
    create-printer-subscription.test
    document-a4.pdf
    document-a4.ps
    document-letter.pdf
    document-letter.ps
    get-completed-jobs.test
    get-jobs.test
    get-notifications.test
    get-printer-attributes.test
    get-subscriptions.test
    gray.jpg
    ipp-1.1.test
    ipp-2.0.test
    ipp-2.1.test
    ipp-2.2.test
    ipp-everywhere.test
    onepage-a4.pdf
    onepage-a4.ps
    onepage-letter.pdf
    onepage-letter.ps
    print-job.test
    print-job-deflate.test
    print-job-gzip.test
    testfile.jpg
    testfile.pcl
    testfile.pdf
    testfile.ps
    testfile.txt
    validate-job.test</pre> <h2>CONFORMING TO</h2>
<p>The <b>ipptool</b> program is unique to CUPS and conforms to the Internet Printing Protocol up to version 2.2.</p> <h2>EXAMPLES</h2>
<p>Get a list of completed jobs for &quot;myprinter&quot;:</p>
<pre>    ipptool ipp://localhost/printers/myprinter get-completed-jobs.test</pre>
<p>Send email notifications to &quot;user@example.com&quot; when &quot;myprinter&quot; changes:</p>
<pre>    ipptool -d recipient=mailto:user@example.com \
        ipp://localhost/printers/myprinter create-printer-subscription.test</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ipptoolfile/">ipptoolfile</a></b>(5), IANA IPP Registry (https://www.iana.org/assignments/ipp-registrations), PWG Internet Printing Protocol Workgroup (https://www.pwg.org/ipp) RFC 8011 (https://datatracker.ietf.org/doc/html/rfc8011),</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020-2024 by OpenPrinting.</p>
