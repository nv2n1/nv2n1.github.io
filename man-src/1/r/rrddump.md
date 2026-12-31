---

title: "rrddump(1)"
name: "rrddump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrddump/"
description: "rrddump – dump the contents of an RRD to XML format"
---

<p>rrddump – dump the contents of an RRD to XML format</p> <h2>SYNOPSIS</h2>
<pre><code>rrdtool dump filename.rrd [filename.xml] [--header|-h {none,xsd,dtd}] [--no-header|-n] [--daemon|-d address] [&gt; filename.xml]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dump</b> function writes the contents of an <b>RRD</b> in human readable (?) XML format to a file or to stdout. This format can be read by rrdrestore. Together they allow you to transfer your files from one computer architecture to another as well to manipulate the contents of an <b>RRD</b> file in a somewhat more convenient manner.</p>
<dl> 
<dt><i>filename.rrd</i></dt> 
<dd>The name of the <b>RRD</b> you want to dump.</dd> 
<dt><i>filename.xml</i></dt> 
<dd>The (optional) filename that you want to write the XML output to. If not specified, the XML will be printed to stdout.</dd> 
<dt><b>--header</b>|<b>-h</b> {none,xsd,dtd}</dt> 
<dd>By default RRDtool will add a dtd header to the xml file. Here you can customize this to and xsd header or no header at all.</dd> 
<dt><b>--no-header</b>|<b>-n</b></dt> 
<dd>A shortcut for --header=none. <p>If you want to restore the dump with RRDtool 1.2 you should use the --no-header option since 1.2 cannot deal with xml headers.</p> </dd> 
<dt><b>--daemon</b>|<b>-d</b> <i>address</i></dt> 
<dd>Address of the rrdcached daemon. If specified, a &quot;flush&quot; command is sent to the server before reading the RRD files. This allows <b>rrdtool</b> to return fresh data even if the daemon is configured to cache values for a long time. When specified the RRD filename signifies a server side file, but the output (XML) filename refers to the local side. For a list of accepted formats, see the <b>-l</b> option in the rrdcached manual.  <pre> rrdtool dump --daemon unix:/var/run/rrdcached.sock /var/lib/rrd/foo.rrd
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>To transfer an RRD between architectures, follow these steps:</p>
<dl> 
<dt>1.</dt> 
<dd>On the same system where the RRD was created, use <b>rrdtool</b> <b>dump</b> to export the data to XML format.</dd> 
<dt>2.</dt> 
<dd>Transfer the XML dump to the target system.</dd> 
<dt>3.</dt> 
<dd>Run <b>rrdtool</b> <b>restore</b> to create a new RRD from the XML dump. See <b>rrdrestore</b> for details.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may be used to change the behavior of &quot;rrdtool dump&quot;:</p>
<dl> 
<dt><b>RRDCACHED_ADDRESS</b></dt> 
<dd>If this environment variable is set it will have the same effect as specifying the &quot;--daemon&quot; option on the command line. If both are present, the command line argument takes precedence.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</p>
