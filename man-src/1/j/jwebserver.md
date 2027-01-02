---
title: "jwebserver(1)"
name: "jwebserver"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jwebserver/"
description: "jwebserver – launch the Java Simple Web Server"
---

<p>jwebserver – launch the Java Simple Web Server</p> <h2>SYNOPSIS</h2>
<p>jwebserver [options]</p><dl> 
<dt><i>options</i></dt> 
<dd>Command-line options. For a detailed description of the options, see <b>Options</b>.</dd>
</dl><h2>DESCRIPTION</h2>
<p>The jwebserver tool provides a minimal HTTP server, designed to be used for prototyping, testing, and debugging. It serves a single directory hierarchy, and only serves static files. Only HTTP/1.1 is supported; HTTP/2 and HTTPS are not supported.</p>
<p>Only idempotent HEAD and GET requests are served. Any other requests receive a 501 - Not Implemented or a 405 - Not Allowed response. GET requests are mapped to the directory being served, as follows:</p>
<ul> <li>If the requested resource is a file, its content is served.</li> <li>If the requested resource is a directory that contains an index file, the content of the index file is served.</li> <li>Otherwise, the names of all files and subdirectories of the directory are listed. Symbolic links and hidden files are not listed or served.</li>
</ul>
<p>MIME types are configured automatically, using the built-in table. For example, .html files are served as text/html and .java files are served as text/plain.</p>
<p>jwebserver is located in the jdk.httpserver module, and can alternatively be started with java -m jdk.httpserver. It is based on the web server implementation in the com.sun.net.httpserver package. The com.sun.net.httpserver.SimpleFileServer class provides a programmatic way to retrieve the server and its components for reuse and extension.</p> <h2>USAGE</h2>
<dl> 
 
<dd> <pre>jwebserver [-b bind address] [-p port] [-d directory]
           [-o none|info|verbose] [-h to show options]
           [-version to show version information]
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-h or -? or --help</dt> 
<dd>Prints the help message and exits.</dd> 
<dt>-b <i>addr</i> or --bind-address <i>addr</i></dt> 
<dd>Specifies the address to bind to. Default: 127.0.0.1 or ::1 (loopback). For all interfaces use -b 0.0.0.0 or -b ::.</dd> 
<dt>-d <i>dir</i> or --directory <i>dir</i></dt> 
<dd>Specifies the directory to serve. Default: current directory.</dd> 
<dt>-o <i>level</i> or --output <i>level</i></dt> 
<dd>Specifies the output format. none | info | verbose. Default: info.</dd> 
<dt>-p <i>port</i> or --port <i>port</i></dt> 
<dd>Specifies the port to listen on. Default: 8000.</dd> 
<dt>-version or --version</dt> 
<dd>Prints the version information and exits.</dd>
</dl>
<p>To stop the server, press Ctrl + C.</p> <h2>STARTING THE SERVER</h2>
<p>The following command starts the Simple Web Server:</p>
<dl> 
 
<dd> <pre>$ jwebserver
    </pre> </dd>
</dl>
<p>If startup is successful, the server prints a message to System.out listing the local address and the absolute path of the directory being served. For example:</p>
<dl> 
 
<dd> <pre>$ jwebserver
Binding to loopback by default. For all interfaces use &quot;-b 0.0.0.0&quot; or &quot;-b ::&quot;.
Serving /cwd and subdirectories on 127.0.0.1 port 8000
URL http://127.0.0.1:8000/
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>By default, the server runs in the foreground and binds to the loopback address and port 8000. This can be changed with the -b and -p options. For example, to bind the Simple Web Server to all interfaces, use:</p>
<dl> 
 
<dd> <pre>$ jwebserver -b 0.0.0.0
Serving /cwd and subdirectories on 0.0.0.0 (all interfaces) port 8000
URL http://123.456.7.891:8000/
    </pre> </dd>
</dl>
<p>Note that this makes the web server accessible to all hosts on the network. <i>Do not do this unless you are sure the server cannot leak any</i> <i>sensitive information.</i></p>
<p>As another example, use the following command to run on port 9000:</p>
<dl> 
 
<dd> <pre>$ jwebserver -p 9000
    </pre> </dd>
</dl>
<p>By default, the files of the current directory are served. A different directory can be specified with the -d option.</p>
<p>By default, every request is logged on the console. The output looks like this:</p>
<dl> 
 
<dd> <pre>127.0.0.1 - - [10/Feb/2021:14:34:11 +0000] &quot;GET /some/subdirectory/ HTTP/1.1&quot; 200 -
    </pre> </dd>
</dl>
<p>Logging output can be changed with the -o option. The default setting is info. The verbose setting additionally includes the request and response headers as well as the absolute path of the requested resource.</p> <h2>STOPPING THE SERVER</h2>
<p>Once started successfully, the server runs until it is stopped. On Unix platforms, the server can be stopped by sending it a SIGINT signal (Ctrl+C in a terminal window).</p> <h2>HELP OPTION</h2>
<p>The -h option displays a help message describing the usage and the options of the jwebserver.</p>
