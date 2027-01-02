---
title: "aiocoap-client(1)"
name: "aiocoap-client"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aiocoap-client/"
description: "aiocoap-client – query CoAP servers from the command line"
---

<p>aiocoap-client – query CoAP servers from the command line</p>
<p>aiocoap-client is a simple command-line tool for interacting with CoAP servers</p>
 
<pre>usage: aiocoap-client [-h] [-v] [-q] [--version] [--interactive] [--color]
                      [--pretty-print] [--proxy URI]
                      [--credentials CREDENTIALS] [--no-set-hostname] [--non]
                      [-m METHOD] [--observe] [--observe-exec CMD]
                      [--accept MIME] [--payload X]
                      [--payload-initial-szx SZX] [--content-format MIME]
                      url
</pre>
<h2>POSITIONAL ARGUMENTS</h2> <dl> 
<dt><b>url</b></dt> 
<dd>CoAP address to fetch</dd>
</dl><h2>NAMED ARGUMENTS</h2> <dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the debug output</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Decrease the debug output</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>--interactive</b></dt> 
<dd>Enter interactive mode. Combine with --help or run <i>help</i> interactively to see which options apply where; some can be used globally and overwritten locally. <p>Default: <b>False</b></p> </dd> 
<dt><b>--color, --no-color</b></dt> 
<dd>Color output (default on TTYs if all required modules are installed)</dd> 
<dt><b>--pretty-print, --no-pretty-print</b></dt> 
<dd>Pretty-print known content formats (default on TTYs if all required modules are installed)</dd> 
<dt><b>--proxy</b></dt> 
<dd>Relay the CoAP request to a proxy for execution</dd> 
<dt><b>--credentials</b></dt> 
<dd>Load credentials to use from a given file</dd> 
<dt><b>--no-set-hostname</b></dt> 
<dd>Suppress transmission of Uri-Host even if the host name is not an IP literal <p>Default: <b>True</b></p> </dd> 
<dt><b>--non</b></dt> 
<dd>Send request as non-confirmable (NON) message <p>Default: <b>False</b></p> </dd> 
<dt><b>-m, --method</b></dt> 
<dd>Name or number of request method to use (default: 'GET') <p>Default: <b>'GET'</b></p> </dd> 
<dt><b>--observe</b></dt> 
<dd>Register an observation on the resource <p>Default: <b>False</b></p> </dd> 
<dt><b>--observe-exec</b></dt> 
<dd>Run the specified program whenever the observed resource changes, feeding the response data to its stdin</dd> 
<dt><b>--accept</b></dt> 
<dd>Content format to request</dd> 
<dt><b>--payload</b></dt> 
<dd>Send X as request payload (eg. with a PUT). If X starts with an '@', its remainder is treated as a file name and read from; '@-' reads from the console. Non-file data may be recoded, see --content-format.</dd> 
<dt><b>--payload-initial-szx</b></dt> 
<dd>Size exponent to limit the initial block's size (0 ≙ 16 Byte, 6 ≙ 1024 Byte)</dd> 
<dt><b>--content-format</b></dt> 
<dd>Content format of the --payload data. If a known format is given and --payload has a non-file argument, the payload is converted from CBOR Diagnostic Notation.</dd>
</dl><h2>Copyright</h2>
<p>Christian Amsüss and the aiocoap contributors</p>
